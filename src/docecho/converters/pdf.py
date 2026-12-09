"""PDF 转换：文本层 + 表格还原 + 标题层级识别 + 图片提取。

原则：忠实优先。文本按原始行保留，表格还原为 Markdown 表格，
无文本层的页面标记出来（交给 OCR 插件补），不做任何摘要。

性能要点（实测于本机 CPU，Ryzen 7 5875U，无 GPU）：
  * `page.get_text("dict")` 一次即可还原纯文本，不要再调 `get_text("text")`（省 ~1/3 时间）。
  * `page.find_tables()` 默认会跑 ONNX 版面模型：64 页 37s；显式 `use_layout=False`
    只要 12s，而且检出的表格更多（9 vs 6）→ 一律关掉版面模型。
  * 表格识别只在"页面上有竖线"时才做：lines_strict 靠竖线分列，没有竖线的页面
    永远识别不出表格（实测 119 页里真正有表的只有 10 页，每页都 ≥4 条竖线，
    而"只有横线"的页面 find_tables 一张表也找不到）。竖线统计是几乎零成本的
    精确门控（实测召回 100%，且 64 页 PDF 的抽表耗时 8.5s → 0.6s）。
"""

from __future__ import annotations

import collections
import re
from pathlib import Path

from ..assets import AssetStore
from ..errors import DocechoError
from ..ir import Block, Document, Section
from ..options import ReadOptions

_WORD = re.compile(r"[0-9a-z]+|[\u4e00-\u9fff]")

# 页级并行（实测不划算，已放弃，留着这段结论免得后人再踩一遍）：
# 文本提取占 PDF 解析时间的一半以上（中文维基 64 页：57%），看着很该并行，
# 但实测：
#   25 页真实文档   串行 1.553s / 4 进程 1.900s / 7 进程 2.071s
#   320 页大文档    串行 0.501s / 并行 0.841s
#   64 页中文维基   串行 2.6s  / 并行 ≈ 持平（1.04×）
# 起进程 0.43s + 子进程各自导入并重新打开 PDF，固定成本摊不开，
# 进程越多反而越慢。线程更不行：PyMuPDF 不释放 GIL，
# 实测 1/2/4/8 线程耗时完全一样（1.6s）。
# 真要并行，粒度得是「整个文件」而不是「一页」——目录模式就是那么做的。
PARALLEL_NOTE = "页级并行实测不划算，见 _parse_range 上方注释"


def _cell_text(cell) -> str:
    """表格单元格：把换行压成空格。

    PDF 表格单元格里常常有多行文字；直接输出会破坏 Markdown 表格的列对齐
    （`|` 分隔的行数和列数对不上）。
    """
    return " ".join((cell or "").split())


def _span_size(span: dict) -> float:
    return float(span.get("size") or 0)


