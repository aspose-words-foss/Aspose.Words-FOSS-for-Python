"""Constants for the PDF writer module.

Centralises all magic numbers, regex patterns, and lookup dicts used
across the pdf_writer sub-modules.
"""


import re

from aspose.words_foss.model.enums import FossParagraphAlignment
from aspose.words_foss.foss_saving import PdfCompliance

# ---------------------------------------------------------------------------
# Page layout
# ---------------------------------------------------------------------------

A4_WIDTH_MM = 210.0
A4_HEIGHT_MM = 297.0
DEFAULT_MARGIN_MM = 20.0

# ---------------------------------------------------------------------------
# Font / text sizing
# ---------------------------------------------------------------------------

DEFAULT_FONT_NAME = "Helvetica"
DEFAULT_FONT_SIZE_PT = 11.0

# Word text font name → fpdf2 core family (case-insensitive substring match;
# symbol fonts are matched by exact name: ``font_sources.SYMBOL_FONT_CORE_FAMILY``).
FPDF_FONT_FAMILY_MAP: tuple[tuple[tuple[str, ...], str], ...] = (
    (("courier", "consolas", "menlo", "monaco", "monospace", "lucida console",
      "andale mono", "dejavu sans mono", "liberation mono"), "Courier"),
    (("times", "serif", "georgia", "cambria", "garamond", "palatino",
      "bookman", "minion", "century", "constantia", "didot",
      "liberation serif", "dejavu serif", "freeserif", "noto serif"), "Times"),
    (("helvetica", "arial", "sans", "calibri", "carlito", "verdana",
      "tahoma", "geneva", "trebuchet", "lucida sans", "segoe",
      "open sans", "roboto", "liberation sans", "dejavu sans",
      "noto sans", "freesans"), "Helvetica"),
)

# Points to mm conversion factor
PT_TO_MM = 0.352778

# x-height per 1000-em. Used to rescale a run's point size when the requested
# font is substituted with a different fpdf2 core family, so the rendered
# x-height stays visually close to the source. Most specific triggers first —
# first match wins.
#
# Sources:
#   * PostScript core 14 — XHeight from Adobe AFM files
#     (https://github.com/tecnickcom/tc-font-core14-afms).
#   * Common system fonts — measured ratios at
#     https://jkorpela.fi/x-height.html (value * 1000).
# Only fonts with a published value are listed; for unknown names the lookup
# falls through to ratio = 1.0 (no scaling).
FONT_X_HEIGHT_MAP: tuple[tuple[tuple[str, ...], int], ...] = (
    # Serif
    (("times new roman",), 448),
    (("georgia",), 481),
    (("cambria",), 466),
    (("times",), 450),
    # Monospace
    (("courier new",), 423),
    (("courier",), 426),
    # Sans-serif
    (("arial",), 519),
    (("calibri",), 466),
    (("verdana",), 545),
    (("tahoma",), 545),
    (("trebuchet",), 523),
    (("comic sans",), 532),
    (("helvetica",), 523),
)

# x-height of fpdf2's three text core families (PostScript AFM XHeight).
CORE_FAMILY_X_HEIGHT: dict[str, int] = {
    "Helvetica": 523,
    "Times": 450,
    "Courier": 426,
}

# Natural ("single") line height per em of the *requested* font, as Word
# computes it: (winAscent + winDescent [+ hhea lineGap]) / unitsPerEm. Word's
# single/multiple line spacing is this × point size (× multiple), so it must
# follow the source font even when we draw with a substituted core family.
# Keyed by the exact family name (lower case, single spaces): a family of the
# same name stem can have very different metrics ("Arial Black", "Arial
# Narrow", "Cambria Math").  Source of every value: the font's own OS/2
# (usWinAscent, usWinDescent) and hhea (lineGap) tables over head.unitsPerEm,
# e.g. Calibri (1950 + 550 + 0) / 2048, Arial (1854 + 434 + 67) / 2048;
# metric-compatible clones (Carlito, Caladea, Liberation) carry the same
# values; "helvetica" / "times" are the writer's core-font names for Arial /
# Times New Roman.
FONT_LINE_HEIGHT_MAP: dict[str, float] = {
    "calibri": 1.2207,
    "calibri light": 1.2207,
    "carlito": 1.2207,
    "cambria": 1.1719,
    "caladea": 1.1719,
    "segoe ui": 1.3301,
    "courier new": 1.1328,
    "consolas": 1.1709,
    "verdana": 1.2153,
    "tahoma": 1.2075,
    "georgia": 1.1362,
    "trebuchet ms": 1.1611,
    "dejavu sans": 1.1641,
    "arial": 1.1499,
    "helvetica": 1.1499,
    "liberation sans": 1.1499,
    "times new roman": 1.1499,
    "times": 1.1499,
    "liberation serif": 1.1499,
}

