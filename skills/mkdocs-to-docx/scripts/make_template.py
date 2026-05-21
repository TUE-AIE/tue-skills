"""Generate the TU/e reference .docx that pandoc uses as a style template.

Run once after cloning (or whenever styles need updating):

    python .claude/skills/mkdocs-to-docx/scripts/make_template.py

Output: templates/tue-template.docx (next to this script's parent).

Colors and fonts mirror docs/assets/css/tue-theme.css so the Word output
matches the published site's identity.
"""

from __future__ import annotations

import sys
from pathlib import Path

try:
    from docx import Document
    from docx.enum.style import WD_STYLE_TYPE
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor
except ImportError:
    print("ERROR: python-docx not installed. Install with:\n  pip install python-docx",
          file=sys.stderr)
    raise SystemExit(2)


# TU/e brand palette (from tue-theme.css)
TUE_RED = RGBColor(0xC7, 0x21, 0x25)
TUE_RED_BRIGHT = RGBColor(0xCC, 0x00, 0x00)
TUE_MAROON = RGBColor(0x61, 0x03, 0x01)
TUE_TEXT = RGBColor(0x44, 0x47, 0x46)
TUE_TEXT_LIGHT = RGBColor(0x6F, 0x6F, 0x6F)
TUE_DARK = RGBColor(0x33, 0x33, 0x33)
TUE_BG_LIGHT = "F4F4F4"  # shading fill, no alpha
TUE_BG_WARM = "F8F7F6"
TUE_BORDER = "EAEAEA"
TUE_BLACK = RGBColor(0x00, 0x00, 0x00)

# Admonition accent colors
ACCENT_NOTE = "C72125"      # red
ACCENT_INFO = "0066CC"      # blue
ACCENT_WARNING = "E07B00"   # amber
ACCENT_DANGER = "9C0000"    # deep red

# Card / domain colors
COLOR_RESEARCH = "0066B3"     # research blue
COLOR_EDUCATION = "6A4C93"    # education purple
COLOR_CORPORATE = "2A6F2A"    # corporate green

BODY_FONT = "Lato"
BODY_FONT_FALLBACK = "Calibri"
CODE_FONT = "Fira Code"
CODE_FONT_FALLBACK = "Consolas"


def shading(fill_hex: str) -> OxmlElement:
    el = OxmlElement("w:shd")
    el.set(qn("w:val"), "clear")
    el.set(qn("w:color"), "auto")
    el.set(qn("w:fill"), fill_hex)
    return el


def left_border(color_hex: str, width_pt: int = 24) -> OxmlElement:
    """Return a w:pBdr element with a single left border."""
    pBdr = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), str(width_pt))  # in 1/8 pt
    left.set(qn("w:space"), "4")
    left.set(qn("w:color"), color_hex)
    pBdr.append(left)
    return pBdr


def bottom_border(color_hex: str, width_pt: int = 24) -> OxmlElement:
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(width_pt))
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color_hex)
    pBdr.append(bottom)
    return pBdr


def set_font(run_or_style, name: str, fallback: str = ""):
    """Apply font name including East-Asian/cs slot to a run or style."""
    rPr = run_or_style.element.get_or_add_rPr() if hasattr(run_or_style, "element") else None
    if rPr is None:
        # python-docx style: use the .font attribute
        run_or_style.font.name = name
        return
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for slot in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(slot), name)


def configure_page(doc: Document) -> None:
    for section in doc.sections:
        section.page_height = Cm(29.7)
        section.page_width = Cm(21.0)
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)
        section.header_distance = Cm(1.25)
        section.footer_distance = Cm(1.25)


def configure_header_footer(doc: Document) -> None:
    section = doc.sections[0]
    header = section.header.paragraphs[0]
    header.text = "TU/e — AI Reference Architecture"
    for run in header.runs:
        run.font.name = BODY_FONT
        run.font.size = Pt(9)
        run.font.color.rgb = TUE_TEXT_LIGHT
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    # Insert PAGE field
    run = footer.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.text = " PAGE "
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_sep)
    run._r.append(fld_end)
    run.font.name = BODY_FONT
    run.font.size = Pt(9)
    run.font.color.rgb = TUE_TEXT_LIGHT


def configure_normal(doc: Document) -> None:
    normal = doc.styles["Normal"]
    normal.font.name = BODY_FONT
    normal.font.size = Pt(11)
    normal.font.color.rgb = TUE_TEXT
    set_font_for_style(normal, BODY_FONT)
    pf = normal.paragraph_format
    pf.space_after = Pt(6)
    pf.line_spacing = 1.3


def set_font_for_style(style, name: str) -> None:
    """Ensure rFonts in style's rPr covers all slots."""
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for slot in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(slot), name)


