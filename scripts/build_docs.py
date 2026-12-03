from __future__ import annotations

import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
from matplotlib import font_manager

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "whitepaper.md"
PNG = ROOT / "media" / "graph-syndrome-banner.png"
SVG = ROOT / "media" / "graph-syndrome-banner.svg"


def make_banner() -> None:
    fig = plt.figure(figsize=(14, 3.25), dpi=180, facecolor="#0b1426")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 3.25)
    ax.axis("off")
    ax.set_facecolor("#0b1426")
    ax.text(0.55, 2.72, "GRAPH-STATE NOISE AS A SYNDROME MAP", color="#eaf3ff", fontsize=17, weight="bold", family="DejaVu Sans")
    ax.text(0.55, 2.27, "Independent Weyl errors are relabeled in the graph basis", color="#9fb3ce", fontsize=10.2, family="DejaVu Sans")

    # A four-vertex weighted graph. Edge labels are schematic Z_d weights.
    pts = {0: (1.15, 1.05), 1: (2.2, 1.62), 2: (3.25, 1.05), 3: (2.2, 0.48)}
    edges = [(0, 1, "1"), (1, 2, "1"), (2, 3, "1"), (3, 0, "1"), (0, 2, "2")]
    for i, j, label in edges:
        x1, y1 = pts[i]
        x2, y2 = pts[j]
        ax.plot([x1, x2], [y1, y2], color="#557392", linewidth=1.6, zorder=1)
        mx, my = (x1+x2)/2, (y1+y2)/2
        if (i, j) == (0, 2):
            my += 0.12
        ax.text(mx, my, label, color="#f2c879", fontsize=8, ha="center", va="center", bbox={"boxstyle": "circle,pad=0.15", "fc": "#18283f", "ec": "none"}, zorder=3)
    for i, (x, y) in pts.items():
        ax.add_patch(Circle((x, y), 0.16, color="#62d4c2", zorder=4))
        ax.text(x, y, str(i+1), color="#0b1426", fontsize=8, weight="bold", ha="center", va="center", zorder=5)

    ax.add_patch(FancyArrowPatch((3.8, 1.05), (5.05, 1.05), arrowstyle="-|>", mutation_scale=18, color="#f2c879", linewidth=1.8))
    ax.text(4.38, 1.63, "local Weyl errors", color="#9fb3ce", fontsize=9, ha="center")
    ax.text(4.38, 0.64, "(X, Z)", color="#eaf3ff", fontsize=14, ha="center", family="DejaVu Sans")

    ax.text(7.05, 1.14, "Y = Z − ΓX  (mod d)", color="#eaf3ff", fontsize=20, ha="center", va="center", family="DejaVu Sans")
    ax.text(7.05, 0.65, "linear syndrome relabeling", color="#9fb3ce", fontsize=9.5, ha="center")
    ax.add_patch(FancyArrowPatch((8.95, 1.05), (10.15, 1.05), arrowstyle="-|>", mutation_scale=18, color="#f2c879", linewidth=1.8))

    # Schematic graph-basis probability bars; deliberately unlabeled as data.
    bx, by = 10.55, 0.48
    heights = [0.46, 0.68, 0.86, 0.58, 0.34, 0.51, 0.73, 0.4]
    for i, height in enumerate(heights):
        ax.add_patch(plt.Rectangle((bx + i*0.28, by), 0.17, height, color="#62d4c2" if i < 4 else "#557392", ec="none"))
    ax.text(11.55, 1.63, "graph-basis spectrum", color="#9fb3ce", fontsize=9, ha="center")
    ax.text(12.08, 0.34, "schematic", color="#f2c879", fontsize=8, ha="center")
    ax.text(13.1, 1.05, "majorized by", color="#f2c879", fontsize=7.4, ha="center", va="center")
    ax.text(13.55, 1.6, "reference", color="#9fb3ce", fontsize=8.5, ha="center")
    ax.text(13.55, 0.57, "product spectrum", color="#eaf3ff", fontsize=7.7, ha="center")
    fig.savefig(PNG, facecolor=fig.get_facecolor(), bbox_inches="tight", pad_inches=0.02)
    fig.savefig(SVG, facecolor=fig.get_facecolor(), bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


def body_lines() -> list[str]:
    lines = PAPER.read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.strip() == "### Abstract")
    return lines[start:]