def _body_size(page_dict: dict) -> float:
    """正文字号：按字符数加权的字号中位数。

    用「每个字号各占多少字符」直接算中位数，不把字号按字符数展开成一个大列表
    ——一页两千字就是两千个元素，展开再排序纯属浪费。
    语义与 statistics.median(展开后的列表) 完全一致（含偶数个时取中间两数的平均）。
    """
    counts: dict[float, int] = {}
    total = 0
    for block in page_dict.get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                txt = span.get("text", "")
                if txt.strip():
                    size = _span_size(span)
                    length = len(txt)
                    counts[size] = counts.get(size, 0) + length
                    total += length
    if not total:
        return 0.0

    def kth(index: int) -> float:
        """展开后的列表里第 index 个（0 起）元素。"""
        seen = 0
        for size in sorted(counts):
            seen += counts[size]
            if index < seen:
                return size
        return max(counts)

    if total % 2:
        return kth(total // 2)
    return (kth(total // 2 - 1) + kth(total // 2)) / 2


def _heading_level(size: float, body: float) -> int:
    if not body or size < body * 1.15:
        return 0
    if size >= body * 1.9:
        return 1
    if size >= body * 1.45:
        return 2
    return 3


def _block_lines(block: dict) -> list[str]:
    lines: list[str] = []
    for line in block.get("lines", []):
        text = "".join(span.get("text", "") for span in line.get("spans", []))
        lines.append(text.rstrip())
    return lines


def _ruling_stats(page) -> tuple[int, int]:
    """统计页面上的水平线/垂直线数量（表格边框）。

    用于"这一页有没有可能存在表格"的精确门控：lines_strict 策略靠竖线分列，
    没有竖线的页面跑 find_tables 也不会有结果，跳过即可。
    """
    horizontal = vertical = 0
    try:
        drawings = page.get_cdrawings()
    except Exception:
        return 0, 0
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
                if dy <= 1.5 and dx >= 12:
                    horizontal += 1
                elif dx <= 1.5 and dy >= 6:
                    vertical += 1
            elif kind == "re":
                rect = item[1]
                try:
                    width = abs(rect.x1 - rect.x0)
                    height = abs(rect.y1 - rect.y0)
                except AttributeError:
                    values = [v for v in rect if isinstance(v, (int, float))]
                    if len(values) != 4:
                        continue
                    width, height = abs(values[2] - values[0]), abs(values[3] - values[1])
                if width >= 12 and height <= 2.5:
                    horizontal += 1
                elif height >= 6 and width <= 2.5:
                    vertical += 1
    return horizontal, vertical


def _find_tables(page) -> list:
    """抽表：只跑画线策略（lines_strict），显式关闭 ONNX 版面模型。

    不用版面模型（use_layout=True）是有原因的：它虽然能认出"无框线表格"，
    但抽出来的行/列会错位合并（实测 arxiv 第 6 页的复杂度对比表会变成 2 行、
    每列把 4 个值挤在一起），比纯文本更糟；strategy="text" 更会把整页切碎。
    所以这里只还原"有画线"的表格——画线本身就是可靠的结构信息，
    没有画线的表格保留完整文字（词级保留率仍是 1.0）。
    """
    try:
        found = page.find_tables(use_layout=False)
    except TypeError:  # 老版本 pymupdf 没有 use_layout 参数
        try:
            found = page.find_tables()
        except Exception:
            return []
    except Exception:
        return []
    return list(getattr(found, "tables", []) or [])


def _table_cells(table, rows: list[list[str]]) -> list[tuple[tuple, str]]:
    """表格的单元格：[(bbox, 文本)]，按行优先。

    有了单元格 bbox，才能回答「这段文字对应哪一个格子」。
    只跟整张表的文本比对是不够的：同一个词在别的格子出现时，会掩盖
    本格子被截断的字——实测 arXiv 论文里 "application" 被抽成 "applicati"，
    因为表里另一处也有 "application"，整表比对就以为「已经表达过了」，
    于是把原文丢掉，那两个字永远回不来了。
    """
    out: list[tuple[tuple, str]] = []
    try:
        table_rows = list(getattr(table, "rows", []) or [])
    except Exception:
        return out
    for index, row in enumerate(table_rows):
        if index >= len(rows):
            break
        try:
            cell_boxes = list(getattr(row, "cells", ()) or ())
        except Exception:
            continue
        texts = rows[index]
        for col, cell_bbox in enumerate(cell_boxes):
            if col >= len(texts):
                break
            text = texts[col]
            if not text or not cell_bbox:
                continue
            try:
                out.append((tuple(cell_bbox), text))
            except TypeError:
                continue
    return out


def _covered_cells_text(bbox, cells: list[tuple[tuple, str]]) -> str:
    """这个文本块盖住的那些单元格的文字（按阅读顺序拼起来）。

    盖住判定：单元格被文本块覆盖 ≥ 50% 的面积才算。
    只擦到一点边的（比如压在表格边框上的标题）不算，
    否则会把不属于这个格的文字也算进来，比对就失真了。
    """
    if not bbox or not cells:
        return ""
    x0, y0, x1, y1 = bbox
    picked: list[tuple[float, float, str]] = []
    for cell_bbox, text in cells:
        cx0, cy0, cx1, cy1 = cell_bbox
        ix0, iy0 = max(x0, cx0), max(y0, cy0)
        ix1, iy1 = min(x1, cx1), min(y1, cy1)
        if ix1 <= ix0 or iy1 <= iy0:
            continue
        inter = (ix1 - ix0) * (iy1 - iy0)
        area = (cx1 - cx0) * (cy1 - cy0)
        if area <= 0 or inter / area < 0.5:
            continue
        picked.append((cy0, cx0, text))
    if not picked:
        return ""
    picked.sort()
    return " ".join(text for _, _, text in picked)


def _table_blocks(page, options: ReadOptions) -> tuple[list[Block], list[tuple[tuple, str]],
                                                        list[tuple[tuple, str]]]:
    """返回 (表格块, [(表 bbox, 表文本)], [(单元格 bbox, 单元格文本)])。"""
    blocks: list[Block] = []
    boxes: list[tuple[tuple, str]] = []
    cells: list[tuple[tuple, str]] = []
    for table in _find_tables(page):
        try:
            data = table.extract()
        except Exception:
            continue
        if not data:
            continue
        rows = [[_cell_text(cell) for cell in row] for row in data]
        rows = [r for r in rows if any(c for c in r)]
        if not rows:
            continue
        blocks.append(Block(kind="table", rows=rows, header=True,
                            meta={"bbox": list(table.bbox) if table.bbox else None}))
        if table.bbox:
            # 单元格之间必须留分隔：直接拼起来会把上一格的「1,234.00」和
            # 下一格的「2024-01-15」粘成一个 token（002024），两边对不上，
            # 结果是表格里的字被原样再输出一遍。
            flat = " ".join(" ".join(row) for row in rows)
            boxes.append((tuple(table.bbox), flat))
        cells.extend(_table_cells(table, rows))
    return blocks, boxes, cells


def _text_represented(block_text: str, table_text: str, tolerance: float = 0.0) -> bool:
    """判断文本块的内容是否已经被表格单元格完整表达。

    按"词"做多重集比较（忽略顺序与空白）：如果块里的词都能在表格文本里找到，
    说明表格已经包含这段内容，可以丢掉原始文本块（避免重复）；
    只要缺了一点（表格抽取时丢了字，或表格 bbox 误吞了正文），
    就保留原始文本块——宁可重复也不丢字。

    分词规则：**中文按单字切**（`[0-9a-z]+|[一-鿿]`），英文/数字按词切。
    这一点很关键：中文没有空格，按整段切会把「合同1,234.00」切成一个词，
    而表格文本是各单元格拼接起来的（中间没有分隔符），两边永远对不上——
    结果就是表格里的每个字都被原样再输出一遍（实测精确率掉到 0.30，
    中文维基这类「表里是中文」的文档受害最重）。
    按单字切以后，「合同」「1」「234」「00」逐个对得上，重复就消失了。

    容差默认 0：必须**一字不差**才算「已经表达」。
    宁可多输出一遍，也不能少一个字——这是这个工具的底线。
    """
    words = _WORD.findall(block_text.lower())
    if not words:
        return True
    pool = collections.Counter(_WORD.findall(table_text.lower()))
    missing = 0
    for word in words:
        if pool[word] > 0:
            pool[word] -= 1
        else:
            missing += 1
    return missing / len(words) <= tolerance


def _covered_ratio(bbox, boxes: list[tuple]) -> float:
    """文本块被表格 bbox 覆盖的比例（0~1）。

    只有覆盖比例够高才丢掉原始文本块（表格里已经有一份），
    避免表格 bbox 画得偏大时把整段正文一起吞掉。
    """
    if not bbox or not boxes:
        return 0.0
    x0, y0, x1, y1 = bbox
    area = max(0.0, x1 - x0) * max(0.0, y1 - y0)
    if area <= 0:
        return 0.0
    covered = 0.0
    for bx0, by0, bx1, by1 in boxes:
        ix0, iy0 = max(x0, bx0), max(y0, by0)
        ix1, iy1 = min(x1, bx1), min(y1, by1)
        if ix1 > ix0 and iy1 > iy0:
            covered += (ix1 - ix0) * (iy1 - iy0)
    return min(1.0, covered / area)


def _parse_page(doc, page, page_number: int, options: ReadOptions, assets: AssetStore,
                mode: str) -> tuple[Section, int, int, bool]:
    """解析一页：返回 (这一节的 IR, 表格数, 图片数, 是否需要 OCR)。"""
    section = Section(label=f"page {page_number}", anchor=f"page:{page_number}")
    page_dict = page.get_text("dict")
    body = _body_size(page_dict)

    # 一次性把每个文本块的正文取出来：后面判断「这页有没有文本层」、
    # 拼正文都用它，不用把同样的行再拼一遍。
    text_blocks: list[tuple[dict, str]] = []
    has_text = False
    for block in page_dict.get("blocks", []):
        if block.get("type") != 0:
            continue
        text = "\n".join(_block_lines(block)).strip("\n")
        if not text.strip():
            continue
        text_blocks.append((block, text))
        has_text = True

    table_blocks: list[Block] = []
    table_boxes: list[tuple[tuple, str]] = []
    table_cells: list[tuple[tuple, str]] = []
    table_count = 0
    if mode != "off":
        _, vertical = _ruling_stats(page)
        # 门控：只有竖线的页面才可能有表格（lines_strict 靠竖线分列）。
        # 实测 119 页里真正有表的 10 页全都 ≥4 条竖线，而只有横线的页面
        # 一张表也识别不出来 → 跳过它们不丢内容，却省下大部分抽表时间。
        if mode == "on" or vertical:
            table_blocks, table_boxes, table_cells = _table_blocks(page, options)
            table_count = len(table_blocks)

    items: list[tuple[float, str, object]] = []
    for block, text in text_blocks:
        bbox = block.get("bbox")
        if bbox:
            # 逐单元格比对：这段文字对应的格子里的内容，和它是不是一样。
            # 对得上 → 说明表格已经以单元格的形态表达了它，丢掉原文（去重）；
            # 对不上 → 保留原文（宁可重复也不丢字）。
            expected = _covered_cells_text(bbox, table_cells)
            if not expected:
                # 拿不到单元格信息时退回整表比对
                expected = " ".join(tbl_text for box, tbl_text in table_boxes
                                    if _covered_ratio(bbox, [box]) >= 0.75)
            if expected and _text_represented(text, expected):
                continue  # 这段文字已经以表格单元格的形态输出了
        items.append((bbox[1], "text", (block, text)))

    for block in table_blocks:
        bbox = block.meta.get("bbox")
        top = float(bbox[1]) if bbox else 0.0
        items.append((top, "table", block))

    items.sort(key=lambda item: item[0])

    for _, kind, payload in items:
        if kind == "table":
            section.add(payload)  # type: ignore[arg-type]
            continue
        block_dict, text = payload  # type: ignore[misc]
        size = max((_span_size(s) for line in block_dict.get("lines", [])
                     for s in line.get("spans", []) if s.get("text", "").strip()), default=0.0)
        level = _heading_level(size, body)
        if level:
            section.add(Block(kind="heading", text=text.strip(), level=level))
        else:
            section.add(Block(kind="text", text=text))

    if not has_text:
        section.add(Block(kind="note", text="（本页没有文本层，需要 OCR 才能读取内容）"))

    image_count = 0
    if options.images == "refs":
        for img_index, img in enumerate(page.get_images(full=True), start=1):
            xref = img[0]
            try:
                data = doc.extract_image(xref)
            except Exception:
                continue
            ext = data.get("ext", "png")
            rel = assets.save(data["image"], f"p{page_number}-img{img_index}.{ext}")
            if rel:
                section.add(Block(kind="image", src=rel, text=f"第 {page_number} 页图片 {img_index}"))
                image_count += 1

    return section, table_count, image_count, not has_text


def _parse_range(doc, start: int, end: int, options: ReadOptions, assets: AssetStore,
                 mode: str) -> tuple[list[Section], int, int, list[int]]:
    """串行解析第 [start, end) 页。"""
    sections: list[Section] = []
    tables = images = 0
    needs: list[int] = []
    for index in range(start, end):
        section, table_count, image_count, need_ocr = _parse_page(
            doc, doc[index], index + 1, options, assets, mode)
        sections.append(section)
        tables += table_count
        images += image_count
        if need_ocr:
            needs.append(index + 1)
    return sections, tables, images, needs


def convert(path: Path, options: ReadOptions, assets: AssetStore) -> Document:
    try:
        import pymupdf
    except ImportError as exc:  # pragma: no cover
        raise DocechoError("缺少 pymupdf，请先安装 docecho 的基础依赖") from exc

    try:
        doc = pymupdf.open(path)
    except Exception as exc:
        raise DocechoError(f"无法打开 PDF: {exc}") from exc

    if doc.needs_pass:
        # 加密文档：PyMuPDF 能打开，但一读页面就抛 ValueError，
        # 那个英文报错对用户没意义。这里提前拦下来，给一句能看懂的话。
        doc.close()
        raise DocechoError("无法打开 PDF: 文档已加密，需要口令才能读取（请先解密再读）")

    image_count = 0
    table_count = 0
    sections: list[Section] = []
    needs_ocr: list[int] = []
    mode = getattr(options, "tables", "auto")
    if mode not in ("off", "auto", "on"):
        mode = "auto"

    total_pages = doc.page_count

    # 曾经试过「页级并行」：把页分给多个进程同时解析。
    # 实测不划算，已经放弃（原因写在 PARALLEL_NOTE 里）：
    # 25 页真实文档串行 1.55s、并行 1.90s；320 页大文档串行 0.50s、并行 0.84s。
    # 起进程 + 子进程里重新导入 + 各自打开 PDF 的固定成本摊不开。
    sections, table_count, image_count, needs_ocr = _parse_range(
        doc, 0, total_pages, options, assets, mode)

    meta = {
        "engine": f"pymupdf {getattr(pymupdf, '__version__', '')}".strip(),
        "pages": doc.page_count,
        "tables_mode": mode,
    }
    if table_count:
        meta["tables"] = table_count
    if needs_ocr:
        meta["needs_ocr"] = needs_ocr
        meta["ocr_hint"] = "部分页面无文本层，用 docecho plugin add ocr 安装后重读"
    if image_count:
        meta["images_extracted"] = image_count
    doc.close()

    return Document(source=str(path), kind="pdf", sections=sections, meta=meta)
