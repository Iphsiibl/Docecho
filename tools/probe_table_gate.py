"""验证一个假设：表格的框线是「对齐的长竖线」，插图里的线是「散落的长短不一的线」。

假说成立的话，表格门控可以从「有竖线」升级成「有两条 x 坐标几乎相同、
长度都不短的竖线」，从而跳过那些只有插图线条的页
（实测 tracemonkey 论文：7 页过门控，但 find_tables 一张表都没找到，
白花 2.06s）。

用法:
    python tools/probe_table_gate.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, "src")

import pymupdf  # noqa: E402

PATHS = [
    "samples/pdf/en_paper_tracemonkey.pdf",
    "samples/pdf/zh_wiki_python.pdf",
    "samples/pdf/en_arxiv_attention.pdf",
    "samples/pdf/zh_wiki_microsoft.pdf",
]


def verticals(page, min_len: float = 6.0) -> list[tuple[float, float]]:
    """页面上的竖线：(x, 长度)。"""
    out: list[tuple[float, float]] = []
    try:
        drawings = page.get_cdrawings()
    except Exception:
        return out
    for drawing in drawings:
        for item in drawing.get("items", ()) or ():
            kind = item[0]
            if kind == "l":
                p1, p2 = item[1], item[2]
                x1, y1 = getattr(p1, "x", None), getattr(p1, "y", None)
                x2, y2 = getattr(p2, "x", None), getattr(p2, "y", None)
                if x1 is None:
                    x1, y1 = p1[0], p1[1]
                    x2, y2 = p2[0], p2[1]
                dx, dy = abs(x1 - x2), abs(y1 - y2)
                if dx <= 1.5 and dy >= min_len:
                    out.append((x1, dy))
            elif kind == "re":
                rect = item[1]
                try:
                    width = abs(rect.x1 - rect.x0)
                    height = abs(rect.y1 - rect.y0)
                except AttributeError:
                    continue
                if height >= min_len and width <= 2.5:
                    out.append((rect.x0, height))
    return out


def aligned_columns(lines: list[tuple[float, float]], min_len: float,
                    x_tol: float = 2.0) -> int:
    """有多少条竖线在 x 方向上「成列」（彼此相差不超过 x_tol）。"""
    best = 0
    for x, length in lines:
        if length < min_len:
            continue
        count = sum(1 for other_x, other_len in lines
                    if other_len >= min_len and abs(other_x - x) <= x_tol)
        best = max(best, count)
    return best


def main() -> None:
    for path in PATHS:
        doc = pymupdf.open(path)
        print(f"\n=== {Path(path).name}（{doc.page_count} 页）")
        for index, page in enumerate(doc, start=1):
            lines = verticals(page)
            if not lines:
                continue
            cols = aligned_columns(lines, 12.0)
            try:
                found = len(page.find_tables(use_layout=False).tables)
            except Exception:
                found = -1
            print(f"  p{index:>3}  竖线 {len(lines):>3} 条，最长 {max(l for _, l in lines):>6.1f}pt，"
                  f"对齐列数 {cols:>2} → find_tables {found} 张表")
        doc.close()


if __name__ == "__main__":
    main()
