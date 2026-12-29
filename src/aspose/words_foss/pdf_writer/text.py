"""Text utility functions for the PDF writer."""


import re
import unicodedata
from itertools import groupby
from typing import Optional, Tuple

from fpdf import FPDF

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss.model.enums import FossStyleIdentifier
from aspose.words_foss.pdf_writer.complex_text import shape_text
from aspose.words_foss.pdf_writer.constants import FIT_EPS_MM, FPDF_ALIGN, INLINE_LINK_RE, SMALL_CAPS_SCALE
from aspose.words_foss.pdf_writer.color import parse_color
from aspose.words_foss.pdf_writer.font_fallback import _SCRIPT_RANGES, CJK_SCRIPTS, script_of
from aspose.words_foss.pdf_writer.linked_pictures import visible_runs
from aspose.words_foss.pdf_writer.font_sources import normalized_font_name, real_fonts_available

# Built-in PDF fonts are latin-1 only; transliterate common typographic
# punctuation before encoding so it survives.
_LATIN1_FALLBACK = {
    "\u2018": "'",  # LEFT SINGLE QUOTATION MARK
    "\u2019": "'",  # RIGHT SINGLE QUOTATION MARK / apostrophe
    "\u201a": ",",  # SINGLE LOW-9 QUOTATION MARK
    "\u201b": "'",  # SINGLE HIGH-REVERSED-9 QUOTATION MARK
    "\u201c": '"',  # LEFT DOUBLE QUOTATION MARK
    "\u201d": '"',  # RIGHT DOUBLE QUOTATION MARK
    "\u201e": ",,",  # DOUBLE LOW-9 QUOTATION MARK
    "\u2013": "-",  # EN DASH
    "\u2014": "--",  # EM DASH
    "\u2015": "--",  # HORIZONTAL BAR
    "\u2026": "...",  # HORIZONTAL ELLIPSIS
    # Bullet glyphs absent from Latin-1 collapse to MIDDLE DOT.
    "\u2022": "\u00b7",  # BULLET
    "\u2023": "\u00b7",  # TRIANGULAR BULLET
    "\u2043": "\u00b7",  # HYPHEN BULLET
    "\uf0b7": "\u00b7",  # Symbol-font bullet (Word lvlText)
    "\uf0a7": "\u00b7",  # Wingdings diamond (sub-bullet)
    "\u2009": " ",  # THIN SPACE
    "\u200a": " ",  # HAIR SPACE
    "\u200b": "",  # ZERO WIDTH SPACE
    "\u00a0": " ",  # NO-BREAK SPACE -> regular space (also in latin-1 but normalise)
    "\u2011": "-",  # NON-BREAKING HYPHEN
    "\u2212": "-",  # MINUS SIGN
    "\u2122": "(TM)",  # TRADE MARK SIGN
}


_SYMBOL_CODES_RE = re.compile("([\uf020-\uf0ff]+)")


def latin1_text(text: str, symbolic: bool = False, keep_symbol_codes: bool = False) -> str:
    """Transliterate so *text* survives the latin-1 built-in PDF fonts.

    *symbolic*: text for the core Symbol / ZapfDingbats fonts, whose codes
    are already single bytes (0xA0 is a glyph there, not a space).
    *keep_symbol_codes*: leave Word's symbol-font codes (U+F020..U+F0FF) as
    they are - the font they are drawn with decides (``core_symbol_text``).
    """
    if not text:
        return text
    if keep_symbol_codes and _SYMBOL_CODES_RE.search(text):
        parts = _SYMBOL_CODES_RE.split(text)
        return "".join(p if i % 2 else latin1_text(p, symbolic) for i, p in enumerate(parts))
    for src, dst in _LATIN1_FALLBACK.items():
        if src in text and not (symbolic and ord(src) < 0x100):
            text = text.replace(src, dst)
    return text.encode("latin-1", errors="replace").decode("latin-1")


def safe_text(text: str) -> str:
    """Prepare run text for drawing.

    With installed fonts (``font_sources``) the text stays Unicode - only
    invisible zero-width spaces are dropped; a character the chosen font
    lacks is handled by the font (``pdf_fonts``), and text that ends up in
    a core font is transliterated by ``AwFPDF.normalize_text``.  Without any
    font file the text is transliterated to latin-1 here, as before.
    """
    if not text:
        return text
    if real_fonts_available():
        return text.replace("\u200b", "") if "\u200b" in text else text
    return latin1_text(text, keep_symbol_codes=True)


