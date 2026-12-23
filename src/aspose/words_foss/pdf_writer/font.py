"""Font application and reset helpers for the PDF writer."""


import math

from fpdf import FPDF

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss.pdf_writer.color import set_text_color
from aspose.words_foss.pdf_writer.constants import (
    CORE_FAMILY_ASCENT_DESCENT,
    CORE_FAMILY_X_HEIGHT,
    DEFAULT_FONT_NAME,
    DEFAULT_FONT_SIZE_PT,
    FONT_LINE_HEIGHT_MAP,
    FONT_X_HEIGHT_MAP,
    FPDF_FONT_FAMILY_MAP,
    HALF_POINTS_PER_POINT,
    LINE_HEIGHT_FACTOR,
    PT_TO_MM,
    SUBSCRIPT_LIFT,
    SUPERSCRIPT_LIFT,
    VERT_ALIGN_SCALE,
)
from aspose.words_foss.pdf_writer.font_sources import (
    SYMBOL_FONT_CORE_FAMILY,
    FontChoice,
    normalized_font_name,
    select_font,
)
from aspose.words_foss.pdf_writer.pdf_fonts import (
    font_context,
    register_font,
    set_decoration_size,
    set_script_hints,
)


def _resolve_fpdf_family(font_name: str) -> str:
    """Pick the closest fpdf2 core family for an LDM font name."""
    name_lower = font_name.lower()
    if not name_lower:
        return DEFAULT_FONT_NAME
    symbol = SYMBOL_FONT_CORE_FAMILY.get(normalized_font_name(name_lower))
    if symbol is not None:
        return symbol
    for triggers, family in FPDF_FONT_FAMILY_MAP:
        if any(t in name_lower for t in triggers):
            return family
    return DEFAULT_FONT_NAME


def _source_xheight(name_lower: str) -> int | None:
    for triggers, xheight in FONT_X_HEIGHT_MAP:
        if any(t in name_lower for t in triggers):
            return xheight
    return None


def _size_ratio(name_lower: str, target_family: str) -> float:
    """Scale factor to apply when rendering ``name_lower`` as ``target_family``.

    Matches the source font's x-height against the target family's, so the
    rendered glyph height stays visually close to the requested font.
    """
    src = _source_xheight(name_lower)
    tgt = CORE_FAMILY_X_HEIGHT.get(target_family)
    if src is None or not tgt:
        return 1.0
    return src / tgt


def _table_line_height(name_lower: str) -> float | None:
    return FONT_LINE_HEIGHT_MAP.get(normalized_font_name(name_lower))


def natural_line_height_mm(size_pt: float, font_name: str = "") -> float:
    """Word's "single" line height (mm) for *size_pt* of the requested font.

    With an installed font: its own metrics (winAscent + winDescent + hhea
    lineGap, as Word).  When the font is a substitute, a requested font
    listed in ``FONT_LINE_HEIGHT_MAP`` keeps its own (Word's) line pitch -
    the document was laid out with it (Cambria -> Caladea: 1.17, not 1.30).
    Without font files: the table, else ``LINE_HEIGHT_FACTOR`` (the core
    family's size is x-height-scaled in ``apply_run_font``, not the pitch).
    """
    name_lower = (font_name or "").lower()
    choice = select_font(font_name or "")
    table = _table_line_height(name_lower)
    if choice is not None and not (choice.substituted and table is not None):
        ratio = choice.face.line_height_em()
    else:
        ratio = table if table is not None else LINE_HEIGHT_FACTOR
    return size_pt * PT_TO_MM * ratio


def natural_ascent_mm(size_pt: float, font_name: str = "") -> float:
    """The part of ``natural_line_height_mm`` above the baseline (mm).

    Word puts the baseline of a single line at its top + the font's ascent
    (usWinAscent / unitsPerEm × size); winDescent and the line gap lie below
    it.  The requested font's line height is split in the proportion of the
    drawn font's metrics - for the font itself that is exactly its
    usWinAscent - a substitute's or, without font files, the core family's
    (AFM ascender / descender, ``CORE_FAMILY_ASCENT_DESCENT``).
    """
    total = natural_line_height_mm(size_pt, font_name)
    choice = select_font(font_name or "")
    if choice is not None:
        face = choice.face
        asc = face.win_ascent or face.ascent
        whole = asc + (face.win_descent or -face.descent) + max(0, face.line_gap)
    else:
        asc, desc = CORE_FAMILY_ASCENT_DESCENT.get(
            _resolve_fpdf_family((font_name or "").lower()), CORE_FAMILY_ASCENT_DESCENT[DEFAULT_FONT_NAME]
        )
        whole = asc + desc
    return total * asc / whole if whole > 0 else total


