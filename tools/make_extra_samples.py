#!/usr/bin/env python3
"""生成合成测试素材到 samples/extra/，每份素材带机器可读的真值。

为什么要自己生成（而不是只用 tools/fetch_samples.py）：
- 公开样本覆盖不到边界：无框线表格、加密 PDF、扫描件、混合扫描文档、
  旧版 Office、超大表、各种编码的 CSV、损坏文件……；
- 合成素材的「真值」是已知且精确的：这一页该有几个标题、这张表该是几行几列、
  这段音频该转写成什么字——这正是做准确度基线最需要的；
- 全部可复现：重跑这个脚本就得到同样的素材（同样的内容、同样的真值）。

另外补两个仓库自带脚本缺的东西：
- samples/pdf/scanned_zh.pdf / samples/scanned_en.pdf：
  tools/acceptance.py 的 OCR_TRUTH 引用了它们，但 tools/fetch_samples.py 从不生成，
  于是那一项验收永远只能报「样本缺失」。这里补上。

用法:
    python tools/make_extra_samples.py            # 缺文件才生成
    python tools/make_extra_samples.py --force    # 全部重生成
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "samples"
EXTRA = SAMPLES / "extra"

# 中文字体：优先用系统字体文件（覆盖完整、无截断），
# 找不到再退回 PyMuPDF 内置的 china-s。
# 注意：内置 china-s 的 insert_text 会把长 ASCII 行截断到 51 个字符
# （实测 "Results are cached by content hash to avoid repeate"），
# 那会污染「该读出哪些字」的真值，所以这里必须用真实字体文件。
FONT_NAME = "xtfont"
_FONT_CANDIDATES = (
    r"C:\Windows\Fonts\simhei.ttf",
    r"C:\Windows\Fonts\msyh.ttc",
    r"C:\Windows\Fonts\simsun.ttc",
)
_font_file: str | None = None


def _font() -> str | None:
    global _font_file
    if _font_file is None:
        _font_file = ""
        for candidate in _FONT_CANDIDATES:
            if Path(candidate).exists():
                _font_file = candidate
                break
    return _font_file or None


def put(page, x: float, y: float, text: str, size: float = 10.5) -> None:
    """在页面上写一行字（统一走真实字体文件，避免内置字体截断长 ASCII 行）。"""
    path = _font()
    if path:
        page.insert_text((x, y), text, fontname=FONT_NAME, fontfile=path, fontsize=size)
    else:
        page.insert_text((x, y), text, fontname="china-s", fontsize=size)


records: list[dict] = []


def record(rel: str, kind: str, note: str, truth: dict) -> None:
    """登记一份素材的真值。rel 相对 samples/。"""
    records.append({
        "path": rel,
        "kind": kind,
        "note": note,
        "bytes": (SAMPLES / rel).stat().st_size if (SAMPLES / rel).exists() else 0,
        "truth": truth,
    })


def out(rel: str) -> Path:
    path = SAMPLES / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def ffmpeg() -> str | None:
    found = shutil.which("ffmpeg")
    if found:
        return found
    local = Path.home() / ".local" / "share" / "docecho" / "plugins" / "media" / "ffmpeg.exe"
    return str(local) if local.exists() else None


def run_ffmpeg(args: list[str]) -> bool:
    exe = ffmpeg()
    if not exe:
        print("  跳过（找不到 ffmpeg）", file=sys.stderr)
        return False
    proc = subprocess.run([exe, "-hide_banner", "-loglevel", "error", "-y", *args],
                          capture_output=True)
    if proc.returncode != 0:
        print(f"  ffmpeg 失败: {proc.stderr.decode('utf-8', 'replace')[-300:]}",
              file=sys.stderr)
        return False
    return True


# ===================================================================== PDF
def _draw_table(page, rows: list[list[str]], *, ruled: bool,
                left: float = 60.0, top: float = 110.0,
                width: float = 320.0, height: float = 140.0) -> None:
    """把一张表画到页面上。ruled=True 时画出全部框线（能被表格识别认出来）。"""
    import pymupdf

    nrows, ncols = len(rows), max(len(r) for r in rows)
    if ruled:
        for r in range(nrows + 1):
            y = top + r * height / nrows
            page.draw_line(pymupdf.Point(left, y), pymupdf.Point(left + width, y))
        for c in range(ncols + 1):
            x = left + c * width / ncols
            page.draw_line(pymupdf.Point(x, top), pymupdf.Point(x, top + height))
    for r, row in enumerate(rows):
        for c, cell in enumerate(row):
            x = left + c * width / ncols + 6
            y = top + r * height / nrows + 18
            put(page, x, y, cell, 10)


TABLE_ROWS = [
    ["项目", "金额", "日期"],
    ["合同", "1,234.00", "2024-01-15"],
    ["设备", "56,780.50", "2024-02-20"],
    ["服务", "890.00", "2024-03-01"],
]


def gen_ruled_table() -> None:
    import pymupdf

    path = out("extra/pdf/xt_ruled_table.pdf")
    doc = pymupdf.open()
    page = doc.new_page()
    put(page, 60, 70, "合同清单 Contract List", 16)
    put(page, 60, 92, "编号 A-2024-0018", 10)
    _draw_table(page, TABLE_ROWS, ruled=True)
    put(page, 60, 280, "合计 58,904.50", 11)
    try:
        doc.subset_fonts()   # 只嵌入用到的字形，否则每个 PDF 背上 10MB 字体
    except Exception:
        pass
    doc.save(str(path))
    doc.close()
    record("extra/pdf/xt_ruled_table.pdf", "pdf",
           "带框线表格的发票：有画线 → 应该还原成 Markdown 表格",
           {"sections": 1, "tables": 1, "table_shape": [4, 3],
            "must_contain": ["合同清单", "A-2024-0018", "1,234.00", "56,780.50",
                             "2024-01-15", "项目", "金额", "58,904.50"],
            "must_not_contain": []})


def gen_borderless_table() -> None:
    import pymupdf

    path = out("extra/pdf/xt_borderless_table.pdf")
    doc = pymupdf.open()
    page = doc.new_page()
    put(page, 60, 70, "合同清单 Contract List", 16)
    put(page, 60, 92, "编号 A-2024-0018", 10)
    _draw_table(page, TABLE_ROWS, ruled=False)
    put(page, 60, 280, "合计 58,904.50", 11)
    try:
        doc.subset_fonts()   # 只嵌入用到的字形，否则每个 PDF 背上 10MB 字体
    except Exception:
        pass
    doc.save(str(path))
    doc.close()
    record("extra/pdf/xt_borderless_table.pdf", "pdf",
           "无框线表格：已知限制是不还原成表格，但文字必须一字不丢",
           {"sections": 1, "tables": 0,
            "must_contain": ["合同清单", "1,234.00", "56,780.50", "2024-01-15",
                             "项目", "金额", "58,904.50"],
            "must_not_contain": []})


CJK_PAGES = [
    {
        "heading": "第一章 引言",
        "body": [
            "本文档介绍文档转换工具的核心设计。",
            "系统由入口、转换器与渲染三层组成。",
            "关键指标是词级保留率，必须达到 0.99 以上。",
            "English paragraph mixed in for tokenization checks.",
            "金额 1,234.00 与日期 2024-03-15 必须原样保留。",
        ],
    },
    {
        "heading": "第二章 方法",
        "body": [
            "先识别文件类型，再选择对应的解析器。",
            "PDF 走 PyMuPDF，Word 走 python-docx。",
            "Results are cached by content hash to avoid repeated work.",
            "目录模式会用进程池并行解析多个文件。",
            "输出可以是 Markdown、纯文本或者 JSON。",
        ],
    },
    {
        "heading": "第三章 结论",
        "body": [
            "忠实优先：只转换，不摘要。",
            "所有金额、日期、编号原样保留。",
            "Each page keeps its own anchor so citations stay precise.",
            "截断时给出 next_cursor，可以链式续读。",
            "检索只返回命中的片段，不必把全文塞进上下文。",
        ],
    },
]


def gen_cjk_mixed() -> None:
    import pymupdf

    path = out("extra/pdf/xt_cjk_mixed.pdf")
    doc = pymupdf.open()
    for spec in CJK_PAGES:
        page = doc.new_page()
        put(page, 60, 70, spec["heading"], 18)
        y = 110.0
        for line in spec["body"]:
            put(page, 60, y, line, 10.5)
            y += 22
    try:
        doc.subset_fonts()   # 只嵌入用到的字形，否则每个 PDF 背上 10MB 字体
    except Exception:
        pass
    doc.save(str(path))
    doc.close()
    record("extra/pdf/xt_cjk_mixed.pdf", "pdf",
           "中英混排三页，每页一个标题：标题层级与逐字保真都要对",
           {"sections": 3, "headings": 3,
            "must_contain": [spec["heading"] for spec in CJK_PAGES]
                           + [line for spec in CJK_PAGES for line in spec["body"]],
            "must_not_contain": []})


BOOKMARK_PAGES = [
    ("第 1 章 概述", ["概述段落第一行，包含编号 1,000 与日期 2024-01-01。",
                   "概述段落第二行，纯中文，无数字。"]),
    ("第 2 章 背景", ["背景说明第一行，提到 2023 年的统计数字 42,000。",
                   "背景说明第二行。"]),
    ("第 3 章 方法", ["方法描述第一行，步骤编号 A-1 到 A-9。",
                   "方法描述第二行。"]),
    ("第 4 章 实验", ["实验设置第一行，参数 lr=0.001，batch=32。",
                   "实验结果第一行，准确率 99.2%。"]),
    ("第 5 章 讨论", ["讨论第一行。", "讨论第二行，误差 0.008。"]),
    ("第 6 章 结论", ["结论第一行。", "致谢：感谢所有贡献者。"]),
]


def gen_bookmarked() -> None:
    import pymupdf

    path = out("extra/pdf/xt_bookmarked.pdf")
    doc = pymupdf.open()
    toc = []
    for index, (title, lines) in enumerate(BOOKMARK_PAGES, start=1):
        page = doc.new_page()
        put(page, 60, 70, title, 20)
        y = 110.0
        for line in lines:
            put(page, 60, y, line, 10.5)
            y += 22
        toc.append([1, title, index])
    doc.set_toc(toc)
    try:
        doc.subset_fonts()   # 只嵌入用到的字形，否则每个 PDF 背上 10MB 字体
    except Exception:
        pass
    doc.save(str(path))
    doc.close()
    record("extra/pdf/xt_bookmarked.pdf", "pdf",
           "带 PDF 书签（outline）的六页文档：书签标题就是标题识别的真值",
           {"sections": 6, "headings": 6,
            "must_contain": [title for title, _ in BOOKMARK_PAGES],
            "must_not_contain": [],
            "toc_titles": [title for title, _ in BOOKMARK_PAGES]})


def gen_scanned_pdfs() -> None:
    """扫描件：把公开图片原样塞进 PDF（没有文本层）→ 触发 OCR 路径。

    这两个文件放在 samples/pdf/ 下，是为了让 tools/acceptance.py 的 OCR_TRUTH
    真正有样本可用（它引用的就是这两个路径）。
    """
    import pymupdf

    sources = [
        ("images/zh_easyocr_chinese.jpg", "pdf/scanned_zh.pdf",
         "西 315 愚园路 东 309 W Yuyuan Rd. E"),
        ("images/en_easyocr_english.png", "pdf/scanned_en.pdf",
         "Reduce your risk of coronavirus infection: "
         "Clean hands with soap and water or alcohol-based hand rub "
         "Cover nose and mouth when coughing and sneezing with tissue or flexed elbow "
         "Avoid close contact with anyone with cold or flu-like symptoms "
         "Thoroughly cook meat and eggs "
         "No unprotected contact with live wild or farm animals "
         "World Health Organization"),
    ]
    for rel, target, truth_text in sources:
        src = SAMPLES / rel
        if not src.exists():
            print(f"  跳过 {target}（缺 {rel}，先跑 tools/fetch_samples.py）", file=sys.stderr)
            continue
        path = out(target)
        doc = pymupdf.open()
        page = doc.new_page(width=595, height=842)
        page.insert_image(page.rect, filename=str(src))
        doc.save(str(path))
        doc.close()
        record(target, "pdf",
               "扫描件（纯图片、无文本层）：必须靠 OCR 才有内容",
               {"sections": 1, "ocr_text": truth_text, "needs_ocr": True,
                "must_contain": [], "must_not_contain": []})


def gen_mixed_scan() -> None:
    import pymupdf

    src = SAMPLES / "images/zh_easyocr_chinese.jpg"
    if not src.exists():
        print("  跳过 xt_mixed_scan.pdf（缺图片样本）", file=sys.stderr)
        return
    path = out("extra/pdf/xt_mixed_scan.pdf")
    doc = pymupdf.open()
    for index in range(2):
        page = doc.new_page()
        put(page, 60, 70, f"文本页 {index + 1}", 16)
        put(page, 60, 100, "这一页有文本层，不需要 OCR。", 11)
    for index in range(2):
        page = doc.new_page(width=595, height=842)
        page.insert_image(page.rect, filename=str(src))
    try:
        doc.subset_fonts()   # 只嵌入用到的字形，否则每个 PDF 背上 10MB 字体
    except Exception:
        pass
    doc.save(str(path))
    doc.close()
    record("extra/pdf/xt_mixed_scan.pdf", "pdf",
           "混合文档：前两页有文本层，后两页是扫描件 → 只有后两页需要 OCR",
           {"sections": 4, "ocr_pages": [3, 4],
            "must_contain": ["文本页 1", "文本页 2"],
            "must_not_contain": []})


def gen_encrypted() -> None:
    import pymupdf

    path = out("extra/pdf/xt_encrypted.pdf")
    doc = pymupdf.open()
    page = doc.new_page()
    put(page, 60, 70, "这是加密文档", 14)
    try:
        doc.subset_fonts()   # 只嵌入用到的字形，否则每个 PDF 背上 10MB 字体
    except Exception:
        pass
    doc.save(str(path), encryption=pymupdf.PDF_ENCRYPT_AES_256,
             owner_pw="owner-secret", user_pw="user-secret")
    doc.close()
    record("extra/pdf/xt_encrypted.pdf", "pdf",
           "加密 PDF：应该给出清晰的报错，而不是崩溃",
           {"expect_error": True, "must_contain": [], "must_not_contain": []})


def gen_rotated() -> None:
    import pymupdf

    path = out("extra/pdf/xt_rotated.pdf")
    doc = pymupdf.open()
    page = doc.new_page()
    put(page, 60, 70, "旋转页测试 Rotation 90", 14)
    page.set_rotation(90)
    try:
        doc.subset_fonts()   # 只嵌入用到的字形，否则每个 PDF 背上 10MB 字体
    except Exception:
        pass
    doc.save(str(path))
    doc.close()
    record("extra/pdf/xt_rotated.pdf", "pdf",
           "旋转 90 度的页：文字仍要读得出来",
           {"sections": 1, "must_contain": ["旋转页测试"], "must_not_contain": []})


def gen_blank() -> None:
    import pymupdf

    path = out("extra/pdf/xt_blank.pdf")
    doc = pymupdf.open()
    doc.new_page()
    try:
        doc.subset_fonts()   # 只嵌入用到的字形，否则每个 PDF 背上 10MB 字体
    except Exception:
        pass
    doc.save(str(path))
    doc.close()
    record("extra/pdf/xt_blank.pdf", "pdf",
           "空白页：没有文本层，会走 OCR 路径但识别不出东西，不该崩",
           {"sections": 1, "must_contain": [], "must_not_contain": []})


def gen_large_pdf(pages: int = 120) -> None:
    import pymupdf

    path = out("extra/pdf/xt_large.pdf")
    doc = pymupdf.open()
    for index in range(pages):
        page = doc.new_page()
        put(page, 60, 70, f"第 {index + 1} 页 Large Page", 18)
        y = 110.0
        for line in range(18):
            text = (f"第 {index + 1} 页第 {line + 1} 段："
                    "文档转换应当忠实保留每一个字，金额与日期尤其不能错。")
            put(page, 60, y, text, 10.5)
            y += 20
    try:
        doc.subset_fonts()   # 只嵌入用到的字形，否则每个 PDF 背上 10MB 字体
    except Exception:
        pass
    doc.save(str(path))
    doc.close()
    record("extra/pdf/xt_large.pdf", "pdf",
           f"{pages} 页大文档：压力测试（解析耗时、缓存体积、目录/分页/续读）",
           {"sections": pages, "must_contain": [f"第 {pages} 页 Large Page"],
            "must_not_contain": []})


def gen_truncated() -> None:
    src = out("extra/pdf/xt_cjk_mixed.pdf")
    path = out("extra/pdf/xt_truncated.pdf")
    raw = src.read_bytes()
    path.write_bytes(raw[: int(len(raw) * 0.3)])
    record("extra/pdf/xt_truncated.pdf", "pdf",
           "被截断的 PDF：MuPDF 会尝试修复；docecho 不该崩（读到多少算多少）",
           {"must_contain": [], "must_not_contain": []})


# ==================================================================== Office
def gen_rich_docx() -> None:
    import docx
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    from docx.shared import Inches

    path = out("extra/docx/xt_rich.docx")
    d = docx.Document()
    d.add_heading("合成文档标题", level=1)
    d.add_paragraph("正文段落，包含金额 1,234.00 与日期 2024-03-15。")
    d.add_heading("二级标题", level=2)
    d.add_paragraph("二级标题下的正文。")
    d.add_heading("三级标题", level=3)
    d.add_paragraph("三级标题下的正文。")

    table = d.add_table(rows=3, cols=3)
    data = [["项目", "金额", "日期"], ["合同", "1,234.00", "2024-01-15"],
            ["设备", "56,780.50", "2024-02-20"]]
    for r, row in enumerate(data):
        for c, value in enumerate(row):
            table.cell(r, c).text = value

    d.add_paragraph("表格之后的一段。")
    d.add_paragraph("列表项一", style="List Bullet")
    d.add_paragraph("列表项二", style="List Bullet")

    # 超链接（python-docx 没有公开 API，手写 XML）
    p = d.add_paragraph("参考链接：")
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), d.part.relate_to(
        "https://example.com/docs", "http://schemas.openxmlformats.org/officeDocument/"
        "2006/relationships/hyperlink", is_external=True))
    run = OxmlElement("w:r")
    text = OxmlElement("w:t")
    text.text = "示例站点"
    run.append(text)
    link.append(run)
    p._p.append(link)

    # 图片：用 PyMuPDF 渲染一张小 PNG 再插进去
    try:
        import pymupdf
        tmp = out("extra/docx/_tmp_logo.png")
        doc2 = pymupdf.open()
        page = doc2.new_page(width=200, height=100)
        put(page, 20, 55, "LOGO 标识", 18)
        page.get_pixmap(dpi=100).save(str(tmp))
        doc2.close()
        d.add_picture(str(tmp), width=Inches(1.2))
        tmp.unlink(missing_ok=True)
    except Exception as exc:  # pragma: no cover
        print(f"  跳过 docx 图片: {exc}", file=sys.stderr)

    d.save(str(path))
    record("extra/docx/xt_rich.docx", "docx",
           "富 Word：多级标题、表格、列表、超链接、图片",
           {"sections": 1, "tables": 1,
            "must_contain": ["合成文档标题", "二级标题", "三级标题", "1,234.00",
                             "56,780.50", "2024-01-15", "列表项一", "列表项二",
                             "示例站点"],
            "must_not_contain": []})


def gen_deck() -> None:
    from pptx import Presentation
    from pptx.util import Inches, Pt

    path = out("extra/pptx/xt_deck.pptx")
    prs = Presentation()
    layout = prs.slide_layouts[0]

    slide = prs.slides.add_slide(layout)
    slide.shapes.title.text = "合成演示文稿"
    slide.placeholders[1].text = "副标题：第 1 张"

    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "要点"
    body = slide.placeholders[1].text_frame
    body.text = "第一点要点"
    body.add_paragraph().text = "第二点要点"

    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "表格页"
    rows, cols = 3, 2
    shape = slide.shapes.add_table(rows, cols, Inches(1), Inches(2),
                                   Inches(4), Inches(1.5))
    values = [["项目", "金额"], ["合同", "1,234.00"], ["设备", "56,780.50"]]
    for r in range(rows):
        for c in range(cols):
            shape.table.cell(r, c).text = values[r][c]

    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "带备注的页"
    slide.placeholders[1].text_frame.text = "正文要点"
    slide.notes_slide.notes_text_frame.text = "这是第 4 张的演讲者备注"

    prs.save(str(path))
    record("extra/pptx/xt_deck.pptx", "pptx",
           "合成 PPT：标题页、要点页、表格页、带备注页",
           {"sections": 4, "tables": 1,
            "must_contain": ["合成演示文稿", "第一点要点", "第二点要点",
                             "1,234.00", "56,780.50", "这是第 4 张的演讲者备注"],
            "must_not_contain": []})


def gen_workbook() -> None:
    import datetime as dt
    import openpyxl
    from openpyxl.styles import Font

    path = out("extra/xlsx/xt_workbook.xlsx")
    wb = openpyxl.Workbook()

    ws = wb.active
    ws.title = "汇总"
    ws.append(["名称", "金额", "日期", "比例", "是否有效"])
    ws.append(["合同", 1234.0, dt.datetime(2024, 1, 15), 0.125, True])
    ws.append(["设备", 56780.5, dt.datetime(2024, 2, 20), 0.5, False])
    ws.append(["服务", 890.0, dt.date(2024, 3, 1), 0.0625, True])
    for cell in ws[1]:
        cell.font = Font(bold=True)

    ws2 = wb.create_sheet("合并")
    ws2["A1"] = "合并单元格标题"
    ws2.merge_cells("A1:C1")
    ws2["A2"] = "左"
    ws2["B2"] = "中"
    ws2["C2"] = "右"
    ws2["A3"] = 1
    ws2["B3"] = 2
    ws2["C3"] = 3

    ws3 = wb.create_sheet("隐藏")
    ws3["A1"] = "隐藏表里的内容"
    ws3["A2"] = "第二行"
    ws3.sheet_state = "hidden"

    wb.save(str(path))
    record("extra/xlsx/xt_workbook.xlsx", "xlsx",
           "多工作表 Excel：日期/数字/布尔/合并单元格/隐藏表",
           {"sections": 3,
            "must_contain": ["汇总", "合并", "隐藏", "合同", "1,234",
                             "2024-01-15T00:00:00", "56,780.5", "TRUE", "FALSE",
                             "合并单元格标题"],
            "must_not_contain": []})


def gen_formula_workbook(recalc: bool) -> None:
    """公式工作簿。recalc=True 时用 LibreOffice 重算一遍，得到带缓存值的版本。"""
    import openpyxl

    name = "xt_formula_cached.xlsx" if recalc else "xt_formula_raw.xlsx"
    path = out(f"extra/xlsx/{name}")
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "公式"
    ws["A1"] = "项目"
    ws["B1"] = "数量"
    ws["C1"] = "单价"
    ws["D1"] = "金额"
    ws.append(["甲", 3, 10.5, "=B2*C2"])
    ws.append(["乙", 4, 2.25, "=B3*C3"])
    ws.append(["合计", "=SUM(B2:B3)", "=SUM(C2:C3)", "=SUM(D2:D3)"])
    wb.save(str(path))

    if recalc:
        soffice = shutil.which("soffice") or r"C:\Program Files\LibreOffice\program\soffice.exe"
        soffice_path = Path(soffice)
        if soffice_path.exists():
            tmpdir = path.parent / "_recalc"
            tmpdir.mkdir(exist_ok=True)
            proc = subprocess.run(
                [str(soffice_path), "--headless", "--calc", "--convert-to", "xlsx",
                 "--outdir", str(tmpdir), str(path)],
                capture_output=True, timeout=300)
            produced = tmpdir / path.name
            if proc.returncode == 0 and produced.exists():
                produced.replace(path)
            else:
                print(f"  重算失败: {proc.stderr.decode('utf-8', 'replace')[-200:]}",
                      file=sys.stderr)
            shutil.rmtree(tmpdir, ignore_errors=True)
        else:
            print("  跳过重算（找不到 soffice）", file=sys.stderr)

    if recalc:
        record("extra/xlsx/xt_formula_cached.xlsx", "xlsx",
               "公式 Excel（经 LibreOffice 重算，公式带缓存值）：应该输出计算结果",
               {"sections": 1,
                "must_contain": ["甲", "乙", "合计", "31.5", "9", "12.75"],
                "must_not_contain": ["=SUM("]})
    else:
        record("extra/xlsx/xt_formula_raw.xlsx", "xlsx",
               "公式 Excel（无缓存值）：应该保留公式原文",
               {"sections": 1,
                "must_contain": ["甲", "乙", "合计", "=SUM(B2:B3)"],
                "must_not_contain": []})


def gen_large_xlsx(rows: int = 1000, cols: int = 100) -> None:
    import openpyxl

    path = out("extra/xlsx/xt_large.xlsx")
    wb = openpyxl.Workbook(write_only=True)
    ws = wb.create_sheet("大数据")
    for r in range(rows):
        ws.append([f"r{r}c{c}" for c in range(cols)])
    wb.save(str(path))
    record("extra/xlsx/xt_large.xlsx", "xlsx",
           f"{rows}×{cols} = {rows * cols:,} 个单元格的大表：压力测试（解析/渲染/续读）",
           {"sections": 1, "cells_min": rows * cols,
            "must_contain": ["r0c0", f"r{rows - 1}c{cols - 1}"],
            "must_not_contain": []})


# ================================================================ 文本类
def gen_csvs() -> None:
    rows = [
        ["订单号", "客户", "金额", "日期"],
        ["A-2024-0018", "甲公司", "1,234.00", "2024-01-15"],
        ["A-2024-0019", "乙公司", "56,780.50", "2024-02-20"],
    ]
    body = "\n".join(",".join(r) for r in rows) + "\n"

    path = out("extra/csv/xt_comma.csv")
    path.write_text(body, encoding="utf-8")
    record("extra/csv/xt_comma.csv", "csv", "逗号分隔 CSV",
           {"sections": 1, "must_contain": ["订单号", "A-2024-0018", "1,234.00"],
            "must_not_contain": []})

    path = out("extra/csv/xt_semicolon.csv")
    path.write_text("\n".join(";".join(r) for r in rows) + "\n", encoding="utf-8")
    record("extra/csv/xt_semicolon.csv", "csv", "分号分隔 CSV（分隔符要能自动猜对）",
           {"sections": 1, "must_contain": ["订单号", "A-2024-0018", "1,234.00"],
            "must_not_contain": []})

    path = out("extra/csv/xt_tab.tsv")
    path.write_text("\n".join("\t".join(r) for r in rows) + "\n", encoding="utf-8")
    record("extra/csv/xt_tab.tsv", "csv", "制表符分隔 TSV",
           {"sections": 1, "must_contain": ["订单号", "A-2024-0018", "1,234.00"],
            "must_not_contain": []})

    path = out("extra/csv/xt_bom.csv")
    path.write_bytes(b"\xef\xbb\xbf" + body.encode("utf-8"))
    record("extra/csv/xt_bom.csv", "csv",
           "带 UTF-8 BOM 的 CSV：BOM 不该污染第一列",
           {"sections": 1, "must_contain": ["订单号", "A-2024-0018"],
            "must_not_contain": ["﻿"]})

    path = out("extra/csv/xt_gbk.csv")
    path.write_bytes(body.replace("客户", "客戶").encode("gb18030"))
    record("extra/csv/xt_gbk.csv", "csv", "GBK 编码的 CSV（编码要能自动识别）",
           {"sections": 1, "must_contain": ["订单号", "客戶", "A-2024-0018"],
            "must_not_contain": []})


def gen_noisy_html() -> None:
    path = out("extra/html/xt_noisy.html")
    path.write_text("""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>噪声网页测试</title>
