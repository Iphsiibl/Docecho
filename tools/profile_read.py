#!/usr/bin/env python3
"""性能剖析：看一次读取的时间到底花在哪。

用法:
    python tools/profile_read.py samples/pdf/zh_wiki_python.pdf
    python tools/profile_read.py samples/extra/pdf/xt_large.pdf --tables off
    python tools/profile_read.py <path> --top 30 --sort tottime
"""

from __future__ import annotations

import argparse
import cProfile
import io
import pstats
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from docecho.api import read_document  # noqa: E402
from docecho.options import ReadOptions  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--sort", default="cumulative")
    ap.add_argument("--tables", default="")
    ap.add_argument("--no-images", action="store_true")
    ap.add_argument("--repeat", type=int, default=1)
    args = ap.parse_args()

    path = Path(args.path)
    options = ReadOptions(use_cache=False)
    if args.tables:
        options.tables = args.tables
    if args.no_images:
        options.images = "none"

    # 先热身一次（把 import、字体缓存等一次性开销排除掉）
    read_document(path, options)

    started = time.perf_counter()
    profiler = cProfile.Profile()
    profiler.enable()
    for _ in range(args.repeat):
        read_document(path, options)
    profiler.disable()
    elapsed = time.perf_counter() - started

    print(f"\n{path.name}: {args.repeat} 次共 {elapsed:.3f}s "
          f"（平均 {elapsed / args.repeat:.3f}s）")

    buffer = io.StringIO()
    stats = pstats.Stats(profiler, stream=buffer)
    stats.sort_stats(args.sort).print_stats(args.top)
    print(buffer.getvalue())

    # 单独看 PyMuPDF 的原生调用占比
    print("=" * 72)
    print("按累计时间看前 20 个函数（含 PyMuPDF 原生调用）")
    stats2 = pstats.Stats(profiler)
    stats2.sort_stats("cumulative")
    for func, (cc, nc, tt, ct, callers) in sorted(
            stats2.stats.items(), key=lambda kv: -kv[1][3])[:20]:
        print(f"{ct:8.3f}s  {nc:7d}  {func[0].split('/')[-1]:28s} {func[2]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
