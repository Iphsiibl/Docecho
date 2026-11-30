#!/usr/bin/env python3
"""把基准结果压缩成一份速读摘要（控制台看重点，不看原始 JSON）。"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs" / "tune"


def _load(label: str) -> dict:
    path = Path(label)
    if not path.exists():
        path = DOCS / f"bench-{label}.json"
    return json.loads(path.read_text(encoding="utf-8"))


def compare(label_a: str, label_b: str) -> None:
    a = _load(label_a)
    b = _load(label_b)
    rows_a = {r.get("sample"): r for r in a.get("parse", []) if r.get("ok")}
    rows_b = {r.get("sample"): r for r in b.get("parse", []) if r.get("ok")}
    shared = sorted(set(rows_a) & set(rows_b))
    print(f"对比 {label_a} → {label_b}（{len(shared)} 个样本）\n")
    print(f"{'样本':46s} {'基线':>9s} {'之后':>9s} {'加速':>8s}  准确率变化")
    total_a = total_b = 0.0
    for key in shared:
        ra, rb = rows_a[key], rows_b[key]
        x, y = ra["median_s"], rb["median_s"]
        total_a += x
        total_b += y
        note = []
        for field in ("token_recall", "token_precision", "shingle_recall"):
            if field in ra and field in rb and abs(ra[field] - rb[field]) > 1e-9:
                note.append(f"{field} {ra[field]:.4f}→{rb[field]:.4f}")
        if ra.get("must_contain_ok") != rb.get("must_contain_ok"):
            note.append(f"must_contain {ra.get('must_contain_ok')}→{rb.get('must_contain_ok')}")
        if ra.get("tables_ok") != rb.get("tables_ok"):
            note.append(f"tables_ok {ra.get('tables_ok')}→{rb.get('tables_ok')}")
        print(f"{key[:46]:46s} {x:9.3f} {y:9.3f} {x / max(y, 1e-9):7.2f}x  "
              f"{' '.join(note) if note else '—'}")
    print(f"\n合计 {total_a:.3f}s → {total_b:.3f}s = {total_a / max(total_b, 1e-9):.2f}x")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("label", nargs="?", default="baseline")
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--vs", default="", help="与另一份基线对比")
    args = ap.parse_args()

    if args.vs:
        compare(args.label, args.vs)
        return 0

    data = _load(args.label)

    print(f"标签 {data['meta']['label']} | 样本 {data['meta']['sample_count']} "
          f"(公开 {data['meta']['public_count']} + 合成 {data['meta']['synthetic_count']}) "
          f"| runs={data['meta']['runs']}")

    parse_rows = [r for r in data.get("parse", []) if r.get("ok")]
    if parse_rows:
        print("\n=== 冷解析 TOP（按耗时）")
        for r in sorted(parse_rows, key=lambda x: -x["median_s"])[:args.top]:
            print(f"{r['median_s']:8.3f}s  {r['sample'][:44]:44s} "
                  f"{r['bytes']:>9,}B  chars={r['chars']:>7}  tbl={r.get('tables', 0)}")

        fid = [r for r in parse_rows if "token_recall" in r]
        print(f"\n=== 准确率（词级保留率最低的 {min(args.top, len(fid))} 个）")
        for r in sorted(fid, key=lambda x: x["token_recall"])[:args.top]:
            flags = []
            if not r.get("must_contain_ok"):
                flags.append("MISS " + str(r.get("missing"))[:70])
            if not r.get("must_not_contain_ok"):
                flags.append("LEAK " + str(r.get("leaked"))[:40])
            if "sections_ok" in r and not r["sections_ok"]:
                flags.append(f"sec {r.get('sections')}/{r.get('sections_expected')}")
            if "tables_ok" in r and not r["tables_ok"]:
                flags.append(f"tbl {r.get('tables')}/{r.get('tables_expected')}")
            print(f"rec={r['token_recall']:.4f} prec={r['token_precision']:.4f} "
                  f"sh={r['shingle_recall']:.4f}  {r['sample'][:40]:40s} {' '.join(flags)}")

        perfect = sum(1 for r in fid if r["token_recall"] >= 0.9999)
        print(f"\n词级保留率 = 1.0000 的样本：{perfect}/{len(fid)}")

    print("\n=== PDF 各开关（耗时与是否与默认一致）")
    for r in data.get("pdf_options", []):
        if not r.get("ok"):
            print(f"  {r.get('sample')} {r.get('variant')} 失败: {r.get('error')}")
            continue
        same = r.get("same_as_default")
        tag = "" if same is None else ("  同默认" if same else "  ⚠ 与默认不同")
        print(f"  {r['sample'][:38]:38s} {r['variant']:11s} "
              f"{r['median_s']:8.3f}s  chars={r['chars']:>7}  tbl={r['tables']}{tag}")

    print("\n=== 预算与续读")
    for r in data.get("budget", []):
        print(f"  {r['sample'][:38]:38s} budget={r['budget']:>5} chunks={r['chunks']:>3} "
              f"coverage={r['coverage']:.3f} {r['seconds']:7.1f}s "
              f"stuck={r.get('cursor_stuck')}")

    print("\n=== 结构视图")
    for r in data.get("outline", []):
        print(f"  {r['sample'][:38]:38s} full={r['full_chars']:>7} outline={r['outline_chars']:>6} "
              f"ratio={r['ratio']:.3f} toc={r['toc_entries']:>3} "
              f"headings={r['headings_actual']}/{r['headings_expected']}")

    print("\n=== 检索")
    for r in data.get("search", []):
        print(f"  {r['sample'][:34]:34s} {r['pattern'][:18]:18s} "
              f"出现次数 期望={r['expected_occurrences']:>4} 实际={r['actual_occurrences']:>4} "
              f"({r['occurrence_ratio']:.3f})  命中行数={r['total_hits']:>4} {r['seconds']:6.3f}s")

    print("\n=== 缓存")
    for r in data.get("cache", []):
        print(f"  {r['sample'][:38]:38s} cold={r['cold_s']:7.3f}s warm={r['warm2_s']:7.3f}s "
              f"x{r['speedup']:<6} warm={r['cache_warm']} changed={r['cache_changed']}")

    print("\n=== 目录模式")
    for r in data.get("collection", []):
        print(f"  serial={r['serial_s']}s parallel={r['parallel_s']}s x{r['speedup']} "
              f"same={r['same_text']} files={r['file_count']} skipped={r['skipped']}")

    print("\n=== 边界")
    for r in data.get("errors", []):
        print(f"  {r['sample'][:38]:38s} ok={r['ok']}  {r['message'][:80]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