<style>body { color: red; } .hidden { display: none; }</style>
<script>var tracking = "SHOULD_NOT_APPEAR"; console.log(tracking);</script>
</head>
<body>
<nav><a href="/">首页</a><a href="/about">关于</a></nav>
<h1>噪声网页测试</h1>
<p>这是第一段正文，包含金额 1,234.00。</p>
<h2>第二节</h2>
<p>这是第二段正文，提到编号 A-2024-0018。</p>
<ul><li>列表项一</li><li>列表项二</li></ul>
<pre><code>def hello():
    return "world"</code></pre>
<table><tr><th>项目</th><th>金额</th></tr>
<tr><td>合同</td><td>1,234.00</td></tr></table>
<blockquote>这是一段引用。</blockquote>
<form><input name="q"><button>搜索</button></form>
</body></html>
""", encoding="utf-8")
    record("extra/html/xt_noisy.html", "html",
           "带噪声的网页：script/style/nav/form 要被去掉，正文要留",
           {"sections": 2,
            "must_contain": ["噪声网页测试", "这是第一段正文", "第二节", "1,234.00",
                             "A-2024-0018", "列表项一", "合同", "这是一段引用"],
            "must_not_contain": ["SHOULD_NOT_APPEAR", "display: none"]})


def gen_markdown() -> None:
    path = out("extra/md/xt_doc.md")
    path.write_text("""# 一级标题

