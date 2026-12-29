"""Framed paragraphs (``w:framePr``, Word's text frames).

A frame takes its paragraphs out of the text flow: consecutive paragraphs
with identical frame properties form one frame, drawn at the frame's own
position on the page of its anchor (where the paragraphs would have been
in the flow); the flow continues as if they were not there and, unless the
frame's wrap is ``none``, flows around the frame.

Values are those of :class:`ldm.FossFrameFormat` (Aspose.Words
``FrameFormat`` numbering, points; see ``docx_reader`` ``FRAME_*_MAP``).
"""

from __future__ import annotations

from typing import Optional

from fpdf import FPDF

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss.pdf_writer.linked_pictures import visible_runs
from aspose.words_foss.model.enums import FossHeightRule
from aspose.words_foss.model.wrap_type import FossWrapType
from aspose.words_foss.pdf_writer._context import PDFWriterContext
from aspose.words_foss.pdf_writer.constants import PT_TO_MM, RelativeVerticalPosition
from aspose.words_foss.pdf_writer.font import apply_run_font
from aspose.words_foss.pdf_writer.text import safe_text

# ``FrameFormat.relative_horizontal_position``: margin / page; anything else
# (``hAnchor="text"``, which the reader stores as 3) is the text column.
_REL_H_MARGIN, _REL_H_PAGE = 0, 1
# ``FrameFormat.horizontal_alignment`` / ``vertical_alignment`` (AW
# ``HorizontalAlignment`` / ``VerticalAlignment``). Without mirrored margins
# inside / outside are the left (top) / right (bottom) side, as for floating
# tables (``TableRenderer._render_floating_table``).
_ALIGN_START = (1, 4)    # left / top, inside
_ALIGN_CENTER = 2
_ALIGN_END = (3, 5)      # right / bottom, outside


def frame_of(para: object) -> Optional[ldm.FossFrameFormat]:
    """The text frame *para* is in, or ``None`` for a paragraph of the flow.

    Drop caps (also ``w:framePr``) are not frames here: they stay in the flow.
    """
    if not isinstance(para, ldm.FossParagraph):
        return None
    pf = para.paragraph_format
    ff = pf.frame_format
    if ff is None or not ff.is_frame or pf.drop_cap_position:
        return None
    return ff


def split_frames(children: list) -> tuple[list, dict[int, list[list[ldm.FossParagraph]]]]:
    """Split a story's blocks into the flow and its frames.

    Returns the flow blocks and, per flow index, the frames (each a list of
    paragraphs) anchored right before that block; frames after the last
    block are keyed by ``len(flow)``.
    """
    flow: list = []
    frames: dict[int, list[list[ldm.FossParagraph]]] = {}
    prev_ff: Optional[ldm.FossFrameFormat] = None
    for child in children:
        ff = frame_of(child)
        if ff is None:
            flow.append(child)
        elif prev_ff is not None and ff == prev_ff and frames.get(len(flow)):
            frames[len(flow)][-1].append(child)  # same properties: same frame
        else:
            frames.setdefault(len(flow), []).append([child])
        prev_ff = ff
    return flow, frames


def _content_width_mm(writer: PDFWriterContext, pdf: FPDF, paras: list[ldm.FossParagraph]) -> float:
    """Width (mm) of an auto-width frame: its widest line with the paragraph indents."""
    m = writer._measurer()
    widest = 0.0
    for para in paras:
        pf = para.paragraph_format
        lines = [0.0]
        for run in visible_runs(para):
            apply_run_font(m, run.font)
            parts = safe_text((run.text or "").replace("\r", "\n").replace("\v", "\n")).split("\n")
            lines[-1] += m.get_string_width(parts[0])
            lines.extend(m.get_string_width(p) for p in parts[1:])
        indent = max(0.0, pf.left_indent) + max(0.0, pf.right_indent)
        first = max(0.0, pf.first_line_indent)
        for i, w in enumerate(lines):
            widest = max(widest, w + (indent + (first if i == 0 else 0.0)) * PT_TO_MM)
    return widest + 2 * pdf.c_margin


def _place(area: tuple[float, float], size: float, align: int, offset: float) -> float:
    """Start of an object of *size* in *area* by alignment, else at *offset* from its start."""
    if align in _ALIGN_START:
        return area[0]
    if align == _ALIGN_CENTER:
        return (area[0] + area[1] - size) / 2
    if align in _ALIGN_END:
        return area[1] - size
    return area[0] + offset


