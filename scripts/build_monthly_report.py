#!/usr/bin/env python3
"""Build the monthly healthcare world-model report as a paginated A4 PDF."""

from __future__ import annotations

import html
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    LongTable,
    PageTemplate,
    Paragraph,
    Spacer,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "reports" / "2026-12-monthly.md"
OUTPUT = ROOT / "reports" / "2026-12-monthly.pdf"

FONT_DIR = Path(r"C:\Windows\Fonts")
REGULAR_FONT = FONT_DIR / "Deng.ttf"
BOLD_FONT = FONT_DIR / "Dengb.ttf"

INK = colors.HexColor("#1D252C")
MUTED = colors.HexColor("#4E5D68")
ACCENT = colors.HexColor("#245F84")
RULE = colors.HexColor("#C9D0D6")
SOFT = colors.HexColor("#EEF4F7")
HEADER = colors.HexColor("#DFE8EE")

CONTENT_WIDTH = A4[0] - 30 * mm


def register_fonts() -> None:
    pdfmetrics.registerFont(TTFont("ReportDeng", str(REGULAR_FONT)))
    pdfmetrics.registerFont(TTFont("ReportDengBold", str(BOLD_FONT)))
    pdfmetrics.registerFontFamily(
        "ReportDeng", normal="ReportDeng", bold="ReportDengBold"
    )


