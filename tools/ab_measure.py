#!/usr/bin/env python3
"""A/B 交错测量：同一批样本上交替测两个版本，抵消机器负载漂移。

为什么需要它：
前后两次跑基准（比如「基线」跑完再跑「调优」），中间机器负载会变——
本机实测就出现过「调优版整体变慢 35%」，但连**根本没被改动的文件**
（xlsx、音频、图片）都变慢了，说明是漂移不是改动。
交错测量把两个版本放在同一时间窗口里轮流测，取各自中位数，漂移就抵消了。

用法:
    # 比较当前工作区与 HEAD 的某个文件
    python tools/ab_measure.py --file src/docecho/converters/pdf.py

    # 比较两个指定文件
    python tools/ab_measure.py --a old_pdf.py --b new_pdf.py --target src/docecho/converters/pdf.py
"""

from __future__ import annotations

import argparse
import json
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MEASURE = r'''
import json, sys, time
sys.path.insert(0, {src!r})
from docecho.api import read_document
from docecho.options import ReadOptions

path = sys.argv[1]
runs = int(sys.argv[2])
opts = ReadOptions(use_cache=False)
read_document(path, opts)          # 预热：把转换器的导入开销排除掉
times = []
for _ in range(runs):
    started = time.perf_counter()
    read_document(path, opts)
    times.append(time.perf_counter() - started)
print(json.dumps({{"times": times}}))
'''


def measure(sample: Path, runs: int) -> list[float]:
    script = MEASURE.format(src=str(ROOT / "src"))
    proc = subprocess.run([sys.executable, "-c", script, str(sample), str(runs)],
                          capture_output=True, encoding="utf-8", errors="replace",
                          cwd=str(ROOT))
    if proc.returncode != 0:
        raise RuntimeError(f"测量失败 {sample}: {proc.stderr[-400:]}")
    return json.loads(proc.stdout.strip().splitlines()[-1])["times"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", default="", help="版本 A 的源文件（默认取 git HEAD）")
    ap.add_argument("--b", default="", help="版本 B 的源文件（默认取当前工作区）")
    ap.add_argument("--target", default="src/docecho/converters/pdf.py",
                    help="要被替换的源文件路径")
    ap.add_argument("--samples", default="", help="样本路径，逗号分隔（默认全部 PDF）")
    ap.add_argument("--rounds", type=int, default=3, help="交错轮数")
    ap.add_argument("--runs", type=int, default=1, help="每轮每个版本重复几次")
    args = ap.parse_args()

    target = ROOT / args.target
    variant_a = Path(args.a) if args.a else None
    variant_b = Path(args.b) if args.b else None

    if variant_a is None:
        original = (ROOT / "docs" / "tune" / ".ab_orig.py")
        original.parent.mkdir(parents=True, exist_ok=True)
        blob = subprocess.run(["git", "show", f"HEAD:{args.target}"], cwd=str(ROOT),
                              capture_output=True, check=True).stdout
        original.write_bytes(blob)
        variant_a = original
    if variant_b is None:
        # 快照一份：不然「B = 当前文件」和「目标文件」是同一个路径，复制会报错
        snapshot = ROOT / "docs" / "tune" / ".ab_new.py"
        snapshot.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(target, snapshot)
        variant_b = snapshot

    if args.samples:
        samples = [Path(s) if Path(s).is_absolute() else ROOT / s
                   for s in args.samples.split(",") if s]
    else:
        samples = sorted((ROOT / "samples").rglob("*.pdf"))
        samples = [p for p in samples if "encrypted" not in p.name
                   and "truncated" not in p.name]

    backup = target.read_bytes()
    results: dict[str, list[float]] = {}
    try:
        for sample in samples:
            times: dict[str, list[float]] = {"a": [], "b": []}
            for _ in range(args.rounds):
                for name, source in (("a", variant_a), ("b", variant_b)):
                    shutil.copyfile(source, target)
                    times[name].extend(measure(sample, args.runs))
            results[sample.name] = times
            ma = statistics.median(times["a"])
            mb = statistics.median(times["b"])
            print(f"{sample.name[:40]:40s} A={ma:7.3f}s  B={mb:7.3f}s  "
                  f"{ma / max(mb, 1e-9):5.2f}x  (A n={len(times['a'])}, B n={len(times['b'])})")
    finally:
        target.write_bytes(backup)

    print("\n合计:")
    total_a = sum(statistics.median(v["a"]) for v in results.values())
    total_b = sum(statistics.median(v["b"]) for v in results.values())
    print(f"  A={total_a:.3f}s  B={total_b:.3f}s  → {total_a / max(total_b, 1e-9):.2f}x")
    out = ROOT / "docs" / "tune" / "ab-measure.json"
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  明细: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