# Natural line height per em for fonts missing from FONT_LINE_HEIGHT_MAP and
# not installed: 1.2 em, the usual typographic "normal" line height (CSS 2.1
# §10.8.1 suggests 1.0-1.2 for ``line-height: normal``) - an estimate, used
# only when no metrics of the font are known.
LINE_HEIGHT_FACTOR = 1.2

# Word stores line-spacing multiples in twentieths of a line.
WORD_LINE_SPACING_DIVISOR = 12.0

# ---------------------------------------------------------------------------
# Rendering — shapes / images
# ---------------------------------------------------------------------------

DEFAULT_SHAPE_DIM_PT = 100.0
TEXTBOX_INNER_PAD_MM = 3.0
POST_IMAGE_SPACING_MM = 2.0

# ---------------------------------------------------------------------------
# Rendering — lines / borders
# ---------------------------------------------------------------------------

DEFAULT_LINE_WIDTH_MM = 0.2
MIN_LINE_WIDTH_MM = 0.1

# ---------------------------------------------------------------------------
# Rendering — run-level size/position effects
# ---------------------------------------------------------------------------

# ``w:smallCaps``: lowercase letters are drawn as capitals at this fraction
# of the run's size.  ECMA-376 (17.3.2.33) only says "smaller size"; 80 % is
# the value LibreOffice uses to match MS Word (editeng ``SMALL_CAPS_PERCENTAGE``)
# and matches Word's output (the ideal PDFs: Calibri 11 pt -> 9 pt, see
# ``font.reduced_size_ratio`` for the rounding).
SMALL_CAPS_SCALE = 0.8
# ``w:vertAlign``: super/subscript glyph size as a fraction of the run's size.
# With an installed font Word's size comes from the font itself (OS/2
# ySuperscriptYSize / ySubscriptYSize, ``font.vert_align_scale``); this is
# the value those fields have in Microsoft's core text fonts (Arial, Times New
# Roman, Calibri: 1331 / 2048), used when no font file is available.
VERT_ALIGN_SCALE = 1331 / 2048
# ``w:vertAlign`` baseline shift, a fraction of the full run size (fpdf2's
# ``sup_lift`` / ``sub_lift``).  Approximations: no specification gives
# Word's values, and Word does not use the font's OS/2 offsets (Calibri's
# ySuperscriptYOffset 976/2048 would raise 11 pt text by 5.2 pt; Word's own
# output - the ideal PDFs - raises it by 4.0 pt, 8 pt text by 2.5 pt).
SUPERSCRIPT_LIFT = 1 / 3
SUBSCRIPT_LIFT = -0.14
# Word rounds synthesized (small caps / super- and subscript) sizes to whole
# half points, the unit of ``w:sz`` (ECMA-376 17.3.2.38).
HALF_POINTS_PER_POINT = 2

# Word's "auto" text colour on a shaded background: black when the background's
# luminance (0.299 R + 0.587 G + 0.114 B) / 255 is above this threshold, else
# white.  Value and rule of Aspose.Words' ``FontColorResolver``
# (``get_auto_color_from_back_luminance``; ``DrColor.get_luminance``), the
# same rule the bridge applies through the port's ``Font.auto_color``.
AUTO_COLOR_LUMINANCE_THRESHOLD = 0.2345

# Float tolerance for layout comparisons in mm (positions / lengths computed
# from different paths that must count as equal).
EPS_MM = 0.01
# Tolerance of "does it fit" checks that must agree with fpdf2's own exact
# comparison (line breaking): it only absorbs float rounding.
FIT_EPS_MM = 1e-6

# ---------------------------------------------------------------------------
# AW enum values the LDM stores as plain ints (the model has no enum class
# for them; values as in Aspose.Words' public enums).
# ---------------------------------------------------------------------------


class ListLevelAlignment:
    """``ListLevel.alignment`` (Aspose.Words ``ListLevelAlignment``)."""

    LEFT = 0
    CENTER = 1
    RIGHT = 2


class ListTrailingCharacter:
    """``ListLevel.trailing_character`` (Aspose.Words ``ListTrailingCharacter``)."""

    TAB = 0
    SPACE = 1
    NOTHING = 2


class RelativeVerticalPosition:
    """``Shape.relative_vertical_position`` (Aspose.Words ``RelativeVerticalPosition``)."""

    MARGIN = 0
    PAGE = 1
    PARAGRAPH = 2
    LINE = 3

