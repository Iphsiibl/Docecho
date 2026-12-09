#!/usr/bin/env python3
"""给每个样本算一份「输出指纹」，用来验证调优前后输出是否一致。

用法:
    python tools/output_hash.py baseline          # 存到 docs/tune/hash-<label>.json
    python tools/output_hash.py tuned
    python tools/output_hash.py --compare a b     # 对比两份
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "samples"
DOCS = ROOT / "docs" / "tune"

sys.path.insert(0, str(ROOT / "src"))

from docecho.api import read_document  # noqa: E402
from docecho.options import ReadOptions  # noqa: E402

WS = re.compile(r"\s+")


def sample_paths() -> list[tuple[str, Path]]:
    out: list[tuple[str, Path]] = []
    for manifest in (SAMPLES / "manifest.json", SAMPLES / "extra" / "manifest.json"):
        if not manifest.exists():
            continue
        for item in json.loads(manifest.read_text(encoding="utf-8")):
            path = SAMPLES / item["path"]
            if path.exists() and path.is_file():
                out.append((item["path"], path))
    return sorted(out)


def fingerprint(text: str) -> dict:
    normalized = WS.sub("", text)
    return {
        "sha": hashlib.sha256(text.encode("utf-8")).hexdigest()[:16],
        "sha_ws": hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:16],
        "chars": len(text),
        "chars_ws": len(normalized),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("label", nargs="?")
    ap.add_argument("--compare", nargs=2, default=None)
    args = ap.parse_args()

    if args.compare:
        a = json.loads(Path(args.compare[0]).read_text(encoding="utf-8"))
        b = json.loads(Path(args.compare[1]).read_text(encoding="utf-8"))
        same = diff_ws = diff = 0
        for key in sorted(set(a) | set(b)):
            fa, fb = a.get(key), b.get(key)
            if fa is None or fb is None:
                print(f"  {key}: 一边没有")
                continue
            if fa["sha"] == fb["sha"]:
                same += 1
            elif fa["sha_ws"] == fb["sha_ws"]:
                diff_ws += 1
                print(f"  {key}: 仅空白不同（{fa['chars']} → {fb['chars']} 字符）")
            else:
                diff += 1
                print(f"  {key}: 内容不同！{fa['sha']} → {fb['sha']} "
                      f"（{fa['chars']} → {fb['chars']} 字符）")
        print(f"\n完全相同 {same} | 仅空白不同 {diff_ws} | 内容不同 {diff}")
        return 1 if diff else 0

    results: dict[str, dict] = {}
    for rel, path in sample_paths():
        try:
            doc = read_document(path, ReadOptions(use_cache=False))
            results[rel] = fingerprint(doc.text)
        except Exception as exc:
            results[rel] = {"sha": "ERROR", "sha_ws": "ERROR", "chars": 0,
                            "chars_ws": 0, "error": f"{type(exc).__name__}: {exc}"[:120]}
    DOCS.mkdir(parents=True, exist_ok=True)
    out = DOCS / f"hash-{args.label}.json"
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"写入 {out}（{len(results)} 份）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
