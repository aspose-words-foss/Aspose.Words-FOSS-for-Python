"""Paragraph shading and borders (Word's paragraph "frame").

Word fills the paragraph box - left indent to right indent, top of the first
line to bottom of the last one, widened on each bordered side by that
border's ``distance_from_text`` - with the paragraph shading, and strokes the
borders just outside that box.  Consecutive paragraphs with identical
borders, shading and indents form one box: the bottom border of the upper one
and the top border of the lower one are dropped (the "between" border, if
any, is drawn at the joint instead).

The box is only known once the paragraph is laid out, but the fill must lie
*under* the text, so its operators are spliced into the page content stream
at the offset where the paragraph started.  Everything is emitted as
self-contained ``q ... Q`` blocks so fpdf's tracked colour / line-width
state is never disturbed.
"""

from dataclasses import dataclass
from typing import Optional

from fpdf import FPDF

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss.model.enums import FossLineStyle
from aspose.words_foss.pdf_writer.color import parse_color
from aspose.words_foss.pdf_writer.constants import AUTO_COLOR_LUMINANCE_THRESHOLD, EPS_MM, PT_TO_MM

# Slots of ``FossParagraphFormat.borders`` (BorderType order, as for tables).
_BOTTOM, _LEFT, _RIGHT, _TOP, _BETWEEN = 0, 1, 2, 3, 4
# Word draws a border with a zero width as its thinnest line: the smallest
# border width, w:sz="2" in eighths of a point (ECMA-376 Part 1, the w:sz
# attribute of paragraph / table borders, ST_EighthPointMeasure: 2 .. 96 for
# line borders).
_MIN_BORDER_PT = 0.25
# Decimal places of the box edges (mm) compared when joining frames: equal up
# to float noise of the indent arithmetic.
_EDGE_DECIMALS = 2


def _border(pf: ldm.FossParagraphFormat, slot: int) -> Optional[ldm.FossBorder]:
    if slot >= len(pf.borders):
        return None
    b = pf.borders[slot]
    return b if b.line_style != FossLineStyle.NONE else None


def _width_pt(b: ldm.FossBorder) -> float:
    return max(b.line_width, _MIN_BORDER_PT)


def _extent_mm(b: Optional[ldm.FossBorder]) -> float:
    """Room a border takes outside the text: its spacing plus its line width."""
    return (b.distance_from_text + _width_pt(b)) * PT_TO_MM if b else 0.0


def _contents(pdf: FPDF, page: int):
    return pdf.pages[page].contents


def _splice(pdf: FPDF, page: int, offset: int, ops: bytes) -> None:
    contents = _contents(pdf, page)
    pdf.pages[page].contents = contents[:offset] + ops + contents[offset:]


@dataclass
class FrameRecord:
    """What the next paragraph needs to join this paragraph's box."""

    pdf_id: int
    key: tuple
    page: int
    end_y: float          # cursor after the paragraph (space after included)
    fill_bottom: float    # bottom edge of the shaded box
    bottom_line: Optional[tuple[int, bytes]]  # (offset, ops) of the bottom border