# Ascender / descender (per 1000 em) of fpdf2's text core families, from the
# PostScript core 14 AFM files (Ascender / -Descender), used to place text
# boxes (highlight) when no font file gives the font's own metrics.
CORE_FAMILY_ASCENT_DESCENT: dict[str, tuple[int, int]] = {
    "Helvetica": (718, 207),
    "Times": (683, 217),
    "Courier": (629, 157),
}

# fpdf2 places a text line's baseline at ``y + 0.5 * h + FPDF_BASELINE_FONT_RATIO
# * font_size`` inside a cell of height *h* (``FPDF._render_styled_text_line``).
FPDF_BASELINE_FONT_RATIO = 0.3

# Word's baseline in a line of "exactly" spacing (``w:lineRule="exact"``) lies
# at this fraction of the line height below the line top, whatever the font
# and its size: the fixed line is split 4:1 above / below the baseline (text
# taller than that is clipped).  Measured in Word's output (ideal PDFs:
# TestPrivateFile header, Calibri 12 pt in 13 pt, 10 pt in 10 pt, 9 pt in
# 11 pt lines: baselines 10.4 / 8.0 / 8.8 pt below the line tops); LibreOffice
# lays out fixed line spacing the same way (``SwTextFormatter::CalcRealHeight``:
# ascent = 4/5 of the fixed height).
EXACT_LINE_BASELINE_RATIO = 0.8

# ---------------------------------------------------------------------------
# Rendering — horizontal rules / hyperlinks
# ---------------------------------------------------------------------------

HORIZONTAL_RULE_RGB = (170, 170, 170)
BOTTOM_BORDER_SLOT = 0
HORIZONTAL_RULE_MIN_WIDTH_PT = 1.5
HORIZONTAL_RULE_CHARS = "-_* "
HYPERLINK_TEXT_RGB = (0, 0, 238)

# ---------------------------------------------------------------------------
# Rendering — lists / indentation
# ---------------------------------------------------------------------------

LIST_INDENT_PER_LEVEL_MM = 5.0

# ---------------------------------------------------------------------------
# Rendering — tables
# ---------------------------------------------------------------------------

DEFAULT_CELL_PAD_LEFT_MM = 1.0
DEFAULT_CELL_PAD_TOP_MM = 0.5

# ---------------------------------------------------------------------------
# Header / footer
# ---------------------------------------------------------------------------

MIN_HEADER_FOOTER_Y_MM = 5.0

# ---------------------------------------------------------------------------
# Regex patterns
# ---------------------------------------------------------------------------

# Parse color strings like "Color [A=255, R=0, G=125, B=164]"
COLOR_RE = re.compile(
    r"Color\s*\[\s*A\s*=\s*(\d+)\s*,\s*R\s*=\s*(\d+)\s*,\s*G\s*=\s*(\d+)\s*,\s*B\s*=\s*(\d+)\s*\]"
)

# Hex color strings like "#007DA4" or "007DA4"
HEX_COLOR_RE = re.compile(r"^#?([0-9A-Fa-f]{6})$")

# Inline Markdown link syntax: "[display](url)"
INLINE_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

# ---------------------------------------------------------------------------
# Lookup dicts
# ---------------------------------------------------------------------------

# Map PdfCompliance values to PDF version strings understood by fpdf2.
COMPLIANCE_TO_VERSION: dict[str, str] = {
    PdfCompliance.PDF17: "1.7",
    PdfCompliance.PDF20: "2.0",
    PdfCompliance.PDF_A1A: "1.4",
    PdfCompliance.PDF_A1B: "1.4",
    PdfCompliance.PDF_A2A: "1.7",
    PdfCompliance.PDF_A2U: "1.7",
    PdfCompliance.PDF_A3A: "1.7",
    PdfCompliance.PDF_A3U: "1.7",
    PdfCompliance.PDF_A4: "2.0",
    PdfCompliance.PDF_A4F: "2.0",
    PdfCompliance.PDF_A4_UA_2: "2.0",
    PdfCompliance.PDF_UA1: "1.7",
    PdfCompliance.PDF_UA2: "2.0",
}

# fpdf2 alignment mapping (keyed by ParagraphAlignment values)
FPDF_ALIGN = {
    FossParagraphAlignment.LEFT: "L",
    FossParagraphAlignment.CENTER: "C",
    FossParagraphAlignment.RIGHT: "R",
    FossParagraphAlignment.JUSTIFY: "J",
}
