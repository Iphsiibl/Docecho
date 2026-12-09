#!/usr/bin/env python3
"""分析 HTML 转换器丢了哪些内容：拿参考文本跟输出逐段比对。

网页的「参考文本」= BeautifulSoup 抽出的全部文字（不做任何删减），
docecho 的输出只取它认识的标签。两边差出来的，就是被丢掉的内容。

用法:
    python tools/analyze_html_loss.py samples/html/zh_wikipedia.html
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from docecho.api import read_document  # noqa: E402
from docecho.options import ReadOptions  # noqa: E402

TOKEN = re.compile(r"[0-9a-z一-鿿]+")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    args = ap.parse_args()
    path = Path(args.path)

    from bs4 import BeautifulSoup

    soup = BeautifulSoup(path.read_text(encoding="utf-8", errors="ignore"), "html.parser")
    for tag in soup(["script", "style", "noscript", "iframe", "svg", "canvas", "form"]):
        tag.decompose()
    ref = soup.get_text("\n")

    doc = read_document(path, ReadOptions(use_cache=False))
    out = doc.text

    ref_tokens = Counter(TOKEN.findall(ref.lower()))
    out_tokens = Counter(TOKEN.findall(out.lower()))
    lost = ref_tokens - out_tokens
    total_ref = sum(ref_tokens.values())
    total_lost = sum(lost.values())
    print(f"{path.name}")
    print(f"  参考 token {total_ref}，输出 token {sum(out_tokens.values())}，"
          f"丢失 {total_lost}（{total_lost / max(1, total_ref):.2%}）")
    print("  丢得最多的词:", dict(lost.most_common(25)))

    # 看看丢的内容落在哪些标签里
    print("\n  按标签统计丢失比例（该标签的文字有多少没进输出）：")
    for tag_name in ("p", "li", "dd", "dt", "h4", "h5", "h6", "div", "span", "td",
                     "th", "caption", "figcaption", "cite", "sup", "sub", "table",
                     "blockquote", "pre", "a", "b", "i", "code", "small", "abbr"):
        tags = soup.find_all(tag_name)
        if not tags:
            continue
        text = " ".join(t.get_text(" ", strip=True) for t in tags)
        tokens = Counter(TOKEN.findall(text.lower()))
        if not tokens:
            continue
        lost_here = sum((tokens - out_tokens).values())
        ratio = lost_here / sum(tokens.values())
        if ratio > 0.05:
            print(f"    <{tag_name}> x{len(tags):<5} 丢 {ratio:6.1%}  "
                  f"（{sum(tokens.values())} 词）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