def installed_font(
    pdf: FPDF, name: str, bold: bool = False, italic: bool = False
) -> tuple[str, FontChoice] | None:
    """``(fpdf2 family, choice)`` of the installed font drawn for *name*, or
    ``None`` when the core PDF fonts are used (symbol fonts, no font files,
    a plain FPDF)."""
    if font_context(pdf) is None:
        return None
    choice = select_font(name or "", bold, italic)
    if choice is None:
        return None
    family = register_font(pdf, choice)
    return (family, choice) if family else None


def set_font_named(pdf: FPDF, name: str, style: str = "", size: float = 0) -> None:
    """``pdf.set_font`` for a font *name* (a Word font or a core family name):
    the installed font chosen for it, else the closest core family."""
    style = style.upper()
    set_script_hints(pdf, name=name)
    real = installed_font(pdf, name, "B" in style, "I" in style)
    if real is not None:
        family, choice = real
        pdf.set_font(family, style=choice.style + ("U" if "U" in style else ""), size=size)
        return
    name_lower = (name or "").lower()
    family = _resolve_fpdf_family(name_lower)
    if size:
        size *= _size_ratio(name_lower, family)
    pdf.set_font(family, style=style, size=size)


def run_text_font_name(font: ldm.FossFont) -> str:
    """The run's font for the characters that are neither East Asian nor complex script.

    Word gives every character the font of its slot (ECMA-376 Part 1, 17.3.2.26 ``w:rFonts``):
    ``w:ascii`` for U+0000-U+007F, ``w:hAnsi`` for the other Latin / Cyrillic / Greek ...,
    ``w:eastAsia`` for East Asian characters and ``w:cs`` for complex scripts (``font_fallback``
    sends those two to their slot font).  The LDM ``name`` is the port's ``Font.name``: the font of
    the slot of the run's *first* character, so a run starting with a Chinese character carries its
    East Asian font there, which must not draw the Latin letters and digits of the run.  Such a run
    uses ``name_ascii`` instead (LDM has no ``name_other``: the hAnsi font of a run is taken equal to
    its ascii font, as Word's font dialog sets both).  A run whose ``name`` is its complex-script font
    keeps it: the port gives every character of a ``w:cs`` / ``w:rtl`` run that slot.
    """
    name = font.name or ""
    if (
        font.name_ascii
        and name
        and normalized_font_name(name) == normalized_font_name(font.name_far_east or "")
        and normalized_font_name(name) != normalized_font_name(font.name_ascii)
    ):
        return font.name_ascii
    return name


def apply_run_font(pdf: FPDF, font: ldm.FossFont, default_size: float = DEFAULT_FONT_SIZE_PT) -> str:
    """Apply font properties from an LDM Font and return the fpdf2 style string."""
    style = ""
    if font.bold:
        style += "B"
    if font.italic:
        style += "I"
    if font.underline:
        style += "U"

    size = font.size if font.size > 0 else default_size

    text_font = run_text_font_name(font)
    real = installed_font(pdf, text_font, bool(font.bold), bool(font.italic))
    if real is not None:
        # An installed font: its own widths at the run's own size; East Asian
        # and complex-script characters use the run's fonts for them, then
        # the fallback chain (``font_fallback``).
        family, choice = real
        pdf.set_font(family, style=choice.style + ("U" if font.underline else ""), size=size)
        set_script_hints(pdf, font.name_far_east, font.locale_id_far_east, font.name_bi, text_font)
    else:
        name_lower = text_font.lower()
        font_name = _resolve_fpdf_family(name_lower)
        size *= _size_ratio(name_lower, font_name)
        pdf.set_font(font_name, style=style, size=size)
    # ``char_vpos`` is not reset by ``set_font``: drop a super/subscript left
    # over from an earlier run (see ``apply_run_effects``).
    pdf.char_vpos = "LINE"
    set_decoration_size(pdf, None)

    # Apply text color
    set_text_color(pdf, font.color)

    return style