class ParagraphFrame:
    """Box of one decorated paragraph, filled in while it is laid out."""

    def __init__(self, pdf: FPDF, pf: ldm.FossParagraphFormat, x_l: float, x_r: float,
                 key: tuple, joined: Optional[FrameRecord]) -> None:
        self.pf = pf
        self.x_l, self.x_r = x_l, x_r
        self.key = key
        self.joined = joined
        self.page0 = pdf.page
        self.offset0 = len(_contents(pdf, pdf.page))
        self.top: Optional[tuple[int, float]] = None     # (page, y) of the first line
        self.bottom: Optional[tuple[int, float]] = None  # (page, y) below the last line

    @staticmethod
    def open(pdf: FPDF, pf: ldm.FossParagraphFormat, margin_l: float, margin_r_x: float,
             prev: Optional[FrameRecord], may_join: bool) -> Optional["ParagraphFrame"]:
        """Start a frame for *pf*, or return ``None`` when it has no shading/borders."""
        bg = parse_color(pf.shading.background_pattern_color)
        sides = [_border(pf, s) for s in (_BOTTOM, _LEFT, _RIGHT, _TOP, _BETWEEN)]
        if bg is None and not any(sides):
            return None
        # A hanging first line sticks out of the box's left edge otherwise.
        x_l = margin_l + min(pf.left_indent, pf.left_indent + pf.first_line_indent) * PT_TO_MM
        x_r = margin_r_x - pf.right_indent * PT_TO_MM
        key = (bg, round(x_l, _EDGE_DECIMALS), round(x_r, _EDGE_DECIMALS),
               tuple(b.model_dump_json() if b else None for b in sides))
        joined = None
        if (may_join and prev is not None and prev.pdf_id == id(pdf) and prev.key == key
                and prev.page == pdf.page and abs(prev.end_y - pdf.get_y()) < EPS_MM):
            joined = prev
        return ParagraphFrame(pdf, pf, x_l, x_r, key, joined)

    def top_extent_mm(self) -> float:
        """Room to leave above the first line for the top border."""
        return 0.0 if self.joined else _extent_mm(_border(self.pf, _TOP))

    def bottom_extent_mm(self) -> float:
        """Room to leave below the last line for the bottom border."""
        return _extent_mm(_border(self.pf, _BOTTOM))

    def close(self, pdf: FPDF) -> Optional[FrameRecord]:
        """Draw the fill under the paragraph and the borders around it."""
        if self.top is None:
            return None
        top_page, top_y = self.top
        bot_page, bot_y = self.bottom or (pdf.page, pdf.get_y())
        if bot_page < top_page or (bot_page == top_page and bot_y <= top_y):
            return None
        pf = self.pf
        top, bottom = _border(pf, _TOP), _border(pf, _BOTTOM)
        left, right = _border(pf, _LEFT), _border(pf, _RIGHT)
        offset0 = self.offset0
        if self.joined is not None:
            top = None
            offset0 -= self._retract(pdf, self.joined)
        fill_x0 = self.x_l - (left.distance_from_text * PT_TO_MM if left else 0.0)
        fill_x1 = self.x_r + (right.distance_from_text * PT_TO_MM if right else 0.0)
        if self.joined is not None:
            fill_y0 = self.joined.fill_bottom
        else:
            fill_y0 = top_y - (top.distance_from_text * PT_TO_MM if top else 0.0)
        fill_y1 = bot_y + (bottom.distance_from_text * PT_TO_MM if bottom else 0.0)
        bg = parse_color(pf.shading.background_pattern_color)

        bottom_line = None
        for page in range(top_page, bot_page + 1):
            y0 = fill_y0 if page == top_page else pdf.t_margin
            y1 = fill_y1 if page == bot_page else pdf.h - pdf.b_margin
            under = []
            if bg is not None:
                under.append(_fill_ops(pdf, page, bg, fill_x0, y0, fill_x1, y1))
            if under:
                # Earlier pages were started before this paragraph: splice at the top.
                _splice(pdf, page, offset0 if page == self.page0 else 0, b"".join(under))
            over = []
            # Horizontal lines reach over the vertical ones so the corners close.
            lx = fill_x0 - (_width_pt(left) * PT_TO_MM if left else 0.0)
            rx = fill_x1 + (_width_pt(right) * PT_TO_MM if right else 0.0)
            if left:
                over.append(_line_ops(pdf, page, left, fill_x0 - _width_pt(left) * PT_TO_MM / 2, y0,
                                      fill_x0 - _width_pt(left) * PT_TO_MM / 2, y1))
            if right:
                over.append(_line_ops(pdf, page, right, fill_x1 + _width_pt(right) * PT_TO_MM / 2, y0,
                                      fill_x1 + _width_pt(right) * PT_TO_MM / 2, y1))
            if page == top_page and top:
                y = y0 - _width_pt(top) * PT_TO_MM / 2
                over.append(_line_ops(pdf, page, top, lx, y, rx, y))
            if page == top_page and self.joined is not None and _border(pf, _BETWEEN):
                between = _border(pf, _BETWEEN)
                over.append(_line_ops(pdf, page, between, lx, y0, rx, y0))
            if over:
                _splice(pdf, page, len(_contents(pdf, page)), b"".join(over))
            if page == bot_page and bottom:
                y = y1 + _width_pt(bottom) * PT_TO_MM / 2
                ops = _line_ops(pdf, page, bottom, lx, y, rx, y)
                bottom_line = (len(_contents(pdf, page)), ops)
                _splice(pdf, page, bottom_line[0], ops)
        return FrameRecord(id(pdf), self.key, bot_page, pdf.get_y(), fill_y1, bottom_line)

    def _retract(self, pdf: FPDF, prev: FrameRecord) -> int:
        """Remove the previous paragraph's bottom border (now inside the joined box).

        Returns how many bytes were removed before this frame's splice offset.
        """
        if prev.bottom_line is None:
            return 0
        offset, ops = prev.bottom_line
        contents = _contents(pdf, prev.page)
        if bytes(contents[offset:offset + len(ops)]) != ops:
            return 0  # stream changed under us (e.g. a dry-run rewind): leave it alone
        pdf.pages[prev.page].contents = contents[:offset] + contents[offset + len(ops):]
        return len(ops) if prev.page == self.page0 and offset < self.offset0 else 0