def inline_markup(text: str) -> str:
    text = html.escape(text.strip(), quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return text


def paragraph_style(name: str, size: float, leading: float, **kwargs) -> ParagraphStyle:
    defaults = {
        "fontName": "ReportDeng",
        "fontSize": size,
        "leading": leading,
        "textColor": INK,
        "wordWrap": "CJK",
        "alignment": TA_LEFT,
        "spaceBefore": 0,
        "spaceAfter": 0,
    }
    defaults.update(kwargs)
    return ParagraphStyle(name, **defaults)


def is_separator(row: str) -> bool:
    return bool(re.fullmatch(r"\|[\s:\-|]+\|", row.strip()))


def split_row(row: str) -> list[str]:
    return [cell.strip() for cell in row.strip().strip("|").split("|")]


def column_widths(header: list[str], count: int) -> list[float]:
    if count == 2:
        ratios = [0.40, 0.60]
    elif count == 3:
        ratios = [0.20, 0.38, 0.42]
    elif count == 4:
        ratios = [0.22, 0.26, 0.26, 0.26]
    elif count == 5:
        if header and header[0] == "数据集":
            ratios = [0.16, 0.27, 0.22, 0.17, 0.18]
        else:
            ratios = [0.20, 0.20, 0.20, 0.20, 0.20]
    else:
        ratios = [1 / count] * count
    total = sum(ratios)
    return [CONTENT_WIDTH * ratio / total for ratio in ratios]


def build_story(markdown: str) -> list:
    h1 = paragraph_style(
        "H1", 22, 28, fontName="ReportDengBold", spaceAfter=12, textColor=INK
    )
    h2 = paragraph_style(
        "H2",
        14.5,
        20,
        fontName="ReportDengBold",
        spaceBefore=16,
        spaceAfter=6,
        keepWithNext=True,
    )
    body = paragraph_style("Body", 9.6, 15, spaceAfter=5)
    quote_style = paragraph_style(
        "Quote", 9.0, 14, textColor=MUTED, leftIndent=7, rightIndent=5,
        borderColor=ACCENT, borderWidth=0, borderPadding=2,
    )
    table_body = paragraph_style("TableBody", 7.6, 10.5)
    table_header = paragraph_style(
        "TableHeader", 7.8, 10.5, fontName="ReportDengBold"
    )

    story: list = []
    lines = markdown.splitlines()
    index = 0
    pending_paragraph: list[str] = []

    def flush_paragraph() -> None:
        nonlocal pending_paragraph
        if pending_paragraph:
            text = " ".join(part.strip() for part in pending_paragraph)
            story.append(Paragraph(inline_markup(text), body))
            pending_paragraph = []

    while index < len(lines):
        line = lines[index].rstrip()

        if not line.strip():
            flush_paragraph()
            index += 1
            continue

        if line.startswith("# "):
            flush_paragraph()
            title = line[2:].strip()
            story.append(Paragraph(inline_markup(title), h1))
            story.append(
                Spacer(1, 2 * mm)
            )
            index += 1
            continue

        if line.startswith("## "):
            flush_paragraph()
            title = line[3:].strip()
            story.append(Paragraph(inline_markup(title), h2))
            index += 1
            continue

        if line.startswith("> "):
            flush_paragraph()
            quote_lines = []
            while index < len(lines) and lines[index].startswith("> "):
                quote_lines.append(lines[index][2:].strip())
                index += 1
            quote_text = " ".join(quote_lines)
            quote = Paragraph(inline_markup(quote_text), quote_style)
            quote_table = LongTable([[quote]], colWidths=[CONTENT_WIDTH])
            quote_table.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, -1), SOFT),
                        ("LINEBEFORE", (0, 0), (0, -1), 2.4, ACCENT),
                        ("LEFTPADDING", (0, 0), (-1, -1), 7),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                        ("TOPPADDING", (0, 0), (-1, -1), 5),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                    ]
                )
            )
            story.append(quote_table)
            story.append(Spacer(1, 3 * mm))
            continue

        if line.strip().startswith("|"):
            flush_paragraph()
            table_lines = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                table_lines.append(lines[index].strip())
                index += 1
            rows = [
                split_row(row)
                for row in table_lines
                if not is_separator(row)
            ]
            if rows:
                rows = [[cell for cell in row] for row in rows]
                data = [[Paragraph(inline_markup(cell), table_header) for cell in rows[0]]]
                data.extend(
                    [Paragraph(inline_markup(cell), table_body) for cell in row]
                    for row in rows[1:]
                )
                count = len(rows[0])
                table = LongTable(
                    data,
                    colWidths=column_widths(rows[0], count),
                    repeatRows=1,
                    hAlign="LEFT",
                )
                table.setStyle(
                    TableStyle(
                        [
                            ("BACKGROUND", (0, 0), (-1, 0), HEADER),
                            ("FONTNAME", (0, 0), (-1, 0), "ReportDengBold"),
                            ("FONTNAME", (0, 1), (-1, -1), "ReportDeng"),
                            ("GRID", (0, 0), (-1, -1), 0.4, RULE),
                            ("VALIGN", (0, 0), (-1, -1), "TOP"),
                            ("LEFTPADDING", (0, 0), (-1, -1), 3.2),
                            ("RIGHTPADDING", (0, 0), (-1, -1), 3.2),
                            ("TOPPADDING", (0, 0), (-1, -1), 3.0),
                            ("BOTTOMPADDING", (0, 0), (-1, -1), 3.0),
                            ("NOSPLIT", (0, 0), (-1, -1)),
                            (
                                "ROWBACKGROUNDS",
                                (0, 1),
                                (-1, -1),
                                [colors.white, colors.HexColor("#F6F8FA")],
                            ),
                        ]
                    )
                )
                story.append(table)
                story.append(Spacer(1, 4 * mm))
            continue

        if re.match(r"^(?:\d+\.|-)\s+", line):
            flush_paragraph()
            bullet = re.match(r"^(?:(\d+)\.|-)\s+(.*)$", line)
            assert bullet is not None
            number, text = bullet.groups()
            bullet_text = f"{number}. {text}" if number else f"• {text}"
            bullet_style = paragraph_style(
                "Bullet", 9.6, 15, leftIndent=14, firstLineIndent=-9, spaceAfter=3
            )
            story.append(Paragraph(inline_markup(bullet_text), bullet_style))
            index += 1
            continue

        pending_paragraph.append(line)
        index += 1

    flush_paragraph()
    return story


def footer(canvas, doc) -> None:
    canvas.saveState()
    canvas.setFont("ReportDeng", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawCentredString(
        A4[0] / 2,
        9 * mm,
        f"医疗世界模型月报 · 2026-12 · {doc.page}",
    )
    canvas.restoreState()


def main() -> None:
    register_fonts()
    markdown = SOURCE.read_text(encoding="utf-8")
    story = build_story(markdown)

    doc = BaseDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        leftMargin=15 * mm,
        rightMargin=15 * mm,
        topMargin=16 * mm,
        bottomMargin=18 * mm,
        title="Medical World Model Monthly Report - December 2026",
        author="Awesome World Models for Healthcare",
        subject="Medical world model monthly report",
        creator="ReportLab",
    )
    frame = Frame(
        doc.leftMargin,
        doc.bottomMargin,
        doc.width,
        doc.height,
        id="report",
    )
    doc.addPageTemplates([PageTemplate(id="report", frames=[frame], onPage=footer)])
    doc.build(story)
    print(OUTPUT)


if __name__ == "__main__":
    main()