def _reduced_size_ratio(size_pt: float, scale: float) -> float:
    """Ratio of Word's reduced size to *size_pt* for a nominal *scale*.

    Word rounds synthesized sizes to the nearest half point, the unit of
    ``w:sz``.  Observed in Word's output (the ideal PDFs): small caps of
    Calibri 11 pt are 9 pt (8.8), superscript of 11 pt 7 pt (7.15), of 8 pt
    5 pt (5.2).
    """
    halves = HALF_POINTS_PER_POINT
    reduced = math.floor(size_pt * scale * halves + 0.5) / halves
    return reduced / size_pt if reduced > 0 else scale


def vert_align_scale(pdf: FPDF, font: ldm.FossFont, superscript: bool) -> float:
    """Nominal super/subscript size factor of the run's font: the font's own
    OS/2 ySuperscriptYSize / ySubscriptYSize when it is installed, else the
    value of Microsoft's core text fonts (``VERT_ALIGN_SCALE``).  A substitute
    face does not count: the document was laid out with the requested font
    (DejaVu Sans for Calibri would make the superscript half a point bigger)."""
    real = installed_font(pdf, font.name or "", bool(font.bold), bool(font.italic))
    if real is not None and not real[1].substituted:
        face = real[1].face
        size = face.superscript_size if superscript else face.subscript_size
        if size > 0 and face.units_per_em:
            return size / face.units_per_em
    return VERT_ALIGN_SCALE


def text_box_em(pdf: FPDF, font_name: str, bold: bool = False, italic: bool = False) -> tuple[float, float]:
    """(ascent, descent) per em of the box Word gives a run's text (highlight):
    the requested font's single line height (``natural_line_height_mm``),
    split as the drawn font splits it - its winAscent / winDescent when it is
    installed, else the core family's AFM ascender / descender."""
    total = natural_line_height_mm(1.0, font_name) / PT_TO_MM
    real = installed_font(pdf, font_name, bold, italic)
    if real is not None:
        face = real[1].face
        asc = face.win_ascent or face.ascent
        desc = face.win_descent or -face.descent
    else:
        asc, desc = CORE_FAMILY_ASCENT_DESCENT.get(
            _resolve_fpdf_family((font_name or "").lower()), CORE_FAMILY_ASCENT_DESCENT[DEFAULT_FONT_NAME]
        )
    if asc + desc <= 0:
        return total, 0.0
    return total * asc / (asc + desc), total * desc / (asc + desc)


def apply_run_effects(
    pdf: FPDF, font: ldm.FossFont, default_size: float = DEFAULT_FONT_SIZE_PT, scale: float = 1.0
) -> None:
    """``apply_run_font`` plus the effects that only per-run rendering honours.

    Strikethrough and super/subscript are drawn by fpdf2 itself (text rise,
    smaller glyphs, a strike line spanning exactly the written glyphs), so
    they follow the text wherever ``write``/``cell`` puts it.  *scale* shrinks
    the size further (small-caps lowercase letters, see ``caps_parts``).
    Whole-paragraph paths keep ``apply_run_font``: there the first run's
    font would otherwise spread over the whole text.
    """
    apply_run_font(pdf, font, default_size=default_size)
    size = font.size if font.size > 0 else default_size
    if scale != 1.0:
        # The underline / strike line stays the run's (see ``aw_set_decoration_size``).
        set_decoration_size(pdf, pdf.font_size_pt)
        pdf.set_font_size(pdf.font_size_pt * _reduced_size_ratio(size, scale))
        size *= scale
    pdf.strikethrough = bool(font.strike_through)
    if font.superscript or font.subscript:
        pdf.sup_scale = pdf.sub_scale = _reduced_size_ratio(
            size, vert_align_scale(pdf, font, bool(font.superscript))
        )
        pdf.sup_lift = SUPERSCRIPT_LIFT
        pdf.sub_lift = SUBSCRIPT_LIFT
        pdf.char_vpos = "SUP" if font.superscript else "SUB"


def clear_run_effects(pdf: FPDF) -> None:
    """Undo ``apply_run_effects`` so text drawn after the runs (list labels,
    the next paragraph) is plain again."""
    pdf.strikethrough = False
    pdf.char_vpos = "LINE"
    set_decoration_size(pdf, None)


def reset_font(pdf: FPDF) -> None:
    """Reset font to defaults."""
    set_font_named(pdf, DEFAULT_FONT_NAME, size=DEFAULT_FONT_SIZE_PT)
    pdf.set_text_color(0, 0, 0)
    pdf.char_vpos = "LINE"
    set_decoration_size(pdf, None)
