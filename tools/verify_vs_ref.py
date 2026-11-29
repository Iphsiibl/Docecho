#!/usr/bin/env python3
"""把当前工作区的输出与某个 git 版本的输出逐样本对比。

用来回答一个问题：「这次改动到底改变了什么？」
- 完全相同的样本 → 改动对它们没有影响；
- 不同的样本 → 逐个列出，让人判断是有意为之还是意外。

用法:
    python tools/verify_vs_ref.py --ref 4f868bf
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs" / "tune"
HASH = ROOT / "tools" / "output_hash.py"


def hash_all(label: str) -> dict:
    proc = subprocess.run([sys.executable, str(HASH), label], cwd=str(ROOT),
                          capture_output=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        raise SystemExit(f"计算指纹失败: {proc.stderr[-500:]}")
    path = DOCS / f"hash-{label}.json"
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default="4f868bf", help="对比的 git 版本")
    ap.add_argument("--label", default="tuned")
    args = ap.parse_args()

    print(f"对比当前工作区 vs {args.ref} …")
    # 1) 当前工作区
    current = hash_all(f"{args.label}-current")

    # 2) 切到参照版本
    stash = subprocess.run(["git", "stash", "push", "-q"], cwd=str(ROOT),
                           capture_output=True)
    stashed = stash.returncode == 0
    try:
        subprocess.run(["git", "checkout", args.ref, "--", "src/"], cwd=str(ROOT), check=True)
        reference = hash_all(f"{args.label}-ref")
    finally:
        subprocess.run(["git", "checkout", "HEAD", "--", "src/"], cwd=str(ROOT), check=True)
        if stashed:
            subprocess.run(["git", "stash", "pop", "-q"], cwd=str(ROOT))

    same, changed = [], []
    for key in sorted(set(current) | set(reference)):
        a, b = current.get(key), reference.get(key)
        if a is None or b is None:
            changed.append((key, "有一边缺失"))
            continue
        if a["sha"] == b["sha"]:
            same.append(key)
        elif a["sha_ws"] == b["sha_ws"]:
            changed.append((key, f"仅空白不同（{b['chars']} → {a['chars']} 字符）"))
        else:
            changed.append((key, f"内容不同：{b['chars']} → {a['chars']} 字符"))

    print(f"\n完全相同 {len(same)} / {len(current)}")
    if changed:
        print("\n有差异的样本：")
        for key, note in changed:
            print(f"  {key:46s} {note}")
    out = DOCS / f"verify-{args.label}.json"
    out.write_text(json.dumps({"same": same, "changed": changed},
                               ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n明细: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