def configure_title(doc: Document) -> None:
    title = doc.styles["Title"]
    title.font.name = BODY_FONT
    title.font.size = Pt(32)
    title.font.bold = True
    title.font.color.rgb = TUE_MAROON
    set_font_for_style(title, BODY_FONT)
    pf = title.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(12)
    pf.keep_with_next = True

    subtitle = doc.styles["Subtitle"]
    subtitle.font.name = BODY_FONT
    subtitle.font.size = Pt(16)
    subtitle.font.italic = True
    subtitle.font.color.rgb = TUE_TEXT_LIGHT
    set_font_for_style(subtitle, BODY_FONT)


def configure_headings(doc: Document) -> None:
    settings = [
        ("Heading 1", 24, TUE_MAROON, True, 18, 12, bottom_border(ACCENT_NOTE, 32)),
        ("Heading 2", 18, TUE_MAROON, True, 14, 8, bottom_border(TUE_BORDER, 8)),
        ("Heading 3", 14, TUE_DARK, True, 10, 6, None),
        ("Heading 4", 12, TUE_DARK, True, 8, 4, None),
        ("Heading 5", 11, TUE_DARK, True, 6, 3, None),
    ]
    for name, size, color, bold, before, after, border in settings:
        style = doc.styles[name]
        style.font.name = BODY_FONT
        style.font.size = Pt(size)
        style.font.bold = bold
        style.font.color.rgb = color
        set_font_for_style(style, BODY_FONT)
        pf = style.paragraph_format
        pf.space_before = Pt(before)
        pf.space_after = Pt(after)
        pf.keep_with_next = True
        if border is not None:
            pPr = style.element.get_or_add_pPr()
            # Remove any pre-existing border, then add ours.
            for old in pPr.findall(qn("w:pBdr")):
                pPr.remove(old)
            pPr.append(border)


def add_paragraph_style(doc: Document, name: str, *,
                        font_size: int = 11,
                        font_color: RGBColor | None = None,
                        bold: bool = False,
                        italic: bool = False,
                        fill: str | None = None,
                        left_accent: str | None = None,
                        bottom: str | None = None,
                        alignment: WD_ALIGN_PARAGRAPH | None = None,
                        space_before: int = 6,
                        space_after: int = 6,
                        base: str = "Normal") -> None:
    if name in doc.styles:
        return
    style = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    style.base_style = doc.styles[base]
    style.font.name = BODY_FONT
    style.font.size = Pt(font_size)
    if font_color is not None:
        style.font.color.rgb = font_color
    style.font.bold = bold
    style.font.italic = italic
    set_font_for_style(style, BODY_FONT)
    pf = style.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    if alignment is not None:
        pf.alignment = alignment
    pPr = style.element.get_or_add_pPr()
    if fill is not None:
        pPr.append(shading(fill))
    if left_accent is not None:
        pPr.append(left_border(left_accent, 32))
    if bottom is not None:
        pPr.append(bottom_border(bottom, 8))


def add_character_style(doc: Document, name: str, *,
                        color: RGBColor | None = None,
                        bold: bool = False,
                        italic: bool = False,
                        fill: str | None = None,
                        font: str = BODY_FONT,
                        size: int | None = None) -> None:
    if name in doc.styles:
        return
    style = doc.styles.add_style(name, WD_STYLE_TYPE.CHARACTER)
    if color is not None:
        style.font.color.rgb = color
    style.font.bold = bold
    style.font.italic = italic
    style.font.name = font
    if size is not None:
        style.font.size = Pt(size)
    rPr = style.element.get_or_add_rPr()
    # Font slots
    rFonts = OxmlElement("w:rFonts")
    for slot in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(slot), font)
    rPr.append(rFonts)
    if fill is not None:
        rPr.append(shading(fill))