# Word stores characters of non-Unicode "symbol" fonts at U+F000 + the font's
# own code (list ``lvlText``, ``w:sym``).  The core PDF Symbol font uses the
# same codes as Word's Symbol (0xB7 = bullet), so only the offset is removed.
# Wingdings has no core counterpart: its usual bullet shapes map to the
# matching ZapfDingbats code (by the Wingdings / ITC Zapf Dingbats code
# charts), with a size factor where the Zapf glyph is the bigger form.
# Wingdings' "small black square" (0xA7) is drawn with Zapf's black square
# (0x6E) at this factor - an approximation: the Wingdings glyph box is not
# available to compute it from, and the small/full square ratio differs from
# font to font (U+25AA / U+25A0: Liberation 0.51, DejaVu 0.65).
_WINGDINGS_SMALL_SQUARE_SCALE = 0.6
_WINGDINGS_TO_ZAPF: dict[int, Tuple[int, float]] = {
    0x6C: (0x6C, 1.0),  # black circle
    0x6E: (0x6E, 1.0),  # black square
    0x71: (0x71, 1.0),  # shadowed white square
    0x75: (0x75, 1.0),  # black diamond
    0x76: (0x76, 1.0),  # black diamond minus white X
    0xA7: (0x6E, _WINGDINGS_SMALL_SQUARE_SCALE),  # small black square
    0xD8: (0xE2, 1.0),  # three-D right arrowhead
    0xFB: (0x37, 1.0),  # ballot x
    0xFC: (0x33, 1.0),  # check mark
}


def _symbol_code(ch: str) -> Optional[int]:
    cp = ord(ch)
    if 0xF020 <= cp <= 0xF0FF:
        return cp - 0xF000
    return cp if cp < 0x100 else None


def core_symbol_text(text: str, family: str) -> Tuple[str, list[int]]:
    """Word's symbol-font codes (U+F020..U+F0FF, ``w:sym`` and symbol-font
    runs) in *text* drawn with the core ``symbol`` / ``zapfdingbats`` font,
    as that font's codes: Symbol uses Word's Symbol codes, Wingdings maps to
    ZapfDingbats where there is an equivalent.  Other characters are kept.
    Returns ``(text, code points without an equivalent)``.
    """
    if not _SYMBOL_CODES_RE.search(text):
        return text, []
    out: list[str] = []
    unmapped: list[int] = []
    for ch in text:
        cp = ord(ch)
        if 0xF020 <= cp <= 0xF0FF:
            code = cp - 0xF000
            if family == "zapfdingbats":
                mapped = _WINGDINGS_TO_ZAPF.get(code)
                if mapped is None:
                    unmapped.append(cp)
                    out.append("?")
                    continue
                code = mapped[0]
            out.append(chr(code))
        else:
            out.append(ch)
    return "".join(out), unmapped


def symbol_font_text(text: str, font_name: str) -> Optional[Tuple[str, str, float]]:
    """Map *text* in a Symbol/Wingdings font to ``(core family, text, size factor)``.

    Returns ``None`` when the font is not a symbol font or a character has no
    core-font glyph; the caller then keeps its text-font rendering.
    """
    name = normalized_font_name(font_name or "")
    codes = [_symbol_code(ch) for ch in text]
    if not text or None in codes:
        return None
    if name == "symbol":
        return "Symbol", "".join(chr(c) for c in codes), 1.0
    if name == "wingdings":  # the mapping is Wingdings' (1) code chart
        mapped = [_WINGDINGS_TO_ZAPF.get(c) for c in codes]
        if None in mapped:
            return None
        return "ZapfDingbats", "".join(chr(c) for c, _ in mapped), min(s for _, s in mapped)
    return None


def run_link_segments(run: ldm.FossRun, text: str) -> list[Tuple[str, Optional[str]]]:
    """Like :func:`extract_link_segments`; a run that is the result of a HYPERLINK field
    (``_hyperlink``, set by ``visible_runs``) is one link to the field's address as a whole -
    its text is the displayed result, never link markup."""
    target = getattr(run, "_hyperlink", None)
    if target:
        return [(text, target)]
    return extract_link_segments(text)


def extract_link_segments(text: str) -> list[Tuple[str, Optional[str]]]:
    """Split ``text`` into ``(chunk, url)`` segments around Markdown links."""
    segments: list[Tuple[str, Optional[str]]] = []
    idx = 0
    for m in INLINE_LINK_RE.finditer(text):
        if m.start() > idx:
            segments.append((text[idx : m.start()], None))
        display, url = m.group(1), m.group(2)
        segments.append((display, url))
        idx = m.end()
    if idx < len(text):
        segments.append((text[idx:], None))
    return segments or [(text, None)]


def apply_caps(text: str, font: ldm.FossFont) -> str:
    """Uppercase *text* when the run requests ``w:caps`` / ``w:smallCaps``."""
    if text and (font.all_caps or font.small_caps):
        return text.upper()
    return text