def auto_color_is_white(bg: tuple[int, int, int]) -> bool:
    """Word shows "auto" text white on background *bg* (rule and threshold of
    Aspose.Words' ``FontColorResolver``, see ``AUTO_COLOR_LUMINANCE_THRESHOLD``)."""
    luminance = (0.299 * bg[0] + 0.587 * bg[1] + 0.114 * bg[2]) / 255
    return luminance <= AUTO_COLOR_LUMINANCE_THRESHOLD


def contrast_runs(pf: ldm.FossParagraphFormat, runs: list[ldm.FossRun]) -> list[ldm.FossRun]:
    """Word draws "auto"-coloured text white on dark shading: the run's own
    shading, else the paragraph's (the nearest visible background).

    Returns copies of such runs with an explicit white colour (other runs as is).
    """
    para_bg = parse_color(pf.shading.background_pattern_color)
    out = []
    for run in runs:
        if parse_color(run.font.color) is None:
            bg = parse_color(run.font.shading.background_pattern_color) or para_bg
            if bg is not None and auto_color_is_white(bg):
                font = run.font.model_copy(update={"color": _WHITE})
                run = run.model_copy(update={"font": font})
        out.append(run)
    return out


_WHITE = "Color [A=255, R=255, G=255, B=255]"


def _rgb_ops(rgb: tuple[int, int, int], op: str) -> str:
    return " ".join(f"{c / 255:.3f}" for c in rgb) + f" {op}"


def _fill_ops(pdf: FPDF, page: int, rgb, x0: float, y0: float, x1: float, y1: float) -> bytes:
    k = pdf.k
    page_h = pdf.pages[page].dimensions()[1]
    return (f"q {_rgb_ops(rgb, 'rg')} {x0 * k:.2f} {page_h - y1 * k:.2f} "
            f"{(x1 - x0) * k:.2f} {(y1 - y0) * k:.2f} re f Q\n").encode("latin-1")


def _line_ops(pdf: FPDF, page: int, b: ldm.FossBorder,
              x0: float, y0: float, x1: float, y1: float) -> bytes:
    k = pdf.k
    page_h = pdf.pages[page].dimensions()[1]
    rgb = parse_color(b.color) or (0, 0, 0)  # "auto" border colour is black
    return (f"q {_rgb_ops(rgb, 'RG')} {_width_pt(b):.2f} w 0 J "
            f"{x0 * k:.2f} {page_h - y0 * k:.2f} m {x1 * k:.2f} {page_h - y1 * k:.2f} l S Q\n"
            ).encode("latin-1")