def parse_table(lines: list[str], start: int) -> tuple[list[list[str]], int]:
    table_lines = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|"):
        line = lines[i].strip()
        if not re.fullmatch(r"\|[\s:|\-]+\|", line):
            table_lines.append([cell.strip() for cell in line.strip("|").split("|")])
        i += 1
    return table_lines, i


def add_markdown_runs(paragraph, text: str) -> None:
    # Small Markdown subset, sufficient for the paper source.
    tokens = re.split(r"(\*\*.*?\*\*|`[^`]+`)", text)
    for token in tokens:
        if not token:
            continue
        if token.startswith("**") and token.endswith("**"):
            paragraph.add_run(token[2:-2]).bold = True
        elif token.startswith("`") and token.endswith("`"):
            run = paragraph.add_run(token[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt(9)
        else:
            paragraph.add_run(token)


def build_docx() -> None:
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.7)
    section.bottom_margin = Inches(0.65)
    section.left_margin = Inches(0.82)
    section.right_margin = Inches(0.82)
    normal = doc.styles["Normal"]
    normal.font.name = "Aptos"
    normal.font.size = Pt(10.2)
    normal.paragraph_format.space_after = Pt(6)
    for style_name, size, color in (("Heading 1", 19, "123456"), ("Heading 2", 14, "1B5670"), ("Heading 3", 11.5, "1B5670")):
        style = doc.styles[style_name]
        style.font.name = "Aptos Display"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)

    cover = doc.add_paragraph()
    cover.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cover.add_run().add_picture(str(PNG), width=Inches(6.75))
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("EXACT SPECTRAL MAJORIZATION\nOF DEPOLARIZING CHANNELS")
    run.bold = True
    run.font.name = "Aptos Display"
    run.font.size = Pt(25)
    run.font.color.rgb = RGBColor(18, 52, 86)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p2.add_run("Two-Site and Graph-State Input Classes")
    r.italic = True
    r.font.size = Pt(16)
    p3 = doc.add_paragraph("James Paul Jackson  |  Version 1.0.0  |  3 December 2026")
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.runs[0].font.color.rgb = RGBColor(83, 104, 125)
    doc.add_page_break()

    lines = body_lines()
    i = 0
    in_code = False
    in_references = False
    code_lines: list[str] = []
    while i < len(lines):
        raw = lines[i]
        text = raw.strip()
        if text.startswith("```"):
            if not in_code:
                in_code = True
                code_lines = []
            else:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Inches(0.25)
                r = p.add_run("\n".join(code_lines))
                r.font.name = "Consolas"
                r.font.size = Pt(8.5)
                r.font.color.rgb = RGBColor(40, 55, 72)
                in_code = False
            i += 1
            continue
        if in_code:
            code_lines.append(raw)
            i += 1
            continue
        if not text or text == "---":
            i += 1
            continue
        if text.startswith("|"):
            rows, i = parse_table(lines, i)
            if rows:
                table = doc.add_table(rows=0, cols=len(rows[0]))
                table.style = "Light Shading Accent 1"
                for ri, row in enumerate(rows):
                    cells = table.add_row().cells
                    for ci, cell_text in enumerate(row):
                        cell = cells[ci]
                        cell.text = cell_text
                        for paragraph in cell.paragraphs:
                            for run in paragraph.runs:
                                run.font.size = Pt(8.2)
                                if ri == 0:
                                    run.bold = True
                doc.add_paragraph()
            continue
        if text.startswith("#### "):
            doc.add_heading(text[5:], level=3)
        elif text.startswith("### "):
            doc.add_heading(text[4:], level=3)
        elif text.startswith("## "):
            doc.add_heading(text[3:], level=1 if text[3:].startswith("The ") else 2)
        elif text.startswith("# "):
            doc.add_heading(text[2:], level=1)
        elif text.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.28)
            p.paragraph_format.right_indent = Inches(0.2)
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(8)
            add_markdown_runs(p, text[2:])
            for run in p.runs:
                run.italic = True
                run.font.color.rgb = RGBColor(33, 80, 104)
        elif re.match(r"^\d+\.\s", text):
            p = doc.add_paragraph(style="List Number")
            add_markdown_runs(p, re.sub(r"^\d+\.\s", "", text))
        elif text.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            add_markdown_runs(p, text[2:])
        else:
            p = doc.add_paragraph()
            add_markdown_runs(p, text)
            if text.startswith("**Publication recommendation:"):
                for run in p.runs:
                    run.bold = True
                    run.font.color.rgb = RGBColor(153, 86, 26)
        i += 1

    for sec in doc.sections:
        footer = sec.footer.paragraphs[0]
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
        footer.add_run("James Paul Jackson · v1.0.0 · Local review copy").font.size = Pt(8)
    doc.save(ROOT / "whitepaper.docx")


