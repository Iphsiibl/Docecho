#!/usr/bin/env python3
"""基准测试：按功能逐项测 docecho 的速度与准确度。

为什么要自己写（而不是只用 tools/acceptance.py）：
- acceptance.py 面向「验收」（指标是否达标），它不产出可比较的基线；
- 调优需要的是**同一台机器上、同样的样本、同一套口径**的前后对比：
  改一个参数就重跑一次，看哪个指标动了、动了多少；
- 这里的每个阶段都对应工具的一项能力（识别 / 解析 / 渲染 / 预算 / 检索 /
  缓存 / 目录 / 插件 / 边界），跑完得到一份 JSON 基线，改完再跑一次即可对比。

口径说明：
- **冷解析**：use_cache=False，每次都重新解析，重复 N 次取中位数（不看最好成绩）；
- **准确度**：词级保留率（不丢字）、词级精确率（不多字）、8-gram 保留率、
  锚点数、结构计数、真值断言（must_contain / must_not_contain）；
- OCR 用字符 F1，ASR 用字错率（CER）。

用法:
    python tools/bench.py --label baseline --runs 3
    python tools/bench.py --label tuned --runs 3 --only pdf
    python tools/bench.py --label baseline --stages av          # 只跑慢的插件项
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import time
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "samples"
DOCS = ROOT / "docs" / "tune"

# 基准必须用独立的缓存目录：
# 1) 不污染用户自己的缓存；
# 2) 缓存键里没有代码版本——改了代码但缓存没清，测到的就是旧结果（踩过这个坑）。
CACHE_DIR = DOCS / ".cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ["DOCECHO_CACHE_DIR"] = str(CACHE_DIR)

sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from ruler import REF, recall, token_recall  # noqa: E402

TOKEN = re.compile(r"[0-9a-z一-鿿]+")


# ------------------------------------------------------------------ 样本
@dataclass
class Sample:
    rel: str
    path: Path
    kind: str
    note: str
    truth: dict
    source: str
    extra: dict = field(default_factory=dict)


def load_samples() -> list[Sample]:
    from docecho.detect import EXT_KINDS

    out: list[Sample] = []
    for source, manifest in (("public", SAMPLES / "manifest.json"),
                             ("synthetic", SAMPLES / "extra" / "manifest.json")):
        if not manifest.exists():
            continue
        for item in json.loads(manifest.read_text(encoding="utf-8")):
            path = SAMPLES / item["path"]
            if not path.exists():
                continue
            # 公开样本的 manifest 里没有 kind 字段 → 按扩展名推导（来源即期望）
            kind = item.get("kind") or EXT_KINDS.get(path.suffix.lower(), "")
            if source == "public" and not kind:
                kind = "text"
            out.append(Sample(
                rel=item["path"],
                path=path,
                kind=kind,
                note=item.get("note", ""),
                truth=item.get("truth", {}) or {},
                source=source,
            ))
    return out


# ------------------------------------------------------------------ 指标
def _tokens(text: str) -> Counter:
    return Counter(TOKEN.findall(text.lower()))


def token_precision(reference: str, candidate: str) -> float:
    """词级精确率：候选里有多少词是真没有的（越接近 1 越干净）。"""
    ref = _tokens(reference)
    cand = _tokens(candidate)
    total = sum(cand.values())
    if not total:
        return 1.0
    return sum((ref & cand).values()) / total


def reference_text(sample: Sample) -> str:
    """独立抽一份参考文本：只用「最原始」的方式读，不经过 docecho。"""
    suffix = sample.path.suffix.lower()
    fn = REF.get(suffix.lstrip("."))
    if fn is None:
        fn = REF.get({"py": "txt", "json": "txt", "log": "txt"}.get(suffix.lstrip("."), ""))
    if fn is None:
        return ""
    try:
        return fn(sample.path)
    except Exception:
        return ""


def levenshtein(a: list[str], b: list[str]) -> int:
    if not a:
        return len(b)
    if not b:
        return len(a)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        cur = [i]
        for j, cb in enumerate(b, start=1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def cer(reference: str, candidate: str) -> float:
    """字错率：中文按字，英文按词。"""
    cjk = re.search(r"[一-鿿]", reference)
    if cjk:
        ref = list(re.sub(r"\s+", "", reference))
        cand = list(re.sub(r"\s+", "", candidate))
    else:
        ref = reference.lower().split()
        cand = candidate.lower().split()
    if not ref:
        return 0.0 if not cand else 1.0
    return levenshtein(ref, cand) / len(ref)


def multiset_f1(reference: str, candidate: str) -> tuple[float, float, float]:
    """无序字符级 P/R/F1（OCR 的阅读顺序本来就不确定）。"""
    cjk = re.search(r"[一-鿿]", reference)
    if cjk:
        ref = list(re.sub(r"\s+", "", reference))
        cand = list(re.sub(r"\s+", "", candidate))
    else:
        ref = reference.lower().split()
        cand = candidate.lower().split()
    if not ref and not cand:
        return 1.0, 1.0, 1.0
    rc, cc = Counter(ref), Counter(cand)
    hit = sum((rc & cc).values())
    p = hit / len(cand) if cand else 0.0
    r = hit / len(ref) if ref else 0.0
    f1 = 2 * p * r / (p + r) if (p + r) else 0.0
    return p, r, f1


def strip_front_matter(text: str) -> str:
    """去掉 markdown 输出开头的 front-matter（--- ... ---）。"""
    if not text.startswith("---"):
        return text
    parts = text.split("\n---\n", 1)
    return parts[1] if len(parts) > 1 else text


def truth_check(text: str, truth: dict) -> dict:
    """按素材自带的真值做断言。"""
    missing = [s for s in truth.get("must_contain", []) if s not in text]
    leaked = [s for s in truth.get("must_not_contain", []) if s in text]
    return {
        "must_contain_ok": not missing,
        "missing": missing[:8],
        "must_not_contain_ok": not leaked,
        "leaked": leaked[:8],
    }


# ------------------------------------------------------------------ 运行
def median_times(fn, runs: int) -> tuple[float, list[float]]:
    times: list[float] = []
    for _ in range(runs):
        started = time.perf_counter()
        fn()
        times.append(time.perf_counter() - started)
    times.sort()
    return statistics.median(times), [round(t, 4) for t in times]


def cli_read(path: Path, *args: str) -> tuple[int, str, float]:
    """跑一次 CLI（真实用户路径：全新进程 + 导入 + 解析 + 渲染）。"""
    cmd = [sys.executable, "-m", "docecho", "read", str(path), "-q", *args]
    started = time.perf_counter()
    proc = subprocess.run(cmd, capture_output=True, cwd=str(ROOT),
                          encoding="utf-8", errors="replace")
    return proc.returncode, proc.stdout, time.perf_counter() - started


# ------------------------------------------------------------------ 各阶段
def stage_detect(samples: list[Sample]) -> list[dict]:
    from docecho.detect import detect_kind

    rows = []
    for sample in samples:
        if sample.path.is_dir():
            continue
        started = time.perf_counter()
        try:
            kind = detect_kind(sample.path)
            ok = True
            error = ""
        except Exception as exc:
            kind, ok, error = "", False, f"{type(exc).__name__}: {exc}"
        elapsed = time.perf_counter() - started
        expected = sample.truth.get("kind", sample.kind)
        rows.append({
            "sample": sample.rel,
            "expected": expected,
            "actual": kind,
            "ok": kind == expected,
            "error": error,
            "seconds": round(elapsed, 5),
        })
    return rows


def stage_parse(samples: list[Sample], runs: int, kinds: list[str]) -> list[dict]:
    """冷解析：每个样本跑 N 次取中位数，同时算准确度。"""
    from docecho.api import read_with_meta
    from docecho.options import ReadOptions

    rows = []
    for sample in samples:
        if kinds and sample.kind not in kinds:
            continue
        if sample.truth.get("expect_error"):
            continue
        options = ReadOptions(format="markdown", use_cache=False)

        def once():
            return read_with_meta(sample.path, options)

        try:
            median, spread = median_times(once, runs)
        except Exception as exc:
            rows.append({"sample": sample.rel, "kind": sample.kind, "ok": False,
                         "error": f"{type(exc).__name__}: {exc}"})
            continue
        text, doc = once()
        ref = reference_text(sample)
        row = {
            "sample": sample.rel,
            "kind": sample.kind,
            "source": sample.source,
            "ok": True,
            "bytes": sample.path.stat().st_size,
            "median_s": round(median, 4),
            "spread_s": spread,
            "chars": len(text),
            "sections": len(doc.sections),
            "tables": sum(1 for s in doc.sections for b in s.blocks if b.kind == "table"),
            "headings": sum(1 for s in doc.sections for b in s.blocks if b.kind == "heading"),
        }
        # 保真度只算正文：front-matter 里全是 sha256、路径、引擎名，
        # 算进去会把「精确率」压到 0.3 上下（那是元数据，不是读出来的内容）。
        body = strip_front_matter(text)
        if ref.strip():
            row["token_recall"] = round(token_recall(ref, body), 4)
            row["token_precision"] = round(token_precision(ref, body), 4)
            row["shingle_recall"] = round(recall(ref, body), 4)
        row.update(truth_check(body, sample.truth))
        expected_sections = sample.truth.get("sections")
        if isinstance(expected_sections, int):
            row["sections_expected"] = expected_sections
            row["sections_ok"] = len(doc.sections) == expected_sections
        expected_tables = sample.truth.get("tables")
        if isinstance(expected_tables, int):
            row["tables_expected"] = expected_tables
            row["tables_ok"] = row["tables"] == expected_tables
        rows.append(row)
    return rows


def stage_cli(samples: list[Sample], kinds: list[str]) -> list[dict]:
    """CLI 端到端：全新进程的耗时（含解释器启动与导入）。"""
    rows = []
    for sample in samples:
        if kinds and sample.kind not in kinds:
            continue
        if sample.truth.get("expect_error"):
            continue
        code, text, elapsed = cli_read(sample.path)
        rows.append({
            "sample": sample.rel,
            "kind": sample.kind,
            "ok": code == 0,
            "cli_s": round(elapsed, 4),
            "chars": len(text),
        })
    return rows


def stage_pdf_options(samples: list[Sample], runs: int) -> list[dict]:
    """PDF 的几个开关各跑一遍：速度差多少、结果差多少。"""
    from docecho.api import read_with_meta
    from docecho.options import ReadOptions

    variants = {
        "default": {},
        "tables_off": {"tables": "off"},
        "no_images": {"images": "none"},
        "tables_on": {"tables": "on"},
    }
    rows = []
    for sample in samples:
        if sample.kind != "pdf" or sample.truth.get("expect_error"):
            continue
        base_text = None
        for name, extra in variants.items():
            options = ReadOptions(format="markdown", use_cache=False, **extra)

            def once():
                return read_with_meta(sample.path, options)

            try:
                median, spread = median_times(once, runs)
                text, doc = once()
            except Exception as exc:
                rows.append({"sample": sample.rel, "variant": name, "ok": False,
                             "error": f"{type(exc).__name__}: {exc}"})
                continue
            row = {
                "sample": sample.rel,
                "variant": name,
                "ok": True,
                "median_s": round(median, 4),
                "spread_s": spread,
                "chars": len(text),
                "tables": sum(1 for s in doc.sections for b in s.blocks if b.kind == "table"),
            }
            if base_text is None:
                base_text = text
            else:
                row["same_as_default"] = text == base_text
            rows.append(row)
    return rows


def stage_render(samples: list[Sample]) -> list[dict]:
    """三种输出格式：内容是否一致、耗时如何。"""
    from docecho.api import read_with_meta
    from docecho.options import ReadOptions

    rows = []
    for sample in samples:
        if sample.kind not in ("pdf", "docx", "xlsx", "html"):
            continue
        if sample.truth.get("expect_error"):
            continue
        out: dict[str, str] = {}
        times: dict[str, float] = {}
        for fmt in ("markdown", "text", "json"):
            options = ReadOptions(format=fmt, use_cache=False)
            started = time.perf_counter()
            text, _doc = read_with_meta(sample.path, options)
            times[fmt] = time.perf_counter() - started
            out[fmt] = text
        payload = json.loads(out["json"])
        # 只比正文：markdown 去掉 front-matter，json 只取块里的文字/表格单元格
        md_body = out["markdown"]
        if md_body.startswith("---"):
            parts = md_body.split("\n---\n", 1)
            md_body = parts[1] if len(parts) > 1 else md_body
        json_body_parts: list[str] = []
        for section in payload.get("sections", []):
            for block in section.get("blocks", []):
                if block.get("kind") == "table":
                    for row in block.get("rows", []):
                        json_body_parts.extend(row)
                else:
                    json_body_parts.append(block.get("text") or "")
        md_words = set(TOKEN.findall(md_body.lower()))
        json_words = set(TOKEN.findall(" ".join(json_body_parts).lower()))
        rows.append({
            "sample": sample.rel,
            "kind": sample.kind,
            "md_s": round(times["markdown"], 4),
            "text_s": round(times["text"], 4),
            "json_s": round(times["json"], 4),
            "md_chars": len(out["markdown"]),
            "json_chars": len(out["json"]),
            "json_kind": payload.get("kind"),
            "json_sections": len(payload.get("sections", [])),
            "md_words_missing_in_json": len(md_words - json_words),
            "json_words_missing_in_md": len(json_words - md_words),
        })
    return rows


def stage_budget(samples: list[Sample]) -> list[dict]:
    """max_tokens + cursor 续读：覆盖率必须够，且不能重复。"""
    from docecho.api import read_with_meta
    from docecho.options import ReadOptions

    rows = []
    for sample in samples:
        if sample.kind not in ("xlsx", "pdf"):
            continue
        if sample.truth.get("expect_error"):
            continue
        full_options = ReadOptions(format="text", use_cache=False)
        full, _ = read_with_meta(sample.path, full_options)
        for budget in (3000, 8000):
            cursor = None
            chunks: list[str] = []
            seen_cursors: set[str] = set()
            started = time.perf_counter()
            for _ in range(400):
                options = ReadOptions(format="text", use_cache=False,
                                      max_tokens=budget, cursor=cursor)
                text, doc = read_with_meta(sample.path, options)
                chunks.append(text)
                cursor = doc.meta.get("next_cursor")
                if not cursor:
                    break
                if cursor in seen_cursors:      # 游标原地打转 = 死循环
                    break
                seen_cursors.add(cursor)
            elapsed = time.perf_counter() - started
            total = sum(len(c) for c in chunks)
            rows.append({
                "sample": sample.rel,
                "kind": sample.kind,
                "budget": budget,
                "chunks": len(chunks),
                "total_chars": total,
                "full_chars": len(full),
                "coverage": round(total / max(1, len(full)), 3),
                "seconds": round(elapsed, 3),
                "cursor_stuck": len(seen_cursors) != len(chunks) - 1,
            })
    return rows


def stage_outline(samples: list[Sample]) -> list[dict]:
    """outline / toc：结构视图要小，标题要准。"""
    from docecho.api import read_document
    from docecho.options import ReadOptions

    rows = []
    for sample in samples:
        if sample.kind not in ("pdf", "docx", "xlsx", "md"):
            continue
        if sample.truth.get("expect_error"):
            continue
        full = read_document(sample.path, ReadOptions(use_cache=False))
        outline = read_document(sample.path, ReadOptions(use_cache=False, outline=True))
        toc = full.meta.get("toc") or []
        expected = sample.truth.get("headings")
        rows.append({
            "sample": sample.rel,
            "kind": sample.kind,
            "full_chars": full.chars,
            "outline_chars": outline.chars,
            "ratio": round(outline.chars / max(1, full.chars), 4),
            "toc_entries": len(toc),
            "headings_expected": expected,
            "headings_actual": sum(1 for s in full.sections for b in s.blocks
                                   if b.kind == "heading"),
        })
    return rows


def stage_search(samples: list[Sample]) -> list[dict]:
    """检索：命中数与准确率要对得上。

    口径说明：docecho 的检索是**按行**报的（一行里出现 5 次只算 1 处命中），
    所以不能直接拿「参考文本里该词出现几次」去比——那是两种计数。
    这里同时记三个数：
      expected_occurrences  参考文本里该模式的**出现次数**
      actual_occurrences    docecho 输出里该模式的**出现次数**（内容对不对）
      total_hits            docecho 检索自己报的命中行数
    前两个相等 → 内容没丢；第三个是功能本身的计数口径。
    """
    from docecho.api import read_document
    from docecho.options import ReadOptions, SearchSpec

    rows = []
    for sample in samples:
        if sample.kind not in ("pdf", "docx", "html", "md"):
            continue
        if sample.truth.get("expect_error"):
            continue
        ref = reference_text(sample)
        if not ref.strip():
            continue
        for pattern, regex, ignore_case in (("Transformer", False, True),
                                             ("第一章", False, True),
                                             (r"\d{4}-\d{2}-\d{2}", True, True)):
            flags = re.IGNORECASE if ignore_case else 0
            if regex:
                expected = len(re.findall(pattern, ref, flags))
            else:
                expected = len(re.findall(re.escape(pattern), ref, flags))
            if expected == 0:
                continue
            spec = SearchSpec(pattern=pattern, regex=regex, ignore_case=ignore_case,
                              context=0, limit=1000)
            started = time.perf_counter()
            doc = read_document(sample.path, ReadOptions(use_cache=False, search=spec))
            elapsed = time.perf_counter() - started
            info = doc.meta.get("search", {})
            plain = read_document(sample.path, ReadOptions(use_cache=False))
            actual = len(re.findall(pattern, plain.text, flags))
            rows.append({
                "sample": sample.rel,
                "pattern": pattern,
                "regex": regex,
                "expected_occurrences": expected,
                "actual_occurrences": actual,
                "occurrence_ratio": round(actual / expected, 3),
                "total_hits": info.get("total"),
                "returned": info.get("returned"),
                "seconds": round(elapsed, 4),
            })
    return rows


def stage_cache(samples: list[Sample]) -> list[dict]:
    """缓存：命中要快，键要正确（选项变了必须失效）。"""
    from docecho.api import read_document
    from docecho.options import ReadOptions

    rows = []
    for sample in samples:
        if sample.kind not in ("pdf", "docx", "xlsx"):
            continue
        if sample.truth.get("expect_error"):
            continue
        cold = ReadOptions(use_cache=False)
        warm = ReadOptions(use_cache=True)
        t0 = time.perf_counter()
        read_document(sample.path, cold)
        cold_s = time.perf_counter() - t0
        t0 = time.perf_counter()
        doc = read_document(sample.path, warm)
        warm_s = time.perf_counter() - t0
        t0 = time.perf_counter()
        read_document(sample.path, warm)
        warm2_s = time.perf_counter() - t0
        changed = ReadOptions(use_cache=True, tables="on" if sample.kind == "pdf" else
                              ReadOptions().tables)
        t0 = time.perf_counter()
        doc_changed = read_document(sample.path, changed)
        changed_s = time.perf_counter() - t0
        rows.append({
            "sample": sample.rel,
            "kind": sample.kind,
            "cold_s": round(cold_s, 4),
            "warm_s": round(warm_s, 4),
            "warm2_s": round(warm2_s, 4),
            "changed_opts_s": round(changed_s, 4),
            "cache_warm": doc.meta.get("cache"),
            "cache_changed": doc_changed.meta.get("cache"),
            "speedup": round(cold_s / max(1e-6, warm2_s), 1),
        })
    return rows


def stage_collection(runs: int) -> list[dict]:
    """目录模式：并行 vs 串行，输出一致吗，快多少。"""
    from docecho.api import read_document
    from docecho.options import ReadOptions

    root = SAMPLES / "extra" / "dirs" / "mixed"
    if not root.exists():
        return []
    rows = []
    # 预热：第一次读会把 docx/pptx/openpyxl/bs4 这些转换器都导入一遍
    # （约 1 秒），不预热的话第一次测量会把这笔开销算进去。
    read_document(root, ReadOptions(use_cache=False))
    os.environ["DOCECHO_NO_PARALLEL"] = "1"
    try:
        t0 = time.perf_counter()
        serial = read_document(root, ReadOptions(use_cache=False))
        serial_s = time.perf_counter() - t0
        serial_text = serial.text
    finally:
        os.environ.pop("DOCECHO_NO_PARALLEL", None)
    t0 = time.perf_counter()
    parallel = read_document(root, ReadOptions(use_cache=False))
    parallel_s = time.perf_counter() - t0
    rows.append({
        "dir": "extra/dirs/mixed",
        "serial_s": round(serial_s, 3),
        "parallel_s": round(parallel_s, 3),
        "speedup": round(serial_s / max(1e-6, parallel_s), 2),
        "same_text": serial_text == parallel.text,
        "file_count": parallel.meta.get("file_count"),
        "skipped": len(parallel.meta.get("skipped") or []),
    })
    return rows


def stage_av(samples: list[Sample]) -> list[dict]:
    """OCR 与 ASR：慢，但准确度是卖点，必须测。"""
    from docecho.api import read_document
    from docecho.options import ReadOptions

    rows = []
    for sample in samples:
        truth_text = sample.truth.get("ocr_text") or sample.truth.get("asr_text")
        if not truth_text and not sample.truth.get("asr_text") == "":
            continue
        if sample.kind == "image":
            options = ReadOptions(format="json", use_cache=False, ocr="on")
        elif sample.kind == "pdf":
            options = ReadOptions(format="json", use_cache=False, ocr="on")
        elif sample.kind == "audio":
            options = ReadOptions(format="json", use_cache=False, asr="auto")
        elif sample.kind == "video":
            options = ReadOptions(format="json", use_cache=False, asr="auto")
        else:
            continue
        started = time.perf_counter()
        try:
            doc = read_document(sample.path, options)
        except Exception as exc:
            rows.append({"sample": sample.rel, "kind": sample.kind, "ok": False,
                         "error": f"{type(exc).__name__}: {exc}",
                         "seconds": round(time.perf_counter() - started, 3)})
            continue
        elapsed = time.perf_counter() - started
        blocks = [b for s in doc.sections for b in s.blocks if b.kind == "text"]
        hyp = " ".join(b.text for b in blocks)
        hyp = re.sub(r"\[\d\d:\d\d\.\d+\]\s*", "", hyp)
        row = {
            "sample": sample.rel,
            "kind": sample.kind,
            "ok": True,
            "seconds": round(elapsed, 3),
            "hyp_chars": len(hyp),
        }
        if truth_text:
            if sample.kind in ("image", "pdf"):
                p, r, f1 = multiset_f1(truth_text, hyp)
                row.update({"char_precision": round(p, 4), "char_recall": round(r, 4),
                            "char_f1": round(f1, 4)})
            else:
                row["cer"] = round(cer(truth_text, hyp), 4)
        row["hyp_preview"] = hyp.strip()[:120]
        rows.append(row)
    return rows


def stage_errors(samples: list[Sample]) -> list[dict]:
    """边界与错误处理：不该崩，不该静默。"""
    from docecho.api import read_document
    from docecho.options import ReadOptions

    rows = []
    for sample in samples:
        if not sample.truth.get("expect_error"):
            continue
        started = time.perf_counter()
        try:
            read_document(sample.path, ReadOptions(use_cache=False))
            ok, message = False, "本该报错却成功了"
        except Exception as exc:
            ok = True
            message = f"{type(exc).__name__}: {exc}"[:200]
        rows.append({
            "sample": sample.rel,
            "ok": ok,
            "message": message,
            "seconds": round(time.perf_counter() - started, 3),
        })
    return rows


def stage_mcp() -> list[dict]:
    """MCP 表面：工具必须只有一个，且能真读。"""
    script = (
        "import asyncio, json;"
        "from docecho.mcp_server import build_server;"
        "s = build_server();"
        "tools = asyncio.run(s.list_tools());"
        "print(json.dumps([t.name for t in tools], ensure_ascii=False))"
    )
    started = time.perf_counter()
    proc = subprocess.run([sys.executable, "-c", script], capture_output=True,
                          cwd=str(ROOT), encoding="utf-8", errors="replace")
    elapsed = time.perf_counter() - started
    try:
        names = json.loads(proc.stdout.strip().splitlines()[-1])
    except Exception:
        names = []
    return [{"tools": names, "count": len(names), "ok": len(names) == 1,
             "startup_s": round(elapsed, 3)}]


# ------------------------------------------------------------------ 报告
def markdown_report(payload: dict) -> str:
    lines = ["# docecho 基准测试报告", ""]
    meta = payload.get("meta", {})
    lines.append(f"- 标签：`{meta.get('label')}`")
    lines.append(f"- 样本数：{meta.get('sample_count')}（公开 {meta.get('public_count')} "
                 f"+ 合成 {meta.get('synthetic_count')}）")
    lines.append(f"- 冷解析重复次数：{meta.get('runs')}")
    lines.append(f"- 机器：{meta.get('machine')}")
    lines.append("")

    def table(title: str, rows: list[dict], columns: list[str]) -> None:
        if not rows:
            return
        lines.append(f"## {title}")
        lines.append("| " + " | ".join(columns) + " |")
        lines.append("| " + " | ".join("---" for _ in columns) + " |")
        for row in rows:
            lines.append("| " + " | ".join(str(row.get(c, "")) for c in columns) + " |")
        lines.append("")

    parse_rows = payload.get("parse", [])
    if parse_rows:
        table("冷解析（速度）", sorted(parse_rows, key=lambda r: -r.get("median_s", 0)),
              ["sample", "kind", "bytes", "median_s", "spread_s", "chars", "sections",
               "tables"])
    fid = [r for r in parse_rows if "token_recall" in r]
    if fid:
        table("解析（准确度）", sorted(fid, key=lambda r: r.get("token_recall", 1)),
              ["sample", "kind", "token_recall", "token_precision", "shingle_recall",
               "must_contain_ok", "sections_ok", "tables_ok"])
    table("PDF 各开关", payload.get("pdf_options", []),
          ["sample", "variant", "median_s", "chars", "tables", "same_as_default"])
    table("CLI 端到端", payload.get("cli", []), ["sample", "kind", "cli_s", "chars"])
    table("输出格式", payload.get("render", []),
          ["sample", "kind", "md_s", "text_s", "json_s", "md_words_missing_in_json",
           "json_words_missing_in_md"])
    table("预算与续读", payload.get("budget", []),
          ["sample", "budget", "chunks", "coverage", "seconds", "cursor_stuck"])
    table("结构视图", payload.get("outline", []),
          ["sample", "full_chars", "outline_chars", "ratio", "toc_entries",
           "headings_expected", "headings_actual"])
    table("检索", payload.get("search", []),
          ["sample", "pattern", "expected_hits", "total_hits", "seconds", "hit_ratio"])
    table("缓存", payload.get("cache", []),
          ["sample", "cold_s", "warm2_s", "speedup", "cache_warm", "cache_changed"])
    table("目录模式", payload.get("collection", []),
          ["serial_s", "parallel_s", "speedup", "same_text", "file_count", "skipped"])
    table("OCR / ASR", payload.get("av", []),
          ["sample", "kind", "seconds", "char_f1", "cer", "hyp_preview"])
    table("边界与错误", payload.get("errors", []), ["sample", "ok", "seconds", "message"])
    table("MCP", payload.get("mcp", []), ["tools", "count", "ok", "startup_s"])
    return "\n".join(lines) + "\n"


STAGES = {
    "detect": stage_detect,
    "parse": stage_parse,
    "cli": stage_cli,
    "pdf_options": stage_pdf_options,
    "render": stage_render,
    "budget": stage_budget,
    "outline": stage_outline,
    "search": stage_search,
    "cache": stage_cache,
    "collection": stage_collection,
    "av": stage_av,
    "errors": stage_errors,
    "mcp": stage_mcp,
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", default="run")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--stages", default="detect,parse,cli,pdf_options,render,budget,"
                                      "outline,search,cache,collection,errors,mcp")
    ap.add_argument("--only", default="", help="只跑这些 kind（逗号分隔）")
    args = ap.parse_args()

    DOCS.mkdir(parents=True, exist_ok=True)
    samples = load_samples()
    kinds = [k for k in args.only.split(",") if k]

    payload: dict = {
        "meta": {
            "label": args.label,
            "runs": args.runs,
            "sample_count": len(samples),
            "public_count": sum(1 for s in samples if s.source == "public"),
            "synthetic_count": sum(1 for s in samples if s.source == "synthetic"),
            "machine": f"{os.cpu_count()} cores / {sys.version.split()[0]} / "
                       f"{os.name}",
        }
    }

    for name in args.stages.split(","):
        name = name.strip()
        if not name or name not in STAGES:
            continue
        fn = STAGES[name]
        print(f"[{name}] ...", flush=True)
        started = time.perf_counter()
        try:
            if name == "parse":
                rows = fn(samples, args.runs, kinds)
            elif name == "pdf_options":
                rows = fn(samples, args.runs)
            elif name == "cli":
                rows = fn(samples, kinds)
            elif name == "collection":
                rows = fn(args.runs)
            elif name == "mcp":
                rows = fn()
            else:
                rows = fn(samples)
        except Exception as exc:
            print(f"  阶段失败: {type(exc).__name__}: {exc}", file=sys.stderr)
            rows = [{"error": f"{type(exc).__name__}: {exc}"}]
        payload[name] = rows
        print(f"[{name}] {len(rows)} 行，{time.perf_counter() - started:.1f}s", flush=True)

    json_path = DOCS / f"bench-{args.label}.json"
    # 合并而不是覆盖：分阶段跑（比如先全量、后单独补 av）时，
    # 覆盖会把前面阶段的数据抹掉——踩过一次，报告差点拿到空数据。
    if json_path.exists():
        try:
            previous = json.loads(json_path.read_text(encoding="utf-8"))
        except ValueError:
            previous = {}
        if isinstance(previous, dict):
            previous.update(payload)
            payload = previous
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, default=str),
                         encoding="utf-8")
    md_path = DOCS / f"bench-{args.label}.md"
    md_path.write_text(markdown_report(payload), encoding="utf-8")
    print(f"\n结果: {json_path}\n报告: {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