第一段正文，包含 **加粗** 与 `行内代码`。

## 二级标题

- 列表项一
- 列表项二
  - 嵌套列表项

### 三级标题

```python
def hello():
    return "world"
```

| 项目 | 金额 |
| --- | --- |
| 合同 | 1,234.00 |

结尾一段，日期 2024-03-15。
""", encoding="utf-8")
    record("extra/md/xt_doc.md", "markdown",
           "Markdown：标题/列表/代码块/表格",
           {"sections": 1, "headings": 3,
            "must_contain": ["一级标题", "二级标题", "三级标题", "列表项一",
                             "嵌套列表项", "def hello", "合同", "1,234.00",
                             "2024-03-15"],
            "must_not_contain": []})


def gen_plain_texts() -> None:
    path = out("extra/text/xt_code.py")
    path.write_text('''"""模块说明。"""

import json


def load(path: str) -> dict:
    """读一个 JSON 文件。"""
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)
''', encoding="utf-8")
    record("extra/text/xt_code.py", "text", "Python 源码文件（当纯文本读）",
           {"sections": 1,
            "must_contain": ["def load", "import json", "读一个 JSON 文件"],
            "must_not_contain": []})

    path = out("extra/text/xt_data.json")
    path.write_text('{"名称": "合同", "金额": 1234.0, "日期": "2024-01-15"}',
                    encoding="utf-8")
    record("extra/text/xt_data.json", "text", "JSON 文件（当纯文本读）",
           {"sections": 1, "must_contain": ["合同", "1234.0", "2024-01-15"],
            "must_not_contain": []})

    path = out("extra/text/xt_log.txt")
    path.write_text("2024-03-15 10:00:01 INFO 启动完成\n"
                    "2024-03-15 10:00:02 WARN 磁盘使用率 87%\n"
                    "2024-03-15 10:00:03 ERROR 连接超时\n", encoding="utf-8")
    record("extra/text/xt_log.txt", "text", "日志文件",
           {"sections": 1, "must_contain": ["启动完成", "磁盘使用率 87%", "连接超时"],
            "must_not_contain": []})


def gen_epub() -> None:
    path = out("extra/epub/xt_book.epub")
    chapters = [
        ("第一章 开始", ["序章第一段，讲的是从前有个故事。", "序章第二段。"]),
        ("第二章 展开", ["正文章节第一段，提到 1,234.00 这个数字。", "正文章节第二段。"]),
        ("第三章 收束", ["尾声第一段。", "尾声第二段，全书完。"]),
    ]
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip",
                    compress_type=zipfile.ZIP_STORED)
        zf.writestr("META-INF/container.xml",
                    '<?xml version="1.0"?>\n<container version="1.0" '
                    'xmlns="urn:oasis:names:tc:opendocument:xmlns:container">\n'
                    '  <rootfiles><rootfile full-path="OEBPS/content.opf" '
                    'media-type="application/oebps-package+xml"/></rootfiles>\n'
                    '</container>\n')
        items = "\n".join(
            f'    <item id="c{i}" href="ch{i}.xhtml" media-type="application/xhtml+xml"/>'
            for i in range(len(chapters)))
        refs = "\n".join(f'    <itemref idref="c{i}"/>' for i in range(len(chapters)))
        zf.writestr("OEBPS/content.opf",
                    '<?xml version="1.0"?>\n<package xmlns="http://www.idpf.org/2007/opf" '
                    'version="3.0" unique-identifier="bookid">\n'
                    '  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
                    '<dc:title>合成电子书</dc:title><dc:identifier id="bookid">xt-book'
                    '</dc:identifier></metadata>\n'
                    '  <manifest>\n' + items + '\n  </manifest>\n'
                    '  <spine>\n' + refs + '\n  </spine>\n</package>\n')
        for index, (title, lines) in enumerate(chapters, start=1):
            body = "\n".join(f"<p>{line}</p>" for line in lines)
            zf.writestr(f"OEBPS/ch{index}.xhtml",
                        f'<?xml version="1.0" encoding="utf-8"?>\n'
                        f'<html xmlns="http://www.w3.org/1999/xhtml"><head>'
                        f'<title>{title}</title></head><body>'
                        f'<h1>{title}</h1>{body}</body></html>\n')
    record("extra/epub/xt_book.epub", "epub", "合成 EPUB：三章",
           {"sections": 3,
            "must_contain": ["第一章 开始", "第二章 展开", "第三章 收束",
                             "1,234.00", "全书完"],
            "must_not_contain": []})


# ================================================================ 图片 OCR
OCR_IMAGE_SPECS = [
    ("extra/images/xt_ocr_simple.png", ["订单编号 A-2024-0018", "金额 1,234.00"],
     "简单两行文字"),
    ("extra/images/xt_ocr_dense_zh.png",
     ["这是一段用于测试中文光学字符识别的密集文字，"
      "包含数字 2024 与标点符号，用来检验识别准确率。",
      "第二行同样包含一些关键数字 56,780.50 和日期 2024-01-15。"],
     "密集中文两行"),
]


def gen_ocr_images() -> None:
    import pymupdf

    for rel, lines, note in OCR_IMAGE_SPECS:
        path = out(rel)
        doc = pymupdf.open()
        # 页面要够宽：文字超出页面就会被裁掉（渲染成图时超出部分不在画面里，
        # OCR 自然认不到——那是素材的锅，不是工具的锅）。
        width = max(620, int(max(len(line) for line in lines) * 18 + 120))
        page = doc.new_page(width=width, height=40 + 44 * len(lines))
        y = 50.0
        for line in lines:
            put(page, 30, y, line, 18)
            y += 44
        page.get_pixmap(dpi=150).save(str(path))
        doc.close()
        record(rel, "image", f"OCR 样图：{note}",
               {"ocr_text": " ".join(lines), "must_contain": [], "must_not_contain": []})


def gen_ocr_rotated() -> None:
    import pymupdf

    rel = "extra/images/xt_ocr_rotated.png"
    path = out(rel)
    text = "旋转的 OCR 样图 ROTATED"
    doc = pymupdf.open()
    page = doc.new_page(width=520, height=120)
    put(page, 30, 70, text, 22)
    page.set_rotation(90)
    page.get_pixmap(dpi=150).save(str(path))
    doc.close()
    record(rel, "image", "OCR 样图：页面旋转 90 度",
           {"ocr_text": text, "must_contain": [], "must_not_contain": []})


# ================================================================ 音视频
def gen_audio_derivatives() -> None:
    zh = SAMPLES / "audio" / "zh_funasr_example.wav"
    en = SAMPLES / "audio" / "en_jfk.flac"
    if not zh.exists() or not en.exists():
        print("  跳过音频派生样本（缺公开音频样本）", file=sys.stderr)
        return

    path = out("extra/audio/xt_zh_mp3.mp3")
    if run_ffmpeg(["-i", str(zh), "-codec:a", "libmp3lame", "-b:a", "64k", str(path)]):
        record("extra/audio/xt_zh_mp3.mp3", "audio",
               "中文音频的 mp3 版本（压缩编码也要能转写）",
               {"asr_text": "欢迎大家来体验达摩院推出的语音识别模型。",
                "must_contain": [], "must_not_contain": []})

    path = out("extra/audio/xt_en_noisy.wav")
    # 加噪用 anoisesrc（音源）+ amix（混音）：`noise` 是视频滤镜，用在音频上会报错
    if run_ffmpeg(["-i", str(en), "-f", "lavfi", "-i",
                   "anoisesrc=color=white:duration=11:amplitude=0.12:sample_rate=44100",
                   "-filter_complex",
                   "[0:a][1:a]amix=inputs=2:duration=first:weights='1 0.3'[out]",
                   "-map", "[out]", "-vn", str(path)]):
        record("extra/audio/xt_en_noisy.wav", "audio",
               "英文音频加噪声：噪声下的识别率",
               {"asr_text": "And so, my fellow Americans, ask not what your country "
                            "can do for you. Ask not what you can do for your country.",
                "must_contain": [], "must_not_contain": []})

    path = out("extra/audio/xt_silence.wav")
    if run_ffmpeg(["-f", "lavfi", "-i", "anullsrc=r=16000:cl=mono", "-t", "2", str(path)]):
        record("extra/audio/xt_silence.wav", "audio",
               "纯静音：不该崩，也不该编出内容",
               {"asr_text": "", "must_contain": [], "must_not_contain": []})

    path = out("extra/audio/xt_long_zh.wav")
    if run_ffmpeg(["-i", str(zh), "-i", str(zh), "-i", str(zh), "-i", str(zh),
                   "-i", str(zh), "-filter_complex",
                   "[0:a][1:a][2:a][3:a][4:a]concat=n=5:v=0:a=1[out]",
                   "-map", "[out]", str(path)]):
        # 5 段拼接 → 真值也是 5 遍
        sentence = "欢迎大家来体验达摩院推出的语音识别模型。"
        record("extra/audio/xt_long_zh.wav", "audio",
               "5 段拼接的中文长音频（约 65 秒）：转写耗时与稳定性",
               {"asr_text": sentence * 5,
                "must_contain": [], "must_not_contain": []})


def gen_video_derivatives() -> None:
    zh = SAMPLES / "audio" / "zh_funasr_example.wav"
    if not zh.exists():
        print("  跳过视频派生样本（缺中文音频）", file=sys.stderr)
        return

    path = out("extra/video/xt_speech.mp4")
    if run_ffmpeg(["-f", "lavfi", "-i", "color=c=navy:s=640x360:r=5",
                   "-i", str(zh), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                   "-c:a", "aac", "-shortest", str(path)]):
        record("extra/video/xt_speech.mp4", "video",
               "带中文语音的视频：转写 + 关键帧抽取",
               {"asr_text": "欢迎大家来体验达摩院推出的语音识别模型。",
                "must_contain": [], "must_not_contain": []})

    path = out("extra/video/xt_short.mp4")
    if run_ffmpeg(["-f", "lavfi", "-i", "color=c=darkgreen:s=320x240:r=5",
                   "-t", "3", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(path)]):
        record("extra/video/xt_short.mp4", "video",
               "3 秒短视频（无音轨）：关键帧抽取与元信息",
               {"must_contain": [], "must_not_contain": []})


# ================================================================ 边界
def gen_edge_cases() -> None:
    import shutil as _shutil

    docx_src = out("extra/docx/xt_rich.docx")
    pdf_src = out("extra/pdf/xt_cjk_mixed.pdf")

    path = out("extra/edge/docx_named_pdf.pdf")
    _shutil.copyfile(docx_src, path)
    record("extra/edge/docx_named_pdf.pdf", "docx",
           "扩展名撒谎：其实是 docx → 应当按内容认出是 docx",
           {"sections": 1, "must_contain": ["合成文档标题"], "must_not_contain": []})

    path = out("extra/edge/pdf_named_docx.docx")
    _shutil.copyfile(pdf_src, path)
    record("extra/edge/pdf_named_docx.docx", "pdf",
           "扩展名撒谎：其实是 pdf → 应当按内容认出是 pdf",
           {"sections": 3, "must_contain": ["第一章 引言"], "must_not_contain": []})

    path = out("extra/edge/no_extension")
    path.write_text("没有扩展名的纯文本文件，内容是：Hello 无扩展名。\n", encoding="utf-8")
    record("extra/edge/no_extension", "text",
           "没有扩展名的 UTF-8 文本 → 当纯文本读",
           {"sections": 1, "must_contain": ["Hello 无扩展名"], "must_not_contain": []})

    path = out("extra/edge/corrupt.bin")
    path.write_bytes(bytes(range(256)) * 40)
    record("extra/edge/corrupt.bin", "unknown",
           "认不出的二进制：应该被跳过或明确报错，不该崩",
           {"expect_error": True, "must_contain": [], "must_not_contain": []})

    path = out("extra/edge/empty.txt")
    path.write_text("", encoding="utf-8")
    record("extra/edge/empty.txt", "text", "空文件：不该崩",
           {"sections": 1, "must_contain": [], "must_not_contain": []})

    path = out("extra/edge/unsupported.xyz")
    path.write_text("这是一个未知扩展名的纯文本文件。\n", encoding="utf-8")
    record("extra/edge/unsupported.xyz", "text",
           "未知扩展名但内容是文本 → 当纯文本读",
           {"sections": 1, "must_contain": ["未知扩展名"], "must_not_contain": []})


def gen_mixed_dir() -> None:
    """混合目录：多类型文件 + 不支持的文件 + 隐藏文件 + 临时文件。

    用来测目录模式：合并、并行、锚点带文件名、skipped 字段。
    """
    import shutil as _shutil

    root = out("extra/dirs/mixed")
    if root.exists():
        _shutil.rmtree(root)
    root.mkdir(parents=True)

    picks = [
        "extra/pdf/xt_cjk_mixed.pdf",
        "extra/pdf/xt_ruled_table.pdf",
        "extra/docx/xt_rich.docx",
        "extra/pptx/xt_deck.pptx",
        "extra/xlsx/xt_workbook.xlsx",
        "extra/csv/xt_comma.csv",
        "extra/md/xt_doc.md",
        "extra/html/xt_noisy.html",
    ]
    for rel in picks:
        src = SAMPLES / rel
        if src.exists():
            _shutil.copyfile(src, root / Path(rel).name)

    (root / "unsupported.xyz").write_text("不认识的扩展名\n", encoding="utf-8")
    (root / ".hidden.txt").write_text("隐藏文件\n", encoding="utf-8")
    (root / "~$temp.docx").write_bytes(b"\x00\x01\x02")
    (root / "corrupt.bin").write_bytes(bytes(range(256)))

    record("extra/dirs/mixed", "collection",
           "混合目录：8 个可读文件 + 4 个应被跳过的文件",
           {"sections": None, "file_count": 8,
            "skipped_min": 3,
            "must_contain": ["第一章 引言", "合同清单", "合成文档标题",
                             "合成演示文稿", "汇总", "订单号", "一级标题",
                             "噪声网页测试"],
            "must_not_contain": []})


# ==================================================================== 主流程
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    EXTRA.mkdir(parents=True, exist_ok=True)
    records.clear()

    steps = [
        ("PDF", gen_ruled_table), ("PDF", gen_borderless_table),
        ("PDF", gen_cjk_mixed), ("PDF", gen_bookmarked),
        ("PDF", gen_scanned_pdfs), ("PDF", gen_mixed_scan),
        ("PDF", gen_encrypted), ("PDF", gen_rotated), ("PDF", gen_blank),
        ("PDF", gen_large_pdf), ("PDF", gen_truncated),
        ("DOCX", gen_rich_docx), ("PPTX", gen_deck),
        ("XLSX", gen_workbook), ("XLSX", lambda: gen_formula_workbook(recalc=False)),
        ("XLSX", gen_large_xlsx),
        ("CSV", gen_csvs), ("HTML", gen_noisy_html), ("MD", gen_markdown),
        ("TXT", gen_plain_texts), ("EPUB", gen_epub),
        ("IMG", gen_ocr_images), ("IMG", gen_ocr_rotated),
        ("AV", gen_audio_derivatives), ("AV", gen_video_derivatives),
        ("EDGE", gen_edge_cases), ("DIR", gen_mixed_dir),
    ]
    for label, fn in steps:
        try:
            fn()
        except Exception as exc:  # pragma: no cover
            print(f"  [失败] {label} {fn.__name__}: {type(exc).__name__}: {exc}",
                  file=sys.stderr)

    # 公式工作簿要重算一次（依赖前面生成的 raw 版本）
    try:
        gen_formula_workbook(recalc=True)
    except Exception as exc:  # pragma: no cover
        print(f"  [失败] XLSX 重算: {exc}", file=sys.stderr)

    manifest = EXTRA / "manifest.json"
    manifest.write_text(json.dumps(records, ensure_ascii=False, indent=2),
                        encoding="utf-8")
    print(f"\nmanifest -> {manifest}（{len(records)} 份素材）")
    for item in records:
        print(f"  {item['path']:44s} {item['bytes']:>10,} B  {item['kind']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