def configure_code(doc: Document) -> None:
    # Inline code style
    add_character_style(
        doc, "Verbatim Char",
        font=CODE_FONT,
        size=10,
        color=TUE_MAROON,
        fill=TUE_BG_LIGHT,
    )
    # Block code style (pandoc uses "Source Code" for ```code``` blocks)
    if "Source Code" not in doc.styles:
        style = doc.styles.add_style("Source Code", WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = doc.styles["Normal"]
        style.font.name = CODE_FONT
        style.font.size = Pt(9)
        style.font.color.rgb = TUE_DARK
        set_font_for_style(style, CODE_FONT)
        pf = style.paragraph_format
        pf.space_before = Pt(6)
        pf.space_after = Pt(6)
        pf.left_indent = Cm(0.5)
        pPr = style.element.get_or_add_pPr()
        pPr.append(shading(TUE_BG_LIGHT))
        pPr.append(left_border("CCCCCC", 16))


def configure_quote(doc: Document) -> None:
    quote = doc.styles["Quote"] if "Quote" in doc.styles else \
        doc.styles.add_style("Quote", WD_STYLE_TYPE.PARAGRAPH)
    quote.base_style = doc.styles["Normal"]
    quote.font.italic = True
    quote.font.color.rgb = TUE_TEXT
    pf = quote.paragraph_format
    pf.left_indent = Cm(0.5)
    pf.space_before = Pt(6)
    pf.space_after = Pt(6)
    pPr = quote.element.get_or_add_pPr()
    pPr.append(left_border(ACCENT_NOTE, 32))


def configure_admonitions(doc: Document) -> None:
    add_paragraph_style(doc, "Admonition Note",
                        fill="FCEFEF", left_accent=ACCENT_NOTE)
    add_paragraph_style(doc, "Admonition Info",
                        fill="EAF2FB", left_accent=ACCENT_INFO)
    add_paragraph_style(doc, "Admonition Warning",
                        fill="FBF1E1", left_accent=ACCENT_WARNING)
    add_paragraph_style(doc, "Admonition Danger",
                        fill="F9E1E1", left_accent=ACCENT_DANGER)
    add_paragraph_style(doc, "Admonition Title",
                        fill="FCEFEF", left_accent=ACCENT_NOTE,
                        bold=True, font_color=TUE_MAROON,
                        space_before=8, space_after=2)
    # Pandoc-generated divs land as "First Paragraph", which we leave alone;
    # we apply Admonition Note/Info/... after the fact in post-processing.


def configure_tue_custom(doc: Document) -> None:
    # Cross-cutting bar
    add_paragraph_style(doc, "Cross Cutting",
                        font_size=12, font_color=RGBColor(0xFF, 0xFF, 0xFF),
                        bold=True, fill="000000",
                        alignment=WD_ALIGN_PARAGRAPH.CENTER,
                        space_before=12, space_after=12)
    # Open question
    add_paragraph_style(doc, "Open Question",
                        font_size=11, italic=True,
                        font_color=TUE_TEXT,
                        fill=TUE_BG_WARM,
                        left_accent="6F6F6F",
                        space_before=8, space_after=8)
    # Domain cards
    add_paragraph_style(doc, "Domain Card Research",
                        fill="E5F0F8", left_accent=COLOR_RESEARCH,
                        bold=False)
    add_paragraph_style(doc, "Domain Card Education",
                        fill="EFEAF5", left_accent=COLOR_EDUCATION)
    add_paragraph_style(doc, "Domain Card Corporate",
                        fill="E8F2E8", left_accent=COLOR_CORPORATE)
    add_paragraph_style(doc, "Spectrum Label",
                        font_size=9, bold=True,
                        font_color=TUE_TEXT_LIGHT,
                        alignment=WD_ALIGN_PARAGRAPH.CENTER,
                        space_before=6, space_after=2)
    add_paragraph_style(doc, "Spectrum Arrow",
                        font_size=14, font_color=TUE_RED,
                        alignment=WD_ALIGN_PARAGRAPH.CENTER,
                        space_before=2, space_after=2)

    # Character styles for req tags
    add_character_style(doc, "Req Legal",
                        color=RGBColor(0xFF, 0xFF, 0xFF), bold=True,
                        fill="C72125", size=9)
    add_character_style(doc, "Req Institutional",
                        color=RGBColor(0xFF, 0xFF, 0xFF), bold=True,
                        fill="444746", size=9)


def configure_toc(doc: Document) -> None:
    # Pandoc emits "TOC Heading" and "toc 1..3" — tweak colors.
    for name in ("toc 1", "toc 2", "toc 3"):
        if name in doc.styles:
            style = doc.styles[name]
            style.font.name = BODY_FONT
            set_font_for_style(style, BODY_FONT)
    if "TOC Heading" in doc.styles:
        toch = doc.styles["TOC Heading"]
        toch.font.color.rgb = TUE_MAROON
        toch.font.bold = True


def build() -> Path:
    out_dir = Path(__file__).resolve().parent.parent / "templates"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "tue-template.docx"

    doc = Document()
    configure_page(doc)
    configure_header_footer(doc)
    configure_normal(doc)
    configure_title(doc)
    configure_headings(doc)
    configure_code(doc)
    configure_quote(doc)
    configure_admonitions(doc)
    configure_tue_custom(doc)
    configure_toc(doc)

    # Add a single placeholder paragraph so the template has body content;
    # pandoc strips template body when --reference-doc is used.
    p = doc.add_paragraph(
        "This is the TU/e reference docx used by pandoc for style. "
        "Body content is replaced at conversion time."
    )
    p.style = doc.styles["Normal"]

    doc.save(out_path)
    return out_path


if __name__ == "__main__":
    path = build()
    print(f"Wrote {path}")