def render_text_frame(writer: PDFWriterContext, pdf: FPDF, paras: list[ldm.FossParagraph]) -> None:
    """Draw the paragraphs of one frame at the frame's position, out of the flow.

    Width: the frame's, or (0 = auto) its widest line, at most the column.
    Height per ``height_rule``: exactly (content clipped), at least, auto.
    Horizontal: alignment or offset in the page, the margins or the column.
    Vertical: alignment or offset in the page or the margins; relative to
    the paragraph (``vAnchor="text"``), the offset from the anchor (the
    cursor). Unless the wrap is ``none``, the frame plus its distance from
    text is a wrap obstacle of the flow (``writer.wrap_obstacle``).
    """
    ff = paras[0].paragraph_format.frame_format
    w = writer
    saved_x, saved_y = pdf.get_x(), pdf.get_y()
    saved_left, saved_right = w._page_margin_left, w._page_margin_right
    saved_l_margin, saved_r_margin = pdf.l_margin, pdf.r_margin
    col = (pdf.l_margin, w._page_width - pdf.r_margin)

    if ff.relative_horizontal_position == _REL_H_PAGE:
        h_area = (0.0, w._page_width)
    elif ff.relative_horizontal_position == _REL_H_MARGIN:
        h_area = (
            getattr(w, "_page_full_margin_left", saved_left),
            w._page_width - getattr(w, "_page_full_margin_right", saved_right),
        )
    else:
        h_area = col
    if ff.width > 0:
        width = ff.width * PT_TO_MM
    else:
        width = min(_content_width_mm(w, pdf, paras), col[1] - col[0])
    x = _place(h_area, width, ff.horizontal_alignment, ff.horizontal_position * PT_TO_MM)

    # The paragraphs are laid out (and their height estimated) at the frame's width.
    pdf.set_left_margin(x)
    pdf.set_right_margin(max(0.0, w._page_width - x - width))
    w._page_margin_left, w._page_margin_right = x, max(0.0, w._page_width - x - width)
    height = ff.height * PT_TO_MM
    if ff.height_rule != FossHeightRule.EXACTLY:
        content = w._estimate_blocks_height(paras, width)
        height = content if ff.height_rule == FossHeightRule.AUTO else max(height, content)

    if ff.relative_vertical_position == RelativeVerticalPosition.PAGE:
        y = _place((0.0, w._page_height), height, ff.vertical_alignment, ff.vertical_position * PT_TO_MM)
    elif ff.relative_vertical_position == RelativeVerticalPosition.MARGIN:
        v_area = (pdf.t_margin, w._page_height - w._page_margin_bottom)
        y = _place(v_area, height, ff.vertical_alignment, ff.vertical_position * PT_TO_MM)
    else:
        # Relative to the paragraph: an offset from the anchor; Word offers
        # no alignment there.
        y = saved_y + ff.vertical_position * PT_TO_MM

    # The frame is its own story: no page breaks, no spacing / border box
    # shared with the flow's paragraphs around it.
    renderer = w._paragraph_renderer
    saved_mark, saved_prev = renderer._spacing_mark, renderer._prev_frame
    prev_auto, prev_bottom, prev_trigger = pdf.auto_page_break, pdf.b_margin, pdf.page_break_trigger
    renderer._spacing_mark = renderer._prev_frame = None
    pdf.set_auto_page_break(auto=False, margin=0)
    try:
        pdf.set_xy(x, y)
        if ff.height_rule == FossHeightRule.EXACTLY:
            with pdf.local_context(), pdf.rect_clip(x, y, width, height):  # why: Q undoes the font set inside
                for para in paras:
                    renderer.render_paragraph(pdf, para)
        else:
            for para in paras:
                renderer.render_paragraph(pdf, para)
            if ff.height_rule == FossHeightRule.AUTO:
                height = pdf.get_y() - y
            else:
                height = max(height, pdf.get_y() - y)
    finally:
        pdf.set_auto_page_break(auto=prev_auto, margin=prev_bottom)
        pdf.page_break_trigger = prev_trigger
        pdf.set_left_margin(saved_l_margin)
        pdf.set_right_margin(saved_r_margin)
        w._page_margin_left, w._page_margin_right = saved_left, saved_right
        renderer._spacing_mark, renderer._prev_frame = saved_mark, saved_prev
        pdf.set_xy(saved_x, saved_y)

    if ff.wrap_type != FossWrapType.NONE:
        h_dist = ff.horizontal_distance_from_text * PT_TO_MM
        v_dist = ff.vertical_distance_from_text * PT_TO_MM
        w.wrap_obstacle(pdf, x - h_dist, x + width + h_dist, y - v_dist, y + height + v_dist)