def caps_parts(text: str, font: ldm.FossFont) -> list[Tuple[str, float]]:
    """Split *text* into ``(text, size scale)`` parts the way Word draws caps.

    ``w:caps`` uppercases at full size.  ``w:smallCaps`` (without ``w:caps``)
    draws lowercase letters - and the spaces between them - as capitals at
    ``SMALL_CAPS_SCALE`` of the size; capitals, digits and punctuation keep
    the full size ("Subtle Reference" -> S·UBTLE ·R·EFERENCE).
    """
    if not text or font.all_caps or not font.small_caps:
        return [(apply_caps(text, font), 1.0)]
    return [
        ("".join(group).upper(), SMALL_CAPS_SCALE if small else 1.0)
        for small, group in groupby(text, key=lambda ch: ch.islower() or ch.isspace())
    ]


def plain_text(para: ldm.FossParagraph) -> str:
    """Return paragraph text with Markdown link syntax stripped and ``w:caps`` applied."""
    return "".join(
        apply_caps(chunk, run.font)
        for run in visible_runs(para)
        for chunk, _ in extract_link_segments(run.text or "")
    )


# Alignment of a right-to-left paragraph (w:bidi) as drawn: Word reads the transitional w:jc values
# "left" / "right" as the paragraph's start / end edge (ISO/IEC 29500-1 17.3.1.13 ST_Jc start / end), so
# in a right-to-left paragraph "left" is the right side and "right" the left side.
_RTL_ALIGN = {"L": "R", "R": "L"}


# Scripts whose words break between characters. why: not Hangul, Word breaks it at spaces (``w:wordWrap`` default).
_EAST_ASIAN = CJK_SCRIPTS - {"hangul"}
_FIRST_EAST_ASIAN = chr(min(start for start, _, script in _SCRIPT_RANGES if script in _EAST_ASIAN))
_NO_LINE_END = frozenset({"Ps", "Pi", "Sc"})  # opening brackets and quotes, currency signs
_NO_LINE_START = frozenset({"Pe", "Pf", "Po", "Lm", "Sk", "Mn", "Mc"})  # closing punctuation, iteration and voice marks


def has_east_asian(text: str) -> bool:
    """Whether *text* may have East Asian characters."""
    return max(text, default="") >= _FIRST_EAST_ASIAN


def _may_break(a: str, b: str) -> bool:
    """Whether a line may end between *a* and *b* with no space there: next to an East Asian character."""
    if max(a, b) < _FIRST_EAST_ASIAN or not _EAST_ASIAN & {script_of(ord(a)), script_of(ord(b))}:
        return False
    # why: the long vowel mark may start a line at Word's default strictness
    return unicodedata.category(a) not in _NO_LINE_END and (b in "\u30fc\uff70" or unicodedata.category(b) not in _NO_LINE_START)


def word_line_ends(
    word: str, widths: list[float], room: float, line_w: float, movable: bool, east_asian: bool = True
) -> list[int]:
    """Where the lines of *word* (character *widths*) end in *room*, then *line_w* mm: between East Asian
    characters, else inside; first at 0 when the word is *movable* to the next line as a whole."""
    ends: list[int] = []
    start = cut = 0
    used = 0.0
    for i, width in enumerate(widths):
        if east_asian and i > start and _may_break(word[i - 1], word[i]):
            cut = i
        while used + width > room + FIT_EPS_MM:
            if cut <= start and not movable:
                if i == start:  # why: a line has at least one character
                    break
                cut = i
            ends.append(cut)
            start, room, movable = cut, line_w, False
            used = sum(widths[start:i])
        used += width
    return ends


def write_text(pdf: FPDF, h: float, text: str) -> None:
    """``pdf.write``, or one unwrapped cell when the lines have no room for a character (fpdf2 raises)."""
    if max(map(pdf.get_string_width, set(text)), default=0.0) > pdf.w - pdf.l_margin - pdf.r_margin:
        pdf.cell(w=pdf.get_string_width(text), h=h, text=text)
    else:
        pdf.write(h=h, text=text)


def paragraph_align(pf: ldm.FossParagraphFormat) -> str:
    """fpdf2 alignment (L / C / R / J) the paragraph's lines are drawn with."""
    align = FPDF_ALIGN.get(pf.alignment, "L")
    return _RTL_ALIGN.get(align, align) if pf.bidi else align