def reportlab_inline(text: str) -> str:
    escaped = escape(text)
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escaped)
    escaped = re.sub(r"`([^`]+)`", r'<font name="DejaVuSansMono">\1</font>', escaped)
    return escaped


def build_pdf() -> None:
    sans = Path(font_manager.findfont("DejaVu Sans"))
    sans_bold = Path(font_manager.findfont(font_manager.FontProperties(family="DejaVu Sans", weight="bold")))
    sans_italic = Path(font_manager.findfont(font_manager.FontProperties(family="DejaVu Sans", style="oblique")))
    mono = Path(font_manager.findfont("DejaVu Sans Mono"))
    pdfmetrics.registerFont(TTFont("DejaVuSans", str(sans)))
    pdfmetrics.registerFont(TTFont("DejaVuSans-Bold", str(sans_bold)))
    pdfmetrics.registerFont(TTFont("DejaVuSans-Italic", str(sans_italic)))
    pdfmetrics.registerFont(TTFont("DejaVuSansMono", str(mono)))
    pdfmetrics.registerFontFamily("DejaVuSans", normal="DejaVuSans", bold="DejaVuSans-Bold", italic="DejaVuSans-Italic", boldItalic="DejaVuSans-Bold")

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="BodyCustom", parent=styles["BodyText"], fontName="DejaVuSans", fontSize=8.7, leading=12.6, alignment=TA_JUSTIFY, spaceAfter=6, textColor=colors.HexColor("#263646")))
    styles.add(ParagraphStyle(name="H1Custom", parent=styles["Heading1"], fontName="DejaVuSans-Bold", fontSize=17, leading=21, textColor=colors.HexColor("#123456"), spaceBefore=12, spaceAfter=7, keepWithNext=True))
    styles.add(ParagraphStyle(name="H2Custom", parent=styles["Heading2"], fontName="DejaVuSans-Bold", fontSize=12.2, leading=15, textColor=colors.HexColor("#1B5670"), spaceBefore=9, spaceAfter=5, keepWithNext=True))
    styles.add(ParagraphStyle(name="H3Custom", parent=styles["Heading3"], fontName="DejaVuSans-Bold", fontSize=10.4, leading=13, textColor=colors.HexColor("#1B5670"), spaceBefore=7, spaceAfter=4, keepWithNext=True))
    styles.add(ParagraphStyle(name="QuoteCustom", parent=styles["BodyCustom"], leftIndent=16, rightIndent=12, borderWidth=0, borderPadding=5, textColor=colors.HexColor("#16465C"), italic=True, alignment=TA_LEFT, backColor=colors.HexColor("#F3F7FA")))
    styles.add(ParagraphStyle(name="SmallCustom", parent=styles["BodyCustom"], fontSize=7.2, leading=9.2, alignment=TA_LEFT, spaceAfter=2))
    styles.add(ParagraphStyle(name="CodeCustom", parent=styles["Code"], fontName="DejaVuSansMono", fontSize=7.5, leading=10, leftIndent=12, rightIndent=12, backColor=colors.HexColor("#F2F5F8"), borderPadding=6, spaceBefore=4, spaceAfter=8))
    styles.add(ParagraphStyle(name="CoverTitle", fontName="DejaVuSans-Bold", fontSize=25, leading=31, alignment=TA_CENTER, textColor=colors.HexColor("#123456"), spaceBefore=18, spaceAfter=8))
    styles.add(ParagraphStyle(name="CoverSub", fontName="DejaVuSans-Italic", fontSize=15, leading=20, alignment=TA_CENTER, textColor=colors.HexColor("#1B5670"), spaceAfter=14))
    styles.add(ParagraphStyle(name="CoverMeta", fontName="DejaVuSans", fontSize=9.5, leading=14, alignment=TA_CENTER, textColor=colors.HexColor("#53687D")))

    out = ROOT / "whitepaper.pdf"
    doc = SimpleDocTemplate(str(out), pagesize=letter, rightMargin=0.78*inch, leftMargin=0.78*inch, topMargin=0.72*inch, bottomMargin=0.68*inch, title="Exact Spectral Majorization of Depolarizing Channels", author="James Paul Jackson", subject="Two-site and graph-state input classes")
    story = [Spacer(1, 0.22*inch), Image(str(PNG), width=6.92*inch, height=1.6*inch), Spacer(1, 0.22*inch), Paragraph("EXACT SPECTRAL MAJORIZATION<br/>OF DEPOLARIZING CHANNELS", styles["CoverTitle"]), Paragraph("Two-Site and Graph-State Input Classes", styles["CoverSub"]), Paragraph("James Paul Jackson<br/>Version 1.0.0 · 3 December 2026<br/>Independent mathematical audit · Local review copy", styles["CoverMeta"]), PageBreak()]

    lines = body_lines()
    i = 0
    in_code = False
    in_references = False
    code_lines: list[str] = []
    while i < len(lines):
        text = lines[i].strip()
        if text.startswith("```"):
            if not in_code:
                in_code = True
                code_lines = []
            else:
                story.append(Preformatted("\n".join(code_lines), styles["CodeCustom"]))
                in_code = False
            i += 1
            continue
        if in_code:
            code_lines.append(lines[i])
            i += 1
            continue
        if not text or text == "---":
            i += 1
            continue
        if text.startswith("|"):
            rows, i = parse_table(lines, i)
            if rows:
                data = [[Paragraph(reportlab_inline(c), styles["SmallCustom"]) for c in row] for row in rows]
                tbl = Table(data, repeatRows=1, hAlign="LEFT")
                tbl.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1B5670")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#AAB8C6")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F2F6F8")]),
                    ("LEFTPADDING", (0, 0), (-1, -1), 5),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                    ("TOPPADDING", (0, 0), (-1, -1), 4),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ]))
                story.extend([Spacer(1, 4), tbl, Spacer(1, 8)])
            continue
        if text.startswith("#### "):
            story.append(Paragraph(reportlab_inline(text[5:]), styles["H3Custom"]))
        elif text.startswith("### "):
            story.append(Paragraph(reportlab_inline(text[4:]), styles["H3Custom"]))
        elif text.startswith("## "):
            story.append(Paragraph(reportlab_inline(text[3:]), styles["H1Custom"] if text[3:].startswith("The ") else styles["H2Custom"]))
            if text[3:] == "References":
                in_references = True
        elif text.startswith("# "):
            story.append(Paragraph(reportlab_inline(text[2:]), styles["H1Custom"]))
        elif text.startswith("> "):
            story.append(Paragraph(reportlab_inline(text[2:]), styles["QuoteCustom"]))
        elif re.match(r"^\d+\.\s", text):
            item = re.sub(r"^\d+\.\s", "", text)
            story.append(Paragraph("•&nbsp;&nbsp;" + reportlab_inline(item), styles["SmallCustom"] if in_references else styles["BodyCustom"]))
        elif text.startswith("- "):
            story.append(Paragraph("•&nbsp;&nbsp;" + reportlab_inline(text[2:]), styles["SmallCustom"] if in_references else styles["BodyCustom"]))
        else:
            story.append(Paragraph(reportlab_inline(text), styles["BodyCustom"]))
        i += 1

    def page(canvas, document):
        canvas.saveState()
        if document.page > 1:
            canvas.setStrokeColor(colors.HexColor("#D5DEE6"))
            canvas.line(0.78*inch, 0.52*inch, letter[0]-0.78*inch, 0.52*inch)
            canvas.setFont("DejaVuSans", 7.5)
            canvas.setFillColor(colors.HexColor("#66798B"))
            canvas.drawString(0.78*inch, 0.35*inch, "James Paul Jackson · v1.0.0 · Local review copy")
            canvas.drawRightString(letter[0]-0.78*inch, 0.35*inch, str(document.page))
        canvas.restoreState()

    doc.build(story, onFirstPage=page, onLaterPages=page)


def main() -> None:
    (ROOT / "media").mkdir(exist_ok=True)
    make_banner()
    build_docx()
    build_pdf()
    print(f"Built {ROOT / 'whitepaper.docx'} and {ROOT / 'whitepaper.pdf'}")


if __name__ == "__main__":
    main()