def cell_text(cell: ldm.FossCell) -> str:
    """Flatten a cell's paragraphs to plain text.

    Paragraphs are joined with newlines so ``multi_cell`` renders each
    one on its own line (important for layout tables that use a single
    cell to hold multi-line blocks like address blocks).  Markdown link
    syntax is stripped so the ``[text](url)`` form from the readers does
    not leak into the cell.  Per-run ``w:caps`` is honoured via
    :func:`apply_caps`.
    """
    lines: list[str] = []
    for para in cell.paragraphs:
        pieces: list[str] = []
        for run in visible_runs(para):
            for chunk, _ in extract_link_segments(run.text or ""):
                pieces.append(apply_caps(chunk, run.font))
        line = shape_text("".join(pieces))  # Arabic letter forms (complex_text), joined across runs
        line = FLOW_BREAKS_RE.sub("", line)  # Word ignores page / column breaks in a cell (``story_breaks``)
        if line:
            lines.append(line)
    return "\n".join(lines)


def is_pure_page_break(para: ldm.FossParagraph) -> bool:
    """True when the paragraph contains only form-feeds and no images."""
    for item in para._children or ():
        if isinstance(item, ldm.FossShape) and item.has_image:
            return False
    visible = False
    saw_form_feed = False
    for run in visible_runs(para):
        text = run.text or ""
        for ch in text:
            if ch == "\f":
                saw_form_feed = True
            elif not ch.isspace():
                visible = True
    return saw_form_feed and not visible


def ends_with_page_break(para: ldm.FossParagraph) -> bool:
    """True when a page break is the paragraph's last character (blanks aside)."""
    return trailing_flow_break(para) == "\f"


# Breaks inside a paragraph's text (FOSS reader conventions, docx_reader/utils.py:
# ``<w:br w:type="page"/>`` -> "\f", ``type="column"`` -> "\v"; the bridge maps the
# port's ControlChar page / column break to them). Each ends its line.
FLOW_BREAKS = ("\f", "\v")
FLOW_BREAKS_RE = re.compile("([\f\v])")


def story_breaks(runs: list[ldm.FossRun], in_cell: bool) -> list[ldm.FossRun]:
    """*runs* of a paragraph outside the body flow, its page / column breaks
    resolved: they break no page there. In a header / footer or a text box
    the text after a break starts a new line (a line break); in a table cell
    the break is ignored - the text around it joins. (Interim reference:
    Aspose.Words 26.4 draws them so, for page and column breaks alike; no
    Word PDF to compare with yet.)"""
    out = []
    for run in runs:
        text = run.text or ""
        if "\f" in text or "\v" in text:
            run = run.model_copy(update={"text": FLOW_BREAKS_RE.sub("" if in_cell else "\n", text)})
        out.append(run)
    return out


def has_column_break(para: ldm.FossParagraph) -> bool:
    """True when the paragraph's text holds a column break ("\\v")."""
    return any("\v" in (run.text or "") for run in visible_runs(para))


def trailing_flow_break(para: ldm.FossParagraph) -> Optional[str]:
    """The page or column break that is the paragraph's last character (blanks
    aside), or ``None``. The paragraph renderer breaks the flow after the
    paragraph for it (see ``drop_trailing_flow_break``)."""
    text = "".join(run.text or "" for run in visible_runs(para)).rstrip(" \t")
    return text[-1] if text and text[-1] in FLOW_BREAKS else None


def drop_trailing_flow_break(runs: list[ldm.FossRun]) -> list[ldm.FossRun]:
    """*runs* without the break ``trailing_flow_break`` finds: their other
    breaks are drawn where they stand in the text."""
    for idx in range(len(runs) - 1, -1, -1):
        text = runs[idx].text or ""
        stripped = text.rstrip(" \t")
        if not stripped:
            continue
        if stripped[-1] not in FLOW_BREAKS:
            return runs
        text = stripped[:-1] + text[len(stripped):]
        return runs[:idx] + [runs[idx].model_copy(update={"text": text})] + runs[idx + 1:]
    return runs


def is_toc_style(style_identifier: int) -> bool:
    """True for the built-in Table-of-Contents entry styles TOC 1 - TOC 9
    (by style identifier, whatever the - possibly localised - style name)."""
    return FossStyleIdentifier.TOC_1 <= style_identifier <= FossStyleIdentifier.TOC_9


def get_dominant_font_size(runs: list[ldm.FossRun]) -> float:
    """Get the font size from the first run that has a non-zero size."""
    for run in runs:
        if run.font.size > 0:
            return run.font.size
    return 0.0


def get_dominant_font_name(runs: list[ldm.FossRun]) -> str:
    """Get the font name from the first run that names a font."""
    for run in runs:
        if run.font.name:
            return run.font.name
    return ""


def get_dominant_color(runs: list[ldm.FossRun]) -> Optional[Tuple[int, int, int]]:
    """Get the color from the first run that has a parseable color."""

    for run in runs:
        rgb = parse_color(run.font.color)
        if rgb:
            return rgb
    return None
