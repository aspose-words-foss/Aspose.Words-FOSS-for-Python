"""Table rendering for the PDF writer."""


from bisect import bisect_right
from contextlib import contextmanager
from dataclasses import dataclass, replace
from itertools import accumulate
from typing import Optional

from fpdf import FPDF
from fpdf.errors import FPDFException

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss._visible_runs import cell_blocks
from aspose.words_foss._visible_runs import visible_runs as text_runs
from aspose.words_foss.model.enums import FossLineSpacingRule, FossLineStyle, FossParagraphAlignment
from aspose.words_foss.model.enums.table import FossCellVerticalAlignment, FossPreferredWidthType
from aspose.words_foss.pdf_writer.color import parse_color, set_text_color
from aspose.words_foss.pdf_writer.constants import (
    A4_HEIGHT_MM,
    DEFAULT_CELL_PAD_LEFT_MM,
    DEFAULT_FONT_SIZE_PT,
    MIN_LINE_WIDTH_MM,
    PT_TO_MM,
    WORD_LINE_SPACING_DIVISOR,
)
from aspose.words_foss.pdf_writer.font import (
    apply_run_font,
    natural_line_height_mm,
    reset_font,
    run_text_font_name,
)
from aspose.words_foss.pdf_writer.font_sources import real_fonts_available
from aspose.words_foss.pdf_writer._context import PDFWriterContext
from aspose.words_foss.pdf_writer.linked_pictures import visible_runs
from aspose.words_foss.pdf_writer.paragraph_renderer import paragraph_gap_pt
from aspose.words_foss.pdf_writer.complex_text import needs_bidi
from aspose.words_foss.pdf_writer.pdf_fonts import bidi_lines, set_line_box, shared_baseline
from aspose.words_foss.pdf_writer.text import (
    cell_text,
    get_dominant_font_name,
    get_dominant_font_size,
    paragraph_align,
    safe_text,
    story_breaks,
)

# Border slot indices in the LDM `borders` list, matching the canonical
# BorderType layout shared with the DOCX writer:
#   0=Bottom, 1=Left, 2=Right, 3=Top, 4=insideH, 5=insideV
_B_BOTTOM, _B_LEFT, _B_RIGHT, _B_TOP = 0, 1, 2, 3
_B_INSIDE_H, _B_INSIDE_V = 4, 5

TWIPS_PER_PT = 20  # OOXML twentieths of a point (ST_TwipsMeasure)

# Tolerance (mm) for comparing computed lengths: float rounding only.
_EPS_MM = 0.01


# CellFormat.orientation values that require rotated text rendering.
# 1=btLr (bottom-to-top), 2=tbRl (top-to-bottom), 3=lrTbV, 4=tbRlV, 5=tbLrV
_VERTICAL_ORIENTATIONS = {1, 2, 3, 4, 5}

# ``Table.text_wrapping`` of a floating table (AW ``TextWrapping.Around``; the
# readers set it for ``w:tblpPr`` / sprmTPc).
_TEXT_WRAPPING_AROUND = 1


def _has_image(para: ldm.FossParagraph) -> bool:
    """Whether *para* holds a picture (drawn by the paragraph renderer, not as cell text)."""
    return any(isinstance(item, ldm.FossShape) and item.has_image for item in para._children)


def _is_text_paragraph(item) -> bool:
    """A cell paragraph drawn as cell text (not a nested table, not a paragraph with images)."""
    return isinstance(item, ldm.FossParagraph) and not _has_image(item)


def _look(font: ldm.FossFont) -> tuple:
    """What ``apply_run_font`` draws *font* with."""
    return (run_text_font_name(font), font.size, bool(font.bold), bool(font.italic), bool(font.underline),
            parse_color(font.color) or (0, 0, 0))


@dataclass(frozen=True)
class _RunText:
    """The text of a cell paragraph drawn run by run: its lines *start* to *stop*."""

    runs: list[ldm.FossRun]
    pf: ldm.FossParagraphFormat
    start: int = 0
    stop: Optional[int] = None


def is_floating(table: ldm.FossTable) -> bool:
    """Whether *table* floats (``w:tblpPr``): out of the text flow."""
    return table.text_wrapping == _TEXT_WRAPPING_AROUND and bool(table._tblp_pr_attrs)


# Maps orientation enum to clockwise rotation degrees for fpdf2.
_ORIENTATION_TO_ANGLE: dict[int, float] = {
    1: 90.0,    # btLr: text reads bottom-to-top
    2: -90.0,   # tbRl: text reads top-to-bottom
    3: 90.0,    # lrTbV
    4: -90.0,   # tbRlV
    5: 90.0,    # tbLrV
}


class TableRenderer:
    """Renders LDM tables into PDF."""

    def __init__(self, writer: PDFWriterContext) -> None:
        self._writer = writer
        # How many tables deep the table being laid out is nested in cells
        # (0: a table of the body / a header / a text box).
        self._nest_depth = 0

    def render_table(self, pdf: FPDF, table: ldm.FossTable) -> None:
        """Render a complete table."""
        if not table.rows:
            return

        w = self._writer

        # A floating table (``w:tblpPr``) is out of the text flow: drawn at
        # its own position, text wrapping around it.
        if is_floating(table):
            self._render_floating_table(pdf, table)
            return

        num_cols = max(len(row.cells) for row in table.rows)
        if num_cols == 0:
            return

        grid = self._border_grid(table, num_cols)
        column_w = w._page_width - w._page_margin_left - w._page_margin_right
        usable_w, offset = self._grid_area(table, grid, column_w)
        row_widths, on_grid = self._row_widths(
            pdf, table, num_cols, usable_w, self._percent_grid_width(table, grid, column_w),
        )

        # Table horizontal position: the cell grid's left edge.
        # why: not the cursor's x, which a paragraph may leave at its indent or its right end
        table_x = w._page_margin_left + offset
        free_space = usable_w - _grid_width(row_widths)
        if free_space > 0:
            if table.alignment == FossParagraphAlignment.CENTER:
                table_x += free_space / 2
            elif table.alignment == FossParagraphAlignment.RIGHT:
                table_x += free_space

        if self._cell_spacing_mm(table) > 0:
            self._render_spaced_rows(pdf, table, row_widths, on_grid, table_x)
            return

        # No space above or below the table: Word adds none, and the table's
        # top/bottom "padding" is its default cell margin (``tblCellMar``),
        # already inside each cell's ``top_padding`` / ``bottom_padding``.
        # Word does reserve the horizontal borders' width: a border line is
        # centred on its row edge, half of it on either side (the outer halves
        # of the table's top and bottom borders included), so a row is its
        # content plus half the borders above and below it. ECMA-376 does not
        # describe the layout; measured in Word's output (ideal AllStyles2003,
        # e.g. "Table Simple 1": 1.5 pt + 0.75 pt lines).
        hlines = grid.hline_extents()
        pdf.set_xy(pdf.get_x(), pdf.get_y() + hlines[0] / 2)

        for row_idx, row in enumerate(table.rows):
            col_widths = row_widths[row_idx]
            border_above = hlines[row_idx] / 2
            border_below = hlines[row_idx + 1] / 2
            row_height = (
                self._compute_row_height(pdf, row, col_widths, len(col_widths))
                + border_above + border_below
            )
            cells = row.cells[:num_cols]
            row_y = pdf.get_y()
            # The text blocks of each cell still to draw (None: all of it).
            parts: Optional[list[list]] = None

            first_on_page = row_idx == 0
            while self._needs_break(pdf, row_y + row_height):
                # A row that does not fit breaks between the lines of its
                # cells when it may (Word: no "cantSplit", not a repeated
                # header row): the lines that fit stay in this column, the
                # rest of every cell continues in the next one (ideal
                # AllStyles2003 p. 6: "Table Medium" ends a column, "Grid
                # 1 2" of the same row starts the next). Otherwise the whole
                # row moves.
                bottom = getattr(w, "_page_height", A4_HEIGHT_MM) - w._page_margin_bottom
                split = self._split_row(
                    pdf, row, col_widths, parts, bottom - row_y - border_above - border_below,
                )
                if split is not None:
                    head, parts = split
                    head_h = border_above + self._parts_height(pdf, cells, col_widths, head) + border_below
                    self._draw_row(
                        pdf, grid, cells, row_idx, table_x, row_y, col_widths, head_h,
                        first_on_page, border_above, border_below, head,
                    )
                # Next column of a multi-column section, else a new page;
                # the table keeps its offset from the (new) left margin.
                left_before = pdf.l_margin
                w.break_flow(pdf)
                table_x += pdf.l_margin - left_before
                row_y = pdf.get_y()
                first_on_page = True
                if split is None:
                    break
                row_height = border_above + self._parts_height(pdf, cells, col_widths, parts) + border_below

            self._draw_row(
                pdf, grid, cells, row_idx, table_x, row_y, col_widths, row_height,
                first_on_page, border_above, border_below, parts,
            )

            # Move to next row
            pdf.set_xy(table_x, row_y + row_height)

        pdf.set_xy(pdf.l_margin, pdf.get_y() + hlines[-1] / 2)

    def _draw_row(
        self, pdf: FPDF, grid: "_BorderGrid", cells: list, r: int, table_x: float,
        row_y: float, col_widths: list[float], height: float, first_on_page: bool,
        border_above: float, border_below: float, parts: Optional[list[list]] = None,
    ) -> None:
        """Draw row *r* (or the part of it in one column, its cells' text
        blocks *parts*) *height* mm high at *row_y*.

        All backgrounds of the row, then its borders, then the text: a
        cell's background must not paint over its neighbour's border.
        Each cell starts where the previous one of its row ends."""
        xs = [table_x + sum(col_widths[:i]) for i in range(len(cells))]
        for i, cell in enumerate(cells):
            self._fill_cell(pdf, grid, cell, r, i, xs[i], row_y, col_widths[i], height)
        for i in range(len(cells)):
            self._draw_cell_borders(
                pdf, grid, cells[i], r, i, xs[i], row_y, col_widths[i], height,
                first_on_page,
            )
        for i, cell in enumerate(cells):
            pad_top = cell.cell_format.top_padding * PT_TO_MM + border_above
            pad_bottom = cell.cell_format.bottom_padding * PT_TO_MM + border_below
            self._draw_cell_content(
                pdf, cell, xs[i], row_y, col_widths[i], height, pad_top,
                None if parts is None else parts[i], pad_bottom,
            )

    def _split_row(
        self, pdf: FPDF, row: ldm.FossRow, col_widths: list[float],
        parts: Optional[list[list]], room: float,
    ) -> Optional[tuple[list[list], list[list]]]:
        """Split a row (the cells' text blocks still to draw, *parts*;
        None: all) between lines so that its first part fits *room* mm (the
        row without its border lines): per cell, the blocks of that part and
        of the rest. None when the row cannot break - "cantSplit", a header
        row, rotated / unwrapped text, a specified row height that does not
        fit - or when nothing (or everything) of it fits."""
        rf = row.row_format
        cells = row.cells[:len(col_widths)]
        if not rf.allow_break_across_pages or rf.heading_format:
            return None
        if any(c.cell_format.orientation in _VERTICAL_ORIENTATIONS or not c.cell_format.wrap_text
               for c in cells):
            return None
        if parts is None and rf.height * PT_TO_MM > room + _EPS_MM:
            # The row's specified height does not break: a row whose height
            # does not fit moves as a whole (ideal TestPrivateFile.docx p. 4:
            # an "at least 79 pt" row with room for one line goes to p. 5).
            return None
        heads, tails = [], []
        for i, cell in enumerate(cells):
            cf = cell.cell_format
            blocks = self._cell_text_blocks(cell) if parts is None else parts[i]
            pads_v = (cf.top_padding + cf.bottom_padding) * PT_TO_MM
            split = self._split_cell_blocks(pdf, cell, blocks, col_widths[i], room - pads_v)
            if split is None:
                return None
            heads.append(split[0])
            tails.append(split[1])
        if not any(heads) or not any(tails):
            return None
        return heads, tails

    def _parts_height(
        self, pdf: FPDF, cells: list, col_widths: list[float], parts: list[list],
    ) -> float:
        """Height (mm) of a row part: its tallest cell, the cell's text
        blocks *parts* between its top and bottom margins."""
        return max(
            (cell.cell_format.top_padding + cell.cell_format.bottom_padding) * PT_TO_MM
            + self._blocks_height(pdf, cell, blocks, col_widths[i])
            for i, (cell, blocks) in enumerate(zip(cells, parts))
        )

    def table_height_mm(self, pdf: FPDF, table: ldm.FossTable, usable_w: float) -> float:
        """Height (mm) ``render_table`` gives *table* in a column *usable_w* mm
        wide, without page breaks (the same row heights and border lines)."""
        if not table.rows:
            return 0.0
        num_cols = max(len(row.cells) for row in table.rows)
        if num_cols == 0:
            return 0.0
        grid = self._border_grid(table, num_cols)
        percent_w = self._percent_grid_width(table, grid, usable_w)
        usable_w = self._grid_area(table, grid, usable_w)[0]
        row_widths, on_grid = self._row_widths(pdf, table, num_cols, usable_w, percent_w)
        if self._cell_spacing_mm(table) > 0:
            # As _render_spaced_rows: the band above the first row and below
            # the last, the box lines + spacing between the rows.
            g = _SpacedGeometry(self, table, row_widths, on_grid, 0.0)
            total = g.top_band() + g.bottom_band()
            for r, row in enumerate(table.rows):
                xs, widths = g.columns(r)
                total += self._compute_row_height(pdf, row, widths, len(widths))
                if r:
                    total += g.row_gap(r)
            return total
        hlines = grid.hline_extents()
        return sum(
            self._compute_row_height(pdf, row, widths, len(widths))
            for row, widths in zip(table.rows, row_widths)
        ) + sum(hlines)

    def _grid_overhang(self, table: ldm.FossTable, grid: "_BorderGrid") -> tuple[float, float]:
        """How far (mm) the cell grid reaches out of the table's own box on
        the left / right (negative: it stays inside).

        Word's rule, as the port's table layout has it
        (``tablelayout.extensions.get_container_width_delta_impl``): in Word
        2013+ layout the table's box is its outer border edges - the cell
        grid (border centres) is half the outer borders inside it; in older
        layouts the box is the first / last cell's text area - the grid
        reaches out by the cell margin (at least half the border), so the
        first column's text lines up with the margin and the borders stand
        out into it. The outer border is the first row's edge cell's side or
        the table's own (``w:tblBorders``), the wider: Word keeps the place of
        a table border a conditional format removes from the edge cell (ideal
        AllStyles2013 "Grid Table 7 Colorful": header row without side lines,
        grid still 0.25 pt inside). Checked against Word's output: ideal
        AllStyles2013 (2013+, 0.5 pt borders: outer edge on the margin),
        AllStyles2003 / two_columns (older: first cell text on the margin,
        5.4 / 2 pt cell margin). A table nested in a cell keeps its outer
        borders inside the cell's text area in every layout (the port's
        ``get_container_width_delta_impl``, ``table.is_nested``: "outer part
        of the nested table borders do not overlap the container cell
        margins/borders"; Aspose.Words 26.4, Word 2003 and 2013 layout: the
        nested grid 0.25 pt inside the cell's 5.4 pt margin).
        """
        if not grid.sides or not grid.sides[0]:
            return 0.0, 0.0
        n = len(grid.sides[0])
        layer = self._table_border_layer(table)

        def outer(side: int, cell_side: Optional[ldm.FossBorder]) -> float:
            own = layer[side] if side < len(layer) and self._border_is_visible(layer[side]) else None
            return _extent_mm(_wider(own, cell_side)) / 2

        half_l = outer(_B_LEFT, grid.v(0, 0))
        half_r = outer(_B_RIGHT, grid.v(0, n))
        if self._nest_depth or self._writer._paragraph_renderer.compat().is_word_2013_or_later_compatible:
            return -half_l, -half_r
        cells = table.rows[0].cells
        pad_l = self._pad_left_mm(cells[0].cell_format)
        pad_r = self._pad_right_mm(cells[n - 1].cell_format, self._pad_left_mm(cells[n - 1].cell_format))
        return max(half_l, pad_l), max(half_r, pad_r)

    def _grid_area(self, table: ldm.FossTable, grid: "_BorderGrid", column_w: float) -> tuple[float, float]:
        """Width (mm) available to the cell grid of *table* in a text column
        *column_w* mm wide, and the grid's left edge from the column's left
        edge (mm) for a left-aligned table; a centred / right-aligned table
        places its grid in that width. The table's box starts at the indent
        (``tblInd``; Word ignores it unless the table is left-aligned) and
        the grid reaches out of the box by ``_grid_overhang``.
        """
        over_l, over_r = self._grid_overhang(table, grid)
        aligned = table.alignment in (FossParagraphAlignment.CENTER, FossParagraphAlignment.RIGHT)
        indent = 0.0 if aligned else table.left_indent * PT_TO_MM
        return column_w - indent + over_l + over_r, indent - over_l

    def _percent_grid_width(
        self, table: ldm.FossTable, grid: "_BorderGrid", column_w: float
    ) -> Optional[float]:
        """Width (mm) of the cell grid of a table whose preferred width
        (``w:tblW``) is a percentage, in a text column *column_w* mm wide;
        None for any other table.

        Word's rule, as the port's table layout has it
        (``tablelayout.extensions.get_max_allowed_width_resolve_tblw_pct``):
        the percentage is of the width the grid may take in its container -
        the column plus the grid's overhang (``_grid_overhang``: in older
        layouts the cell margins reach into the page margins, in Word 2013+
        layout the outer borders stay inside) - and the table indent is not
        deducted (WORDSNET-19625: it only moves the table). Checked against
        Aspose.Words 26.4 (470.3 pt column, 5.4 pt cell margins, 0.5 pt
        borders): 100 % = 481.1 pt (older layouts) / 469.8 pt (2013+), 50 %
        half of that, also with a 36 pt indent.
        """
        pw = table.preferred_width
        if pw.type != FossPreferredWidthType.PERCENT or pw.value <= 0:
            return None
        over_l, over_r = self._grid_overhang(table, grid)
        return (column_w + over_l + over_r) * pw.value / 100.0

    def _needs_break(self, pdf: FPDF, bottom: float) -> bool:
        """Whether content reaching *bottom* (mm) overflows the page (never
        while rendering a header / footer: avoids recursing into the footer
        callback; nor in a text box, its own story drawn with auto page break
        off: it breaks no page)."""
        w = self._writer
        if getattr(pdf, "_in_header_render", False) or getattr(pdf, "_in_footer_render", False):
            return False
        if not pdf.auto_page_break:
            return False
        return bottom > getattr(w, "_page_height", A4_HEIGHT_MM) - w._page_margin_bottom

    def _draw_cell_content(
        self, pdf: FPDF, cell: ldm.FossCell, cell_x: float, row_y: float,
        cw: float, row_height: float, pad_top: float, blocks: Optional[list] = None,
        pad_bottom: Optional[float] = None,
    ) -> None:
        """Draw the cell text in the cell box (*cell_x*, *row_y*, *cw*,
        *row_height*), between *pad_top* mm below the box top and
        *pad_bottom* mm above its bottom (default: the cell's bottom margin);
        only the text *blocks* given (a part of a row split between columns).
        Nested tables among the blocks are drawn by the table layout itself
        (``_draw_nested_table``)."""
        w = self._writer
        cf = cell.cell_format
        if pad_bottom is None:
            pad_bottom = cf.bottom_padding * PT_TO_MM
        pad_left = (
            cf.left_padding * PT_TO_MM if cf.left_padding else DEFAULT_CELL_PAD_LEFT_MM
        )

        # Render cell text
        text = safe_text(cell_text(cell))
        if blocks is None:
            blocks = self._cell_text_blocks(cell)
        # Single-line cell() paths: the first paragraph's alignment
        # (a one-line justified paragraph is just left-aligned).
        first_align = next((b[1] for b in blocks if isinstance(b, tuple) and b[0]), "L")
        first_align = "L" if first_align == "J" else first_align
        segments = self._one_line_segments(pdf, cell)
        line_h = self._one_line_h(cell, segments)

        with w._tag(pdf, "/TD"):
            first_font = self._get_cell_first_font(cell)
            if first_font:
                apply_run_font(pdf, first_font)
            else:
                reset_font(pdf)

            if cf.orientation in _VERTICAL_ORIENTATIONS:
                self._render_rotated_cell(
                    pdf, text, cell_x, row_y, cw, row_height,
                    pad_left, pad_top, line_h, cf.orientation, segments,
                )
            elif not cf.wrap_text:
                with pdf.local_context(), pdf.rect_clip(cell_x, row_y, cw, row_height):  # why: Q undoes the font set inside
                    pdf.set_xy(cell_x + pad_left, row_y + pad_top)
                    if segments:
                        free = cw - 2 * pad_left - sum(s[2] for s in segments)
                        shift = {"C": free / 2, "R": free}.get(first_align, 0.0)
                        w._run_renderer.draw_cell_segments(pdf, segments, line_h, cell_x + pad_left + shift)
                    else:
                        pdf.cell(
                            w=cw - 2 * pad_left,
                            h=line_h,
                            text=text,
                            align=first_align,
                        )
            else:
                pad_right = self._pad_right_mm(cf, pad_left)
                usable_w = cw - pad_left - pad_right
                pdf.set_xy(cell_x, row_y + pad_top)
                # multi_cell raises if the usable width is smaller
                # than one glyph; clip the text in that case.
                if usable_w > 0:
                    try:
                        # One multi_cell per paragraph, with the
                        # paragraph's own spacing and line pitch; an
                        # empty paragraph still takes its line.
                        y = row_y + pad_top + self._valign_offset(
                            pdf, cell, blocks, cw, row_height - pad_top - pad_bottom,
                        )
                        for item in blocks:
                            if not isinstance(item, tuple):  # a nested table or a paragraph with images
                                if isinstance(item, ldm.FossTable):
                                    y += self._draw_nested_table(pdf, cell, item, cell_x, y, cw)
                                else:
                                    y += self._draw_flow_paragraph(pdf, cell, item, cell_x, y, cw)
                                if first_font:  # back to the cell font
                                    apply_run_font(pdf, first_font)
                                else:
                                    reset_font(pdf)
                                continue
                            block, align, link_run, before, para_h, after, rtl, baseline, para = item
                            y += before
                            if para is not None:
                                pdf.set_xy(cell_x + pad_left, y)
                                saved_in_table, w._in_table = w._in_table, True
                                try:
                                    w._paragraph_renderer.emit_destinations(pdf, para, cell_x + pad_left)
                                finally:
                                    w._in_table = saved_in_table
                            if not block:
                                y += para_h + after
                                continue
                            if isinstance(block, _RunText):
                                y = self._draw_run_text(pdf, cell, block, cell_x, y, cw, align, para_h) + after
                                if first_font:  # back to the cell font
                                    apply_run_font(pdf, first_font)
                                else:
                                    reset_font(pdf)
                                continue
                            pdf.set_xy(cell_x, y)
                            link = ""
                            if link_run is not None:
                                set_text_color(pdf, link_run.font.color)
                                pdf.underline = bool(link_run.font.underline)
                                link = w._link_target_for(pdf, link_run._hyperlink)
                            # multi_cell breaks the lines in logical order; they are drawn in
                            # visual order (AwFPDF.aw_bidi_lines).  Each line has Word's
                            # baseline (AwFPDF.aw_set_line_box), as body text.
                            with bidi_lines(pdf, rtl if needs_bidi(block, rtl) else None), \
                                    shared_baseline(pdf):
                                set_line_box(pdf, (para_h, baseline))
                                pdf.multi_cell(
                                    w=cw, h=para_h, text=block, align=align,
                                    padding=(0, pad_right, 0, pad_left), link=link,
                                )
                            y = pdf.get_y() + after
                            if link_run is not None:  # back to the cell font
                                if first_font:
                                    apply_run_font(pdf, first_font)
                                else:
                                    reset_font(pdf)
                    except FPDFException:
                        with pdf.local_context(), pdf.rect_clip(cell_x, row_y, cw, row_height):  # why: Q undoes the font set inside
                            pdf.set_xy(cell_x + pad_left, row_y + pad_top)
                            pdf.cell(
                                w=usable_w, h=line_h, text=text,
                                align=first_align,
                            )
        reset_font(pdf)

    def _render_floating_table(self, pdf: FPDF, table: ldm.FossTable) -> None:
        """Draw a ``w:tblpPr`` floating table out of the text flow.

        Horizontal: ``tblpXSpec`` (left / center / right; inside / outside
        as left / right) or ``tblpX`` in the area of ``horzAnchor`` (page,
        margin, text = the column). Vertical: ``tblpY`` from the top of the
        ``vertAnchor`` (page, margin, text = the anchor paragraph; in a
        multi-column flow, that column's cursor). The table is an obstacle
        for the text of the column it lands in (top-and-bottom wrap, see
        ``ShapeRenderer.skip_wrap_bands``): text there continues below it.
        """
        w = self._writer
        saved_x, saved_y = pdf.get_x(), pdf.get_y()
        attrs = table._tblp_pr_attrs

        def twips_mm(name: str) -> float:
            try:
                return int(attrs.get(name, "0")) / TWIPS_PER_PT * PT_TO_MM
            except ValueError:
                return 0.0

        page_left = getattr(w, "_page_full_margin_left", w._page_margin_left)
        page_right = getattr(w, "_page_full_margin_right", w._page_margin_right)
        page_usable_w = w._page_width - page_left - page_right
        num_cols = max(len(row.cells) for row in table.rows)
        # tblpX / tblpXSpec place the table's box (``_grid_overhang``), not its cell grid.
        grid = self._border_grid(table, num_cols)
        over_l, over_r = self._grid_overhang(table, grid)
        percent_w = self._percent_grid_width(table, grid, page_usable_w)
        page_usable_w += over_l + over_r
        total_w = _grid_width(self._row_widths(pdf, table, num_cols, page_usable_w, percent_w)[0]) \
            - over_l - over_r

        h_anchor = attrs.get("horzAnchor", "text")
        if h_anchor == "page":
            area = (0.0, w._page_width)
        elif h_anchor == "margin":
            area = (page_left, w._page_width - page_right)
        else:
            area = (pdf.l_margin, w._page_width - pdf.r_margin)
        spec = attrs.get("tblpXSpec", "")
        if spec in ("right", "outside"):
            float_x = area[1] - total_w
        elif spec == "center":
            float_x = (area[0] + area[1] - total_w) / 2
        elif spec in ("left", "inside"):
            float_x = area[0]
        else:
            float_x = area[0] + twips_mm("tblpX")

        # The column the table lands in (multi-column flow): its own cursor
        # is the anchor, not the flow's, which may be in another column.
        state = getattr(w, "_active_col_state", None)
        col_y_map = getattr(w, "_active_col_y", None)
        target_col = None
        if state is not None and col_y_map is not None:
            target_col = max(
                range(state.ncols),
                key=lambda c: min(float_x + total_w, state.col_x[c] + state.col_w[c])
                - max(float_x, state.col_x[c]),
            )
        anchor_y = saved_y
        if target_col is not None and target_col != state.current:
            anchor_y = col_y_map.get(target_col, saved_y)
        v_anchor = attrs.get("vertAnchor", "text")
        if v_anchor == "page":
            anchor_y = 0.0
        elif v_anchor == "margin":
            anchor_y = pdf.t_margin
        float_y = anchor_y + twips_mm("tblpY")

        prev_left = w._page_margin_left
        prev_right = w._page_margin_right
        pdf.set_left_margin(float_x)
        pdf.set_right_margin(max(0.0, w._page_width - float_x - total_w))
        w._page_margin_left = float_x
        w._page_margin_right = max(0.0, w._page_width - float_x - total_w)
        pdf.set_xy(float_x, float_y)

        attrs_holder = table._tblp_pr_attrs
        table._tblp_pr_attrs = {}  # avoid recursion
        try:
            self.render_table(pdf, table)
            table_bottom = pdf.get_y() + twips_mm("bottomFromText")
        finally:
            table._tblp_pr_attrs = attrs_holder
            pdf.set_left_margin(prev_left)
            pdf.set_right_margin(prev_right)
            w._page_margin_left = prev_left
            w._page_margin_right = prev_right
            pdf.set_xy(saved_x, saved_y)
        # Body lines that would cut into the table restart below it.
        w.wrap_obstacle(pdf, float_x - over_l, float_x + total_w + over_r, float_y, table_bottom)
        if target_col is not None and target_col != state.current:
            # The text of that column starts below the table.
            col_y_map[target_col] = max(col_y_map.get(target_col, 0.0), table_bottom)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _row_widths(
        self, pdf: FPDF, table: ldm.FossTable, num_cols: int, usable_w: float,
        percent_w: Optional[float] = None,
    ) -> tuple[list[list[float]], bool]:
        """Widths (mm) of the first *num_cols* cells of every row, and whether
        they are the table's grid.

        A cell's ``width`` is its width on the table grid (DOCX
        ``w:tblGrid/w:gridCol``, the columns as Word laid them out - its
        autofit result -, the sum of the columns a ``w:gridSpan`` cell
        covers; DOC: the cell's own boundaries), which can differ a lot from
        the preferred ``w:tcW``. When every cell has one, Word lays the rows
        out on it as it is: each cell starts where the previous one of its
        row ends, nothing is widened, and the grid stands out of the text
        column when it is wider (ideal AllStyles2003 "Table Web 1-3": grid
        143.1-143.6 pt in a 137.6 pt column). Otherwise (a width unknown, e.g.
        a ``pct`` / ``auto`` ``tcW`` the FOSS reader cannot resolve) the
        columns are estimated (``_compute_col_widths``) and an autofit table
        widened to its longest words (``_fit_min_content_widths``). (The FOSS
        DOCX reader does not read the grid: it fills ``width`` from a ``dxa``
        ``tcW``, which is then taken as it is.)

        A table with a percentage width (*percent_w*, the grid width it
        gives: ``_percent_grid_width``) is that wide, its columns scaled in
        proportion: a fixed-layout table exactly, an autofit one at least
        (the port's ``TableLayouter.calculate_table_specified_width``: the
        larger of the percentage width and the content's minimum width -
        Word's own grid of such a table is that layout result, a wider grid
        is the content's minimum). E.g. a grid saved for another container
        width (a 100 % table: 469.3 pt grid, Aspose.Words 26.4 lays it out
        481.1 pt wide in a 470.3 pt column).
        """
        rows = [row.cells[:num_cols] for row in table.rows]
        if all(cell.cell_format.width > 0 for cells in rows for cell in cells):
            widths = [[cell.cell_format.width * PT_TO_MM for cell in cells] for cells in rows]
            return self._fit_percent_width(table, widths, percent_w), True
        col_widths = self._compute_col_widths(table, num_cols, usable_w if percent_w is None else percent_w)
        if table.allow_auto_fit:
            self._fit_min_content_widths(pdf, table, col_widths, usable_w)
        return self._fit_percent_width(table, [col_widths[: len(cells)] for cells in rows], percent_w), False

    @staticmethod
    def _fit_percent_width(
        table: ldm.FossTable, row_widths: list[list[float]], percent_w: Optional[float]
    ) -> list[list[float]]:
        """*row_widths* scaled to the percentage width *percent_w* (see
        ``_row_widths``); as they are without one."""
        grid_w = _grid_width(row_widths)
        if percent_w is None or grid_w <= 0:
            return row_widths
        if percent_w <= grid_w and table.allow_auto_fit:
            return row_widths
        k = percent_w / grid_w
        return [[w * k for w in widths] for widths in row_widths]

    @staticmethod
    def _compute_col_widths(table: ldm.FossTable, num_cols: int, usable_w: float) -> list[float]:
        """Compute column widths from cell formats or distribute evenly."""
        widths = [0.0] * num_cols
        has_explicit = False
        for row in table.rows:
            for i, cell in enumerate(row.cells):
                if i >= num_cols:
                    break
                w = cell.cell_format.width
                if w > 0:
                    w_mm = w * PT_TO_MM
                    widths[i] = max(widths[i], w_mm)
                    has_explicit = True

        if not has_explicit:
            return [usable_w / num_cols] * num_cols

        total_explicit = sum(w for w in widths if w > 0)
        zero_count = sum(1 for w in widths if w == 0)
        if zero_count > 0 and total_explicit < usable_w:
            fill = (usable_w - total_explicit) / zero_count
            widths = [w if w > 0 else fill for w in widths]

        total = sum(widths)
        if total > usable_w and total > 0:
            scale = usable_w / total
            widths = [w * scale for w in widths]

        return widths

    def _compute_row_height(
        self, pdf: FPDF, row: ldm.FossRow, col_widths: list[float], num_cols: int
    ) -> float:
        """Estimate row height based on text content.

        Word's cell height: top and bottom cell margins (0 by default) around
        the cell paragraphs, each with its own spacing before / after and line
        pitch (all as resolved for the paragraph, table style included)."""
        max_h = 0.0
        for i, cell in enumerate(row.cells):
            if i >= num_cols:
                break
            text = cell_text(cell)
            cw = col_widths[i]
            cf = cell.cell_format
            pads_v = (cf.top_padding + cf.bottom_padding) * PT_TO_MM
            segments = self._one_line_segments(pdf, cell)
            line_h = self._one_line_h(cell, segments)
            if cf.orientation in _VERTICAL_ORIENTATIONS:
                text_w = sum(s[2] for s in segments) if segments else self._measure_text_width(pdf, text, cell)
                h = text_w + pads_v
                max_h = max(max_h, h)
            elif not cf.wrap_text:
                h = line_h + pads_v
                max_h = max(max_h, h)
            else:  # (no room for text: one line per paragraph, see _wrap_line_count)
                h = pads_v + self._blocks_height(pdf, cell, self._cell_text_blocks(cell), cw)
                max_h = max(max_h, h)
        if max_h <= 0:  # no cells: a row is at least one line of the default font
            max_h = natural_line_height_mm(DEFAULT_FONT_SIZE_PT)
        if row.row_format.height > 0:
            explicit_h = row.row_format.height * PT_TO_MM
            max_h = max(max_h, explicit_h)
        return max_h

    def _blocks_height(self, pdf: FPDF, cell: ldm.FossCell, blocks: list, cw: float) -> float:
        """Height (mm) of the cell text *blocks* (``_cell_text_blocks``) in a
        cell *cw* mm wide, without the cell's top / bottom margins."""
        pad_left = self._pad_left_mm(cell.cell_format)
        h = 0.0
        for item in blocks:
            if isinstance(item, ldm.FossTable):
                h += self._nested_table_height(pdf, cell, item, cw)
                continue
            if isinstance(item, ldm.FossParagraph):
                h += self._flow_paragraph_height(cell, item, cw)
                continue
            block, _, _, before, para_h, after, _, _, _ = item
            if isinstance(block, _RunText):
                h += before + sum(self._run_text_lines(pdf, cell, block, cw, para_h)[1]) + after
                continue
            lines = self._wrap_line_count(pdf, block, cell, cw, pad_left) if block else 1
            h += before + lines * para_h + after
        return h

    def _valign_offset(
        self, pdf: FPDF, cell: ldm.FossCell, blocks: list, cw: float, room: float,
    ) -> float:
        """How far (mm) below the top of the cell's text area, *room* mm
        high, its *blocks* start: the cell's vertical alignment (``w:tcPr/
        w:vAlign`` top / center / bottom) places the content - paragraphs and
        nested tables - in the room the row leaves."""
        va = cell.cell_format.vertical_alignment
        if va not in (FossCellVerticalAlignment.CENTER, FossCellVerticalAlignment.BOTTOM):
            return 0.0
        free = room - self._blocks_height(pdf, cell, blocks, cw)
        if free <= _EPS_MM:
            return 0.0
        return free / 2 if va == FossCellVerticalAlignment.CENTER else free

    @contextmanager
    def _nested(self):
        """Lay out a table nested in a cell (see ``_grid_overhang``)."""
        self._nest_depth += 1
        try:
            yield
        finally:
            self._nest_depth -= 1

    def _nested_area(self, cell: ldm.FossCell, cw: float) -> tuple[float, float]:
        """Where a table nested in *cell* (*cw* mm wide on the grid) lays
        out: (its left from the cell's left edge, width) in mm - the cell's
        text area, its container in the table layout. Word's rule, as the
        port has it (``get_container_width_delta_impl``, ``table.is_nested``):
        the cell's width less its left and right margins, or less half its
        left and right borders when those are wider."""
        cf = cell.cell_format
        pad_l = self._pad_left_mm(cf)
        pad_r = self._pad_right_mm(cf, pad_l)
        sides = [cf.borders[s] for s in (_B_LEFT, _B_RIGHT) if s < len(cf.borders)]
        half_borders = sum(_extent_mm(b) for b in sides if self._border_is_visible(b)) / 2
        return pad_l, cw - max(pad_l + pad_r, half_borders)

    def _nested_table_height(
        self, pdf: FPDF, cell: ldm.FossCell, table: ldm.FossTable, cw: float,
    ) -> float:
        """Height (mm) of *table*, nested in *cell* (*cw* mm wide)."""
        with self._nested():
            return self.table_height_mm(pdf, table, self._nested_area(cell, cw)[1])

    def _draw_nested_table(
        self, pdf: FPDF, cell: ldm.FossCell, table: ldm.FossTable,
        cell_x: float, y: float, cw: float,
    ) -> float:
        """Draw *table*, nested in *cell* (its box from *cell_x*, *cw* mm
        wide), its top at *y*, by the table layout in the cell's text area
        (``_nested_area``: also the width a percentage is of); returns its
        height (as measured: ``_nested_table_height``). The row holding it is
        already placed, so it breaks no page: a row split between pages
        splits the nested table between its rows (``_split_cell_blocks``)."""
        w = self._writer
        left, width = self._nested_area(cell, cw)
        x = cell_x + left
        right = max(0.0, w._page_width - x - width)
        saved_left, saved_right = w._page_margin_left, w._page_margin_right
        saved_margins = (pdf.l_margin, pdf.t_margin, pdf.r_margin)
        saved_auto, saved_bottom = pdf.auto_page_break, pdf.b_margin
        w._page_margin_left, w._page_margin_right = x, right
        pdf.set_margins(x, pdf.t_margin, right)
        pdf.set_auto_page_break(auto=False, margin=saved_bottom)
        pdf.set_xy(x, y)
        try:
            with self._nested():
                self.render_table(pdf, table)
        finally:
            w._page_margin_left, w._page_margin_right = saved_left, saved_right
            pdf.set_margins(*saved_margins)
            pdf.set_auto_page_break(auto=saved_auto, margin=saved_bottom)
        return self._nested_table_height(pdf, cell, table, cw)

    def _flow_paragraph_height(self, cell: ldm.FossCell, para: ldm.FossParagraph, cw: float) -> float:
        """Height (mm) of *para* (a cell paragraph with images) in the cell's text area, as in body text."""
        w, width = self._writer, self._nested_area(cell, cw)[1]
        saved_right = w._page_margin_right
        w._page_margin_right = w._page_width - w._page_margin_left - width  # why: lines are counted between the margins
        try:
            return w._estimate_paragraph_height(para, width, None)
        finally:
            w._page_margin_right = saved_right

    def _draw_flow_paragraph(
        self, pdf: FPDF, cell: ldm.FossCell, para: ldm.FossParagraph,
        cell_x: float, y: float, cw: float,
    ) -> float:
        """Draw *para* (a cell paragraph with images) by the paragraph renderer in the cell's text
        area (``_nested_area``), its top at *y*; returns its height (``_flow_paragraph_height``)."""
        w = self._writer
        left, width = self._nested_area(cell, cw)
        x = cell_x + left
        right = max(0.0, w._page_width - x - width)
        saved_left, saved_right, saved_in_table = w._page_margin_left, w._page_margin_right, w._in_table
        saved_margins = (pdf.l_margin, pdf.t_margin, pdf.r_margin)
        saved_auto, saved_bottom = pdf.auto_page_break, pdf.b_margin
        w._page_margin_left, w._page_margin_right, w._in_table = x, right, True
        pdf.set_margins(x, pdf.t_margin, right)
        pdf.set_auto_page_break(auto=False, margin=saved_bottom)  # why: the row is already placed
        pdf.set_xy(x, y)
        w._paragraph_renderer.start_story()
        try:
            w._paragraph_renderer.render_paragraph(pdf, para)
        finally:
            w._page_margin_left, w._page_margin_right, w._in_table = saved_left, saved_right, saved_in_table
            pdf.set_margins(*saved_margins)
            pdf.set_auto_page_break(auto=saved_auto, margin=saved_bottom)
        return self._flow_paragraph_height(cell, para, cw)

    def _split_nested_table(
        self, pdf: FPDF, cell: ldm.FossCell, table: ldm.FossTable, cw: float, room: float,
    ) -> Optional[tuple[ldm.FossTable, ldm.FossTable]]:
        """*table*, nested in *cell*, split between its rows so that the
        first part fits *room* mm: (its rows that fit, the rest), each a
        table of its own; None when not even its first row fits. (A row of
        the nested table does not split itself.)"""
        rows = table.rows
        fit = 0
        for n in range(1, len(rows)):
            head = table.model_copy(update={"rows": rows[:n]})
            if self._nested_table_height(pdf, cell, head, cw) > room + _EPS_MM:
                break
            fit = n
        if fit == 0:
            return None
        return (table.model_copy(update={"rows": rows[:fit]}),
                table.model_copy(update={"rows": rows[fit:]}))

    def _wrap_lines(
        self, pdf: FPDF, text: str, cell: ldm.FossCell, cw: float, pad_left: float
    ) -> Optional[list[tuple[str, str]]]:
        """The lines the cell's ``multi_cell`` call wraps *text* into, as
        ``(line, separator to the next line)`` pairs (" " at a wrap point,
        "\\n" at a line break), by the rule of ``_wrap_line_count``; None
        when a word is wider than the line (fpdf2 then splits it by
        character, which this does not follow)."""
        inner_w = cw - pad_left - self._pad_right_mm(cell.cell_format, pad_left)
        if inner_w <= 0:
            return None
        space_w = self._measure_text_width(pdf, " ", cell)
        lines: list[tuple[str, str]] = []
        for source_line in text.split("\n"):
            words: list[str] = []
            line_w = 0.0
            for word in source_line.split(" "):
                word_w = self._measure_text_width(pdf, word, cell)
                if word_w > inner_w:
                    return None
                if line_w > 0 and line_w + space_w + word_w > inner_w:
                    lines.append((" ".join(words), " "))
                    words, line_w = [], 0.0
                line_w += (space_w if line_w > 0 else 0.0) + word_w
                words.append(word)
            lines.append((" ".join(words), "\n"))
        return lines

    def _split_cell_blocks(
        self, pdf: FPDF, cell: ldm.FossCell, blocks: list, cw: float, room: float,
    ) -> Optional[tuple[list, list]]:
        """Split the cell text *blocks* between lines: the lines that end
        within *room* mm of the cell's text top, and the rest. Space before
        and after stays with the part of its paragraph. None when a line
        cannot be told (a word wider than the cell). A nested table splits
        between its rows (``_split_nested_table``)."""
        pad_left = self._pad_left_mm(cell.cell_format)
        y = 0.0
        for k, item in enumerate(blocks):
            if isinstance(item, ldm.FossTable):
                h = self._nested_table_height(pdf, cell, item, cw)
                if y + h <= room + _EPS_MM:
                    y += h
                    continue
                split = self._split_nested_table(pdf, cell, item, cw, room - y)
                if split is None:
                    return blocks[:k], blocks[k:]
                return blocks[:k] + [split[0]], [split[1]] + blocks[k + 1:]
            if isinstance(item, ldm.FossParagraph):  # a paragraph with images does not split
                h = self._flow_paragraph_height(cell, item, cw)
                if y + h <= room + _EPS_MM:
                    y += h
                    continue
                return blocks[:k], blocks[k:]
            text, align, link, before, para_h, after, rtl, baseline, para = item
            if isinstance(text, _RunText):
                ends = list(accumulate(self._run_text_lines(pdf, cell, text, cw, para_h)[1]))
                fit = bisect_right(ends, room - y - before + _EPS_MM)
                if fit >= len(ends):
                    y += before + ends[-1] + after
                    continue
                if fit == 0:
                    return blocks[:k], blocks[k:]
                cut = text.start + fit
                head = (replace(text, stop=cut), align, link, before, para_h, 0.0, rtl, baseline, para)
                tail = (replace(text, start=cut), align, link, 0.0, para_h, after, rtl, baseline, None)
                return blocks[:k] + [head], [tail] + blocks[k + 1:]
            lines = self._wrap_lines(pdf, text, cell, cw, pad_left) if text else [("", "\n")]
            if lines is None:
                return None
            fit = int((room - y - before + _EPS_MM) // para_h) if para_h > 0 else len(lines)
            if fit >= len(lines):
                y += before + len(lines) * para_h + after
                continue
            if fit <= 0:
                return blocks[:k], blocks[k:]

            def joined(part: list[tuple[str, str]]) -> str:
                return "".join(t + s for t, s in part)[:-1]

            head = (joined(lines[:fit]), align, link, before, para_h, 0.0, rtl, baseline, para)
            tail = (joined(lines[fit:]), align, link, 0.0, para_h, after, rtl, baseline, None)
            return blocks[:k] + [head], [tail] + blocks[k + 1:]
        return blocks, []

    def _by_runs(self, cell: ldm.FossCell, para: ldm.FossParagraph) -> bool:
        """Whether *para* is drawn run by run: its text looks unlike the cell font, or is struck or an index."""
        lone = para._children[0] if len(para._children) == 1 == len(cell.children) else None
        if isinstance(lone, ldm.FossRun):  # why: the usual cell, its one run is the cell font
            font = lone.font
            return bool((font.strike_through or font.superscript or font.subscript) and (lone.text or "").strip())
        first = self._get_cell_first_font(cell)
        look = None
        for run in visible_runs(para):
            font = run.font
            if not (run.text or "").strip():
                continue
            if font.strike_through or font.superscript or font.subscript:
                return True
            if first is not None and font is not first:
                look = look or _look(first)
                if _look(font) != look:
                    return True
        return False

    def _run_text_lines(
        self, pdf: FPDF, cell: ldm.FossCell, text: _RunText, cw: float, para_h: float
    ) -> tuple[list, list[float]]:
        """The lines of *text* in *cell* (*cw* mm wide) and their heights (mm)."""
        runs = self._writer._run_renderer
        pad_left = self._pad_left_mm(cell.cell_format)
        width = cw - pad_left - self._pad_right_mm(cell.cell_format, pad_left)
        if width <= 0:  # no room for text: one line, see _wrap_line_count
            return [[]], [para_h]
        lines = runs.cell_lines(pdf, text.runs, width, bool(text.pf.bidi))[text.start:text.stop]
        return lines, runs.cell_line_heights(lines, para_h, text.pf)

    def _draw_run_text(
        self, pdf: FPDF, cell: ldm.FossCell, text: _RunText, cell_x: float, y: float, cw: float,
        align: str, para_h: float,
    ) -> float:
        """Draw *text* with its top at *y*; returns its bottom."""
        lines, heights = self._run_text_lines(pdf, cell, text, cw, para_h)
        pad_left = self._pad_left_mm(cell.cell_format)
        saved = pdf.l_margin, pdf.r_margin
        pdf.l_margin = cell_x + pad_left
        pdf.r_margin = pdf.w - (cell_x + cw - self._pad_right_mm(cell.cell_format, pad_left))
        pdf.set_xy(pdf.l_margin, y)
        try:
            self._writer._run_renderer.draw_cell_lines(pdf, lines, align, para_h, text.pf)
        finally:
            pdf.l_margin, pdf.r_margin = saved
        return y + sum(heights)

    def _one_line_segments(self, pdf: FPDF, cell: ldm.FossCell) -> list[tuple]:
        """The segments of a rotated or unwrapped cell drawn run by run; empty: drawn in the cell font."""
        cf = cell.cell_format
        if cf.wrap_text and cf.orientation not in _VERTICAL_ORIENTATIONS or not any(self._by_runs(cell, p) for p in cell.paragraphs):
            return []
        runs: list[ldm.FossRun] = []
        for para in cell.paragraphs:
            line = [r for r in story_breaks(visible_runs(para), in_cell=True) if r.text]
            if runs and line:
                runs.append(runs[-1].model_copy(update={"text": "\n"}))  # as cell_text joins the paragraphs
            runs += line
        return self._writer._run_renderer.cell_segments(pdf, runs)

    def _one_line_h(self, cell: ldm.FossCell, segments: list[tuple]) -> float:
        """Line height (mm) of a rotated or unwrapped cell: the cell font's, or that of its tallest text."""
        return max((natural_line_height_mm(s[3], s[0].font.name) for s in segments), default=self._cell_line_h(cell))

    def _render_rotated_cell(
        self,
        pdf: FPDF,
        text: str,
        cell_x: float,
        row_y: float,
        cw: float,
        rh: float,
        pad_left: float,
        pad_top: float,
        line_h: float,
        orientation: int,
        segments: list[tuple],
    ) -> None:
        """Render text rotated 90/-90 degrees inside a cell."""
        angle = _ORIENTATION_TO_ANGLE.get(orientation, 90.0)
        cx = cell_x + cw / 2
        cy = row_y + rh / 2
        text = safe_text(text)
        with pdf.rotation(angle, cx, cy):
            if segments:
                tw = sum(s[2] for s in segments)
                pdf.set_y(cy - line_h / 2)
                self._writer._run_renderer.draw_cell_segments(pdf, segments, line_h, cx - tw / 2)
                return
            tw = pdf.get_string_width(text)
            pdf.set_xy(cx - tw / 2, cy - line_h / 2)
            pdf.cell(w=tw, h=line_h, text=text)

    def _cell_text_blocks(
        self, cell: ldm.FossCell
    ) -> list:
        """The cell paragraphs as ``(text, fpdf align, link run, space before, line pitch, space after,
        right-to-left, baseline below the line top, paragraph)`` blocks, lengths in mm; an empty
        paragraph still takes one line, as in Word. The paragraph (bookmarks, outline) is None for
        the rest of a split one.

        Text is drawn in the cell's first font, a paragraph it does not suit (``_by_runs``)
        run by run (its text is a ``_RunText``); a paragraph that is one hyperlink is drawn as a link
        in its first run's colour and underline. Each paragraph has its own (style-resolved)
        alignment: ``multi_cell`` would justify. Spacing and line spacing are the resolved ones
        (table style included) and collapse between paragraphs as in body text
        (``paragraph_gap_pt``): the first keeps its space after, the second adds the rest.

        A nested table (``FossTable``) and a paragraph with images (``FossParagraph``, drawn by the
        paragraph renderer: ``_draw_flow_paragraph``) are blocks of their own, in order
        (``cell_blocks``); their neighbours do not collapse spacing with them. An empty cell-end
        mark after a nested table takes no line: the cell ends at the table's bottom border
        (Aspose.Words 26.4, Word 2003 and 2013 layout).
        """
        items = cell_blocks(cell)
        add_up = self._writer._paragraph_renderer.compat().do_not_use_html_paragraph_auto_spacing
        blocks = []
        for k, para in enumerate(items):
            if isinstance(para, ldm.FossTable) or _has_image(para):  # drawn by the table / paragraph layout
                blocks.append(para)
                continue
            pf = para.paragraph_format
            line = safe_text(cell_text(cell.model_copy(update={"children": [para]})))
            if k == len(items) - 1 and k > 0 and isinstance(items[k - 1], ldm.FossTable) and not line \
                    and not any(isinstance(c, ldm.FossShape) for c in para._children):
                continue
            align = paragraph_align(pf)
            runs = [r for r in visible_runs(para) if r.text]
            targets = {r._hyperlink for r in runs}
            link_run = runs[0] if len(targets) == 1 and None not in targets else None
            before, after = pf.space_before, pf.space_after
            prev = items[k - 1].paragraph_format if k > 0 and _is_text_paragraph(items[k - 1]) else None
            nxt = items[k + 1].paragraph_format \
                if k + 1 < len(items) and _is_text_paragraph(items[k + 1]) else None
            if prev is not None:
                prev_after = 0.0 if prev.no_space_between_paragraphs_of_same_style \
                    and prev.style_name == pf.style_name else prev.space_after
                before = paragraph_gap_pt(prev, pf, add_up) - prev_after
            if nxt is not None and pf.no_space_between_paragraphs_of_same_style \
                    and nxt.style_name == pf.style_name:
                after = 0.0
            para_h = self._para_line_h(cell, para, bool(line))
            font = self._get_cell_first_font(cell)
            size = font.size if font is not None and font.size > 0 else DEFAULT_FONT_SIZE_PT
            baseline = self._writer._paragraph_renderer.text_baseline_mm(
                para_h, size, pf, font.name if font is not None else ""
            )
            if line and self._by_runs(cell, para):
                para_h = self._writer._paragraph_renderer.line_height_mm(
                    get_dominant_font_size(runs) or DEFAULT_FONT_SIZE_PT, pf, get_dominant_font_name(runs)
                )
                line = _RunText(story_breaks(visible_runs(para), in_cell=True), pf)
            blocks.append((line, align, link_run, before * PT_TO_MM,
                           para_h, after * PT_TO_MM, bool(pf.bidi), baseline, para))
        return blocks or [("", "L", None, 0.0, self._cell_line_h(cell), 0.0, False, 0.0, None)]

    def _para_line_h(self, cell: ldm.FossCell, para: ldm.FossParagraph, has_text: bool) -> float:
        """Line pitch (mm) of one cell paragraph: the cell font's single pitch
        (an empty paragraph: its mark's font) under the paragraph's line spacing."""
        pf = para.paragraph_format
        if not has_text and real_fonts_available():
            return self._writer._paragraph_renderer.empty_line_height_mm(pf, list(visible_runs(para)))
        natural = self._cell_line_h(cell)
        ls = pf.line_spacing
        if ls <= 0:
            return natural
        if pf.line_spacing_rule == FossLineSpacingRule.EXACTLY:
            return ls * PT_TO_MM
        if pf.line_spacing_rule == FossLineSpacingRule.AT_LEAST:
            return max(natural, ls * PT_TO_MM)
        if pf.line_spacing_rule == FossLineSpacingRule.MULTIPLE:
            return natural * ls / WORD_LINE_SPACING_DIVISOR
        return natural

    @classmethod
    def _cell_line_h(cls, cell: ldm.FossCell) -> float:
        """Line pitch of the cell text (drawn in the cell's first font).

        The font's own single line height at its size, as for body
        paragraphs (without font files: ``natural_line_height_mm``'s table)."""
        font = cls._get_cell_first_font(cell)
        size = font.size if font is not None and font.size > 0 else DEFAULT_FONT_SIZE_PT
        return natural_line_height_mm(size, font.name if font is not None else "")

    @staticmethod
    def _get_cell_first_font(cell: ldm.FossCell) -> Optional[ldm.FossFont]:
        """Get the font from the first non-empty run in a cell."""
        for para in cell.paragraphs:
            for run in text_runs(para):  # why: a linked picture's text is in link style
                if run.text:
                    return run.font
        return None

    def _measure_text_width(
        self, pdf: FPDF, text: str, cell: ldm.FossCell
    ) -> float:
        """Width of *text* in mm under the cell's first font."""
        if not text:
            return 0.0
        # Strip characters the core PDF font can't render so fpdf2's
        # encoder doesn't raise mid-measurement.
        text = safe_text(text)
        font = self._get_cell_first_font(cell)
        prev_family = pdf.font_family
        prev_style = pdf.font_style
        prev_size = pdf.font_size_pt
        try:
            if font:
                apply_run_font(pdf, font)
            else:
                reset_font(pdf)
            return float(pdf.get_string_width(text))
        finally:
            if prev_family:  # why: fpdf2 reads an empty name as "the current family", in a style it may lack
                pdf.set_font(prev_family, prev_style, prev_size)

    @staticmethod
    def _pad_left_mm(cf: ldm.FossCellFormat) -> float:
        """Left cell padding in mm."""
        return cf.left_padding * PT_TO_MM if cf.left_padding else DEFAULT_CELL_PAD_LEFT_MM

    @staticmethod
    def _pad_right_mm(cf: ldm.FossCellFormat, pad_left: float) -> float:
        """Right cell padding in mm (the left one when unset)."""
        return cf.right_padding * PT_TO_MM if cf.right_padding else pad_left

    def _wrap_line_count(
        self, pdf: FPDF, text: str, cell: ldm.FossCell, cw: float, pad_left: float
    ) -> int:
        """Number of lines the cell's ``multi_cell`` call wraps *text* into.

        Breaks at spaces like fpdf2 (a word wider than the line is split by
        character): estimating from the total text width misses the space
        lost at word-wrap points and makes the row too short, so the next
        row paints over the last lines ("Medium Shading 1").  fpdf2's own
        ``multi_cell(dry_run=True)`` is not used: it disturbs the flow state
        of multi-column sections.
        """
        if not text:
            return 1
        inner_w = cw - pad_left - self._pad_right_mm(cell.cell_format, pad_left)
        if inner_w <= 0:
            return 1
        space_w = self._measure_text_width(pdf, " ", cell)
        lines = 0
        for source_line in text.split("\n"):
            lines += 1
            line_w = 0.0
            for word in source_line.split(" "):
                word_w = self._measure_text_width(pdf, word, cell)
                if line_w > 0 and line_w + space_w + word_w > inner_w:
                    lines += 1
                    line_w = 0.0
                if word_w > inner_w:
                    extra = int(word_w / inner_w)
                    lines += extra
                    word_w -= extra * inner_w
                line_w += (space_w if line_w > 0 else 0.0) + word_w
        return max(1, lines)

    def _fit_min_content_widths(
        self, pdf: FPDF, table: ldm.FossTable, widths: list[float], usable_w: float
    ) -> None:
        """Widen columns (in place) so no word has to break inside a cell.

        Word's autofit never splits a word while the table can make room for
        it: a column narrower than its longest word (plus cell padding) takes
        the width from the slack of the other columns, then grows the table
        up to the available width.  Only a word wider than all that is left
        to be split by character.  Only for estimated columns
        (``_row_widths``: no grid widths): Word's grid already holds its words.
        Autofit tables only (``allow_auto_fit``): a fixed-layout table keeps
        its widths and Word breaks the word inside the cell.
        """
        need = [0.0] * len(widths)
        for row in table.rows:
            for i, cell in enumerate(row.cells[: len(widths)]):
                cf = cell.cell_format
                if cf.orientation in _VERTICAL_ORIENTATIONS or not cf.wrap_text:
                    continue
                styled = [p for p in cell.paragraphs if self._by_runs(cell, p)]
                plain = cell if not styled else cell.model_copy(
                    update={"children": [p for p in cell.paragraphs if not self._by_runs(cell, p)]}
                )
                words = cell_text(plain).split()
                if not words and not styled:
                    continue
                pad_left = (
                    cf.left_padding * PT_TO_MM if cf.left_padding else DEFAULT_CELL_PAD_LEFT_MM
                )
                longest = max((self._measure_text_width(pdf, wd, cell) for wd in words), default=0.0)
                for para in styled:
                    longest = max(longest, self._writer._run_renderer.longest_word_mm(pdf, visible_runs(para)))
                need[i] = max(need[i], longest + pad_left + self._pad_right_mm(cf, pad_left))

        deficit = sum(max(0.0, n - wd) for n, wd in zip(need, widths))
        if deficit <= _EPS_MM:
            return
        slack = [max(0.0, wd - n) for n, wd in zip(need, widths)]
        total_slack = sum(slack)
        taken = min(deficit, total_slack)
        grow = min(deficit - taken, max(0.0, usable_w - sum(widths)))
        for i, n in enumerate(need):
            if n > widths[i]:
                # Share what we could find among the narrow columns.
                widths[i] += (n - widths[i]) * (taken + grow) / deficit
            elif total_slack > 0:
                widths[i] -= slack[i] * taken / total_slack

    @staticmethod
    def _cell_has_borders(cell: ldm.FossCell) -> bool:
        """Return True when the cell requests any visible borders."""
        for border in cell.cell_format.borders or ():
            if border.line_style != FossLineStyle.NONE or border.line_width > 0:
                return True
        return False

    @staticmethod
    def _border_is_visible(border: Optional[ldm.FossBorder]) -> bool:
        if border is None:
            return False
        return border.line_style != FossLineStyle.NONE or border.line_width > 0

    def _inherited_table_borders(
        self, table: ldm.FossTable
    ) -> Optional[list[ldm.FossBorder]]:
        """Return borders from the table's style chain, if any."""
        doc = getattr(self._writer, "_doc", None)
        if doc is None or not table.style_name:
            return None
        seen: set[str] = set()
        name = table.style_name
        while name and name not in seen:
            seen.add(name)
            style = doc.find_style(name)
            if style is None:
                return None
            fmt = style.table_style_format
            if fmt and fmt.borders:
                return list(fmt.borders)
            name = style.base_style_name
        return None

    def _border_grid(self, table: ldm.FossTable, num_cols: int) -> "_BorderGrid":
        """The resolved sides of every cell.

        Borders cascade: cell explicit > table-level (carried per-row by the
        reader as row_format.borders) > table style. The table-level set can
        disable insideH / insideV the style enables, so it must win over the
        style."""
        table_level_borders = self._table_level_borders(table)
        style_borders = self._inherited_table_borders(table)
        num_rows = len(table.rows)
        sides = []
        for r, row in enumerate(table.rows):
            sides.append([
                tuple(
                    self._resolve_cell_side(
                        cell.cell_format.borders or [], table_level_borders, style_borders,
                        outer, inside, is_outer,
                    )
                    for outer, inside, is_outer in (
                        (_B_TOP, _B_INSIDE_H, r == 0),
                        (_B_BOTTOM, _B_INSIDE_H, r == num_rows - 1),
                        (_B_LEFT, _B_INSIDE_V, c == 0),
                        (_B_RIGHT, _B_INSIDE_V, c == num_cols - 1),
                    )
                )
                for c, cell in enumerate(row.cells[:num_cols])
            ])
        return _BorderGrid(sides)

    @staticmethod
    def _table_level_borders(table: ldm.FossTable) -> Optional[list[ldm.FossBorder]]:
        """Return the table-level w:tblBorders (carried per-row by the reader)."""
        for row in table.rows:
            if row.row_format.borders:
                return list(row.row_format.borders)
        return None

    def _resolve_cell_side(
        self,
        cell_borders: list[ldm.FossBorder],
        table_level_borders: Optional[list[ldm.FossBorder]],
        style_borders: Optional[list[ldm.FossBorder]],
        outer_slot: int,
        inside_slot: int,
        is_outer: bool,
    ) -> Optional[ldm.FossBorder]:
        """Resolve a single cell side: explicit cell > table-level > style."""
        cb = cell_borders[outer_slot] if outer_slot < len(cell_borders) else None
        if self._border_is_visible(cb):
            return cb
        slot = outer_slot if is_outer else inside_slot
        for source in (table_level_borders, style_borders):
            if source is None:
                continue
            if slot >= len(source):
                continue
            # An explicitly-set ``none`` entry in this layer is a deliberate
            # override that should hide the side rather than letting the
            # next layer leak through.
            return source[slot] if self._border_is_visible(source[slot]) else None
        return None

    def _fill_cell(
        self, pdf: FPDF, grid: "_BorderGrid", cell: ldm.FossCell, r: int, c: int,
        x: float, y: float, w: float, h: float,
    ) -> None:
        """Cell background, inside the border lines around it (as Word): a
        line's own colour stays whole even when the next row is shaded."""
        bg_color = parse_color(cell.cell_format.shading.background_pattern_color)
        if not bg_color:
            return
        top = _extent_mm(grid.h(r, c)) / 2
        bottom = _extent_mm(grid.h(r + 1, c)) / 2
        left = _extent_mm(grid.v(r, c)) / 2
        right = _extent_mm(grid.v(r, c + 1)) / 2
        if w - left - right <= 0 or h - top - bottom <= 0:
            return
        pdf.set_fill_color(*bg_color)
        pdf.rect(x + left, y + top, w - left - right, h - top - bottom, "F")

    def _draw_cell_borders(
        self,
        pdf: FPDF,
        grid: "_BorderGrid",
        cell: ldm.FossCell,
        r: int,
        c: int,
        x: float,
        y: float,
        w: float,
        h: float,
        first_on_page: bool,
    ) -> None:
        """Draw the sides of cell (*r*, *c*) and its diagonals.

        A line between two cells is drawn by the cell whose side is the wider
        one (both when equal). Where lines meet, the ends follow Word (AW
        26.4): a vertical line running on through a junction wins over a
        horizontal one ending there; otherwise the horizontal line wins,
        covering the corner, and the vertical stops at its edge; at a corner
        of two double lines the strokes are mitred (two nested frames)."""
        top, bottom, left, right = grid.sides[r][c]
        prev_lw = pdf.line_width
        if top is not None and (first_on_page or _owns(top, grid.h(r, c))):
            self._stroke_border(
                pdf, top, "top", x, y, x + w, y,
                grid.h_end(r, c, c - 1, top), grid.h_end(r, c + 1, c + 1, top),
            )
        if bottom is not None and _owns(bottom, grid.h(r + 1, c)):
            self._stroke_border(
                pdf, bottom, "bottom", x, y + h, x + w, y + h,
                grid.h_end(r + 1, c, c - 1, bottom), grid.h_end(r + 1, c + 1, c + 1, bottom),
            )
        if left is not None and _owns(left, grid.v(r, c)):
            self._stroke_border(
                pdf, left, "left", x, y, x, y + h,
                grid.v_end(r, c, r - 1, left), grid.v_end(r + 1, c, r + 1, left),
            )
        if right is not None and _owns(right, grid.v(r, c + 1)):
            self._stroke_border(
                pdf, right, "right", x + w, y, x + w, y + h,
                grid.v_end(r, c + 1, r - 1, right), grid.v_end(r + 1, c + 1, r + 1, right),
            )

        # Diagonals (tl2br / tr2bl) span the cell interior, corner to corner
        # between the inner edges of its border lines (as Word draws them).
        cb = cell.cell_format.borders or []
        x_left = x + _extent_mm(grid.v(r, c)) / 2
        x_right = x + w - _extent_mm(grid.v(r, c + 1)) / 2
        y_top = y + _extent_mm(grid.h(r, c)) / 2
        y_bottom = y + h - _extent_mm(grid.h(r + 1, c)) / 2
        for slot, (y1, y2) in ((_B_DIAG_DOWN, (y_top, y_bottom)), (_B_DIAG_UP, (y_bottom, y_top))):
            b = cb[slot] if slot < len(cb) else None
            if self._border_is_visible(b):
                self._stroke_border(
                    pdf, b, "top", x_left, y1, x_right, y2, [0.0], [0.0], diagonal=True
                )

        pdf.set_draw_color(0, 0, 0)
        pdf.set_line_width(prev_lw)

    @staticmethod
    def _stroke_border(
        pdf: FPDF,
        b: ldm.FossBorder,
        side: str,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        adj1: list[float],
        adj2: list[float],
        sunken: bool = False,
        diagonal: bool = False,
    ) -> None:
        """Stroke border *b* along the edge (*x1*, *y1*)-(*x2*, *y2*) of a
        *side* (top / bottom: horizontal, left / right: vertical), every
        stroke of a double / triple line beside the edge, the ends of stroke
        *k* moved outwards by ``adj1[k]`` / ``adj2[k]`` (mm, negative:
        shortened). *sunken* swaps the light and dark sides of a 3-D line.

        fpdf2 strokes with projecting square caps (``2 J``): every line and
        dash reaches half its width past its ends, so the ends are pulled in
        by that much to land exactly where computed."""
        pdf.set_draw_color(*_line_rgb(b, side, sunken))
        strokes = [(0.0, _strokes(b)[0][1])] if diagonal else _strokes(b)
        dash = _DASH_PATTERNS.get(b.line_style)
        horizontal = side in ("top", "bottom")
        for k, (off, lw) in enumerate(strokes):
            pdf.set_line_width(lw)
            if dash:
                # (a zero dash would reset fpdf2 to a solid line)
                pdf.set_dash_pattern(max((dash[0] - 1) * lw, 0.001 * lw), (dash[1] + 1) * lw)
            a1 = adj1[min(k, len(adj1) - 1)] - lw / 2
            a2 = adj2[min(k, len(adj2) - 1)] - lw / 2
            if diagonal:
                length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
                if length <= lw:
                    continue
                ux, uy = (x2 - x1) / length, (y2 - y1) / length
                pdf.line(x1 - a1 * ux, y1 - a1 * uy, x2 + a2 * ux, y2 + a2 * uy)
            elif horizontal:
                pdf.line(x1 - a1, y1 + off, x2 + a2, y2 + off)
            else:
                pdf.line(x1 + off, y1 - a1, x2 + off, y2 + a2)
        if dash:
            pdf.set_dash_pattern()

    # ------------------------------------------------------------------
    # Tables with cell spacing (Word's separated borders)
    # ------------------------------------------------------------------

    @staticmethod
    def _cell_spacing_mm(table: ldm.FossTable) -> float:
        return table.cell_spacing * PT_TO_MM if table.allow_cell_spacing else 0.0

    def _table_border_layer(self, table: ldm.FossTable) -> list[ldm.FossBorder]:
        """The table-level borders (``w:tblBorders``, table style included)."""
        return list(table.borders or self._table_level_borders(table)
                    or self._inherited_table_borders(table) or [])

    def _render_spaced_rows(
        self, pdf: FPDF, table: ldm.FossTable, row_widths: list[list[float]], on_grid: bool,
        table_x: float,
    ) -> None:
        """Rows of a table with cell spacing (Word's separated borders, see
        ``_SpacedGeometry``): every cell a box with its own lines, the
        table's outer borders a frame around them (3-D lines of the boxes
        sunken where the frame is raised)."""
        w = self._writer
        g = _SpacedGeometry(self, table, row_widths, on_grid, table_x)
        prev_lw = pdf.line_width

        def draw_frame(top: float, bottom: float) -> None:
            """Frame lines between the outer edges *top* / *bottom*; the
            horizontal lines cover the corners."""
            left_c, right_c = g.frame_x()
            t, b = top + g.ft / 2, bottom - g.fb / 2
            for border, side, x1, y1, x2, y2 in (
                (g.frame[0], "top", left_c, t, right_c, t),
                (g.frame[1], "bottom", left_c, b, right_c, b),
                (g.frame[2], "left", left_c, t, left_c, b),
                (g.frame[3], "right", right_c, t, right_c, b),
            ):
                if border is None:
                    continue
                if side in ("top", "bottom"):
                    a1, a2 = [g.fl / 2], [g.fr / 2]
                else:
                    a1, a2 = [-g.ft / 2], [-g.fb / 2]
                self._stroke_border(pdf, border, side, x1, y1, x2, y2, a1, a2)

        frame_top = pdf.get_y()
        content_top = frame_top + g.top_band()
        prev_bottom = None
        for r, row in enumerate(table.rows):
            cells = row.cells[: len(g.boxes[r])]
            xs, widths = g.columns(r)
            row_h = self._compute_row_height(pdf, row, widths, len(widths))
            if prev_bottom is not None:
                content_top = prev_bottom + g.row_gap(r)
            # A row that does not fit moves on - the first one too (with the
            # table's top), as in ``render_table``.
            if self._needs_break(pdf, content_top + row_h + g.bottom_band()):
                if prev_bottom is not None:
                    draw_frame(frame_top, prev_bottom + g.bottom_band())
                left_before = pdf.l_margin
                w.break_flow(pdf)
                g.x0 += pdf.l_margin - left_before
                xs, widths = g.columns(r)
                frame_top = pdf.get_y()
                content_top = frame_top + g.top_band()

            for i, cell in enumerate(cells):
                top, bottom, left, right = g.boxes[r][i]
                x, cw = xs[i], widths[i]
                bg_color = parse_color(cell.cell_format.shading.background_pattern_color)
                if bg_color:
                    pdf.set_fill_color(*bg_color)
                    pdf.rect(x, content_top, cw, row_h, "F")
                # Box lines just outside the content: the horizontal ones
                # over the box's full width, the vertical ones between them.
                lw_l, lw_r = _extent_mm(left), _extent_mm(right)
                lw_t, lw_b = _extent_mm(top), _extent_mm(bottom)
                for b, side, x1, y1, x2, y2, a1, a2 in (
                    (top, "top", x, content_top - lw_t / 2, x + cw, content_top - lw_t / 2,
                     lw_l, lw_r),
                    (bottom, "bottom", x, content_top + row_h + lw_b / 2, x + cw,
                     content_top + row_h + lw_b / 2, lw_l, lw_r),
                    (left, "left", x - lw_l / 2, content_top, x - lw_l / 2, content_top + row_h,
                     0.0, 0.0),
                    (right, "right", x + cw + lw_r / 2, content_top, x + cw + lw_r / 2,
                     content_top + row_h, 0.0, 0.0),
                ):
                    if b is not None:
                        self._stroke_border(pdf, b, side, x1, y1, x2, y2, [a1], [a2], sunken=True)
            pdf.set_draw_color(0, 0, 0)
            pdf.set_line_width(prev_lw)
            for i, cell in enumerate(cells):
                self._draw_cell_content(
                    pdf, cell, xs[i], content_top, widths[i], row_h,
                    cell.cell_format.top_padding * PT_TO_MM,
                )
            prev_bottom = content_top + row_h

        if prev_bottom is None:
            prev_bottom = content_top
        table_bottom = prev_bottom + g.bottom_band()
        draw_frame(frame_top, table_bottom)
        pdf.set_draw_color(0, 0, 0)
        pdf.set_line_width(prev_lw)
        pdf.set_xy(pdf.l_margin, table_bottom)


# ----------------------------------------------------------------------
# Separated borders (tables with cell spacing)
# ----------------------------------------------------------------------

# ``w:tblCellSpacing`` applies on each side of a cell (ECMA-376 Part 1,
# tblCellSpacing: the spacing between adjacent cells and the edges of the
# table; Word and LibreOffice's DOCX import put the value on every side): two
# neighbouring cell boxes are 2 x the spacing apart, and a box is 2 x the
# spacing from the frame. Measured in Word's output (ideal AllStyles2003,
# "Table Web 1-3", w:tblCellSpacing 20 twips = 1 pt): 2.0-2.2 pt gaps.
CELL_SPACING_SIDES = 2


class _SpacedGeometry:
    """Layout of a table with cell spacing (Word's separated borders).

    One model for both axes, from the content outwards:

    * cell content, then the cell's box line just outside it - the cell's
      own border (``tcBorders``, direct or from the table style's
      conditional formatting) or, for a side it takes from the table, the
      table's insideH / insideV; the table's outer borders are drawn only
      once, as the frame;
    * between two neighbouring cells: box line, 2 x spacing, box line;
    * at the table's edge: the edge cell keeps the table's outer border as
      its resolved side and reserves it as in an ordinary table (a row holds
      the whole width of its horizontal lines, half on each side of the row
      edge; a vertical line is centred on the cell edge, half of it outside),
      then 2 x spacing, then the frame line.

    The first cell's content edge is where an ordinary table's cell edge
    is (*x0*), the frame's outer top edge where the table starts. Word keeps
    the table's grid width: with the cells' grid widths (*on_grid*, see
    ``TableRenderer._row_widths``) the frame line centres are the grid's
    width apart, as an ordinary table's outer borders lie on the grid's
    outer edges; with estimated widths, the column widths + 2 x (2 x
    spacing) + the outer box lines. The last column's content ends the
    reserve + 2 x spacing inside the right frame line; a row's content is
    shared among its cells in proportion to their widths.

    Checked against Word's output (ideal AllStyles2003, Table Web 1-3,
    frame 0.75 / 3 pt, boxes 0.75 pt, grid 143.1 / 143.6 pt): row and table
    heights exact, the frame's left edge within 0.1 pt, the frame line
    centres 143.3 / 143.6 pt apart.
    """

    def __init__(
        self, renderer: "TableRenderer", table: ldm.FossTable, row_widths: list[list[float]],
        on_grid: bool, x0: float,
    ) -> None:
        layer = renderer._table_border_layer(table)

        def slot(i: int) -> Optional[ldm.FossBorder]:
            b = layer[i] if i < len(layer) else None
            return b if renderer._border_is_visible(b) else None

        def own(cell: ldm.FossCell, i: int) -> Optional[ldm.FossBorder]:
            cb = cell.cell_format.borders or []
            b = cb[i] if i < len(cb) else None
            return b if renderer._border_is_visible(b) else None

        self.gap = CELL_SPACING_SIDES * renderer._cell_spacing_mm(table)
        self.row_widths = row_widths
        # The grid's width (the widest row): the frame line centres' distance.
        self.grid_w = _grid_width(row_widths) if on_grid else None
        self.x0 = x0
        # Frame: the table's outer borders (top, bottom, left, right).
        self.frame = tuple(slot(i) for i in (_B_TOP, _B_BOTTOM, _B_LEFT, _B_RIGHT))
        self.ft, self.fb, self.fl, self.fr = (_extent_mm(b) for b in self.frame)
        # Box sides (top, bottom, left, right) of every cell.
        self.boxes = [
            [
                tuple(own(cell, i) or slot(inside) for i, inside in (
                    (_B_TOP, _B_INSIDE_H), (_B_BOTTOM, _B_INSIDE_H),
                    (_B_LEFT, _B_INSIDE_V), (_B_RIGHT, _B_INSIDE_V),
                ))
                for cell in row.cells[: len(widths)]
            ]
            for row, widths in zip(table.rows, row_widths)
        ]
        # Reserve of the edge cells: their resolved outer sides (own border,
        # else the table's outer border), the widest along each edge.
        rows = [row.cells[: len(widths)] for row, widths in zip(table.rows, row_widths)]

        def reserve(cells: list, i: int) -> float:
            return max((_extent_mm(own(c, i) or slot(i)) for c in cells), default=0.0)

        self.rt = reserve(rows[0], _B_TOP)
        self.rb = reserve(rows[-1], _B_BOTTOM)
        self.rl = reserve([r[0] for r in rows if r], _B_LEFT)
        self.rr = reserve([r[-1] for r in rows if r], _B_RIGHT)

    def top_band(self) -> float:
        """Table top to the first row's content (mm)."""
        return self.ft + self.gap + self.rt

    def bottom_band(self) -> float:
        """Last row's content to the table bottom (mm)."""
        return self.rb + self.gap + self.fb

    def row_gap(self, r: int) -> float:
        """Row *r* - 1's content bottom to row *r*'s content top (mm)."""
        return (max((_extent_mm(b[1]) for b in self.boxes[r - 1]), default=0.0) + self.gap
                + max((_extent_mm(b[0]) for b in self.boxes[r]), default=0.0))

    def frame_x(self) -> tuple[float, float]:
        """Centres (mm) of the left and right frame lines."""
        left = self.x0 - self.rl / 2 - self.gap - self.fl / 2
        if self.grid_w is not None:
            return left, left + self.grid_w
        first = self.boxes[0]
        span = sum(self.row_widths[0]) + 2 * self.gap \
            + (_extent_mm(first[0][2]) + _extent_mm(first[-1][3]) if first else 0.0)
        return left, left + span

    def columns(self, r: int) -> tuple[list[float], list[float]]:
        """Content left edges and widths (mm) of the cells of row *r*: the
        content between the first cell's edge and the right reserve,
        shared in proportion to the column widths after the gaps."""
        sides = self.boxes[r]
        n = len(sides)
        content_right = self.frame_x()[1] - self.fr / 2 - self.gap - self.rr / 2
        gaps = [_extent_mm(sides[i][3]) + self.gap + _extent_mm(sides[i + 1][2])
                for i in range(n - 1)]
        avail = content_right - self.x0 - sum(gaps)
        row = self.row_widths[r]
        total = sum(row) or 1.0
        widths = [max(0.0, avail * row[i] / total) for i in range(n)]
        xs, x = [], self.x0
        for i in range(n):
            xs.append(x)
            x += widths[i] + (gaps[i] if i < n - 1 else 0.0)
        return xs, widths


# ----------------------------------------------------------------------
# Border lines
# ----------------------------------------------------------------------

_B_DIAG_DOWN, _B_DIAG_UP = 6, 7  # tl2br / tr2bl slots after the six sides

# Strokes of a multi-line border: Word draws each line in the border width,
# the gaps as wide (``double`` w:sz=6: 2 x 0.75 pt lines, 2.25 pt in all;
# measured in Word's output, the ideal AllStyles2003 "Table Elegant": lines
# and gap 0.7 pt each). ECMA-376 ST_Border (17.18.2) only names the styles.
_STROKE_COUNT = {FossLineStyle.DOUBLE: 2, FossLineStyle.TRIPLE: 3}

# Dash and gap lengths in line widths. ECMA-376 ST_Border gives no lengths
# and no reference document has such borders: a known approximation, chosen
# only to tell the styles apart (dot-dash styles are drawn as plain dashes).
_DASH_PATTERNS = {
    FossLineStyle.DOT: (1.0, 1.0),
    FossLineStyle.DASH_SMALL_GAP: (3.0, 1.0),
    FossLineStyle.DASH_LARGE_GAP: (4.0, 3.0),
    FossLineStyle.DOT_DASH: (3.0, 2.0),
    FossLineStyle.DOT_DOT_DASH: (3.0, 2.0),
}

# 3-D lines (``outset`` / ``inset``): outset is light at the top / left and
# dark at the bottom / right, inset the other way round. In the automatic
# colour Word draws them in the Windows 3-D system colours (default scheme):
# light = COLOR_3DFACE #F0F0F0, dark = COLOR_3DSHADOW #A0A0A0 - the values of
# Word's output (ideal AllStyles2003, "Table Web 1-3": grey 0.941 / 0.627).
# A set colour is drawn as it is on both sides (no reference document).
_3D_RAISED = {FossLineStyle.OUTSET: True, FossLineStyle.INSET: False}
_WIN_COLOR_3DFACE = (0xF0, 0xF0, 0xF0)
_WIN_COLOR_3DSHADOW = (0xA0, 0xA0, 0xA0)


def _grid_width(row_widths: list[list[float]]) -> float:
    """Width (mm) of a table's cell grid: its widest row."""
    return max((sum(widths) for widths in row_widths), default=0.0)


def _extent_mm(b: Optional[ldm.FossBorder]) -> float:
    """Width (mm) a border line takes across its edge, gaps included."""
    if b is None:
        return 0.0
    return b.line_width * PT_TO_MM * (2 * _STROKE_COUNT.get(b.line_style, 1) - 1)


def _strokes(b: ldm.FossBorder) -> list[tuple[float, float]]:
    """(offset from the edge, width) in mm of each line a border draws."""
    lw = max(b.line_width * PT_TO_MM, MIN_LINE_WIDTH_MM)
    n = _STROKE_COUNT.get(b.line_style, 1)
    return [((2 * k - (n - 1)) * lw, lw) for k in range(n)]


def _line_rgb(b: ldm.FossBorder, side: str, sunken: bool) -> tuple[int, int, int]:
    color = parse_color(b.color)
    raised = _3D_RAISED.get(b.line_style)
    if raised is not None and color is None:
        light = (side in ("top", "left")) == (raised != sunken)
        return _WIN_COLOR_3DFACE if light else _WIN_COLOR_3DSHADOW
    return color or (0, 0, 0)


def _wider(a: Optional[ldm.FossBorder], b: Optional[ldm.FossBorder]) -> Optional[ldm.FossBorder]:
    if a is None:
        return b
    if b is None:
        return a
    return a if _extent_mm(a) >= _extent_mm(b) else b


def _owns(side: ldm.FossBorder, line: Optional[ldm.FossBorder]) -> bool:
    """Whether a cell draws its *side* of the shared *line* (the wider of the
    two cells' sides there): not when the neighbour's side is wider."""
    return _extent_mm(side) >= _extent_mm(line)


class _BorderGrid:
    """Resolved (top, bottom, left, right) sides of every cell, ``None`` for no
    line, by [row][column]; horizontal lines lie on row edges 0..rows,
    vertical ones on column edges 0..columns."""

    def __init__(self, sides: list[list[tuple]]) -> None:
        self.sides = sides

    def _side(self, r: int, c: int, k: int) -> Optional[ldm.FossBorder]:
        if 0 <= r < len(self.sides) and 0 <= c < len(self.sides[r]):
            return self.sides[r][c][k]
        return None

    def h(self, i: int, c: int) -> Optional[ldm.FossBorder]:
        """The line on row edge *i* over column *c*."""
        return _wider(self._side(i - 1, c, 1), self._side(i, c, 0))

    def v(self, r: int, j: int) -> Optional[ldm.FossBorder]:
        """The line on column edge *j* beside row *r*."""
        return _wider(self._side(r, j - 1, 3), self._side(r, j, 2))

    def hline_extents(self) -> list[float]:
        """Widest line (mm) on each row edge, top to bottom."""
        return [
            max((_extent_mm(self.h(i, c)) for c in range(max(
                len(self.sides[i - 1]) if i > 0 else 0,
                len(self.sides[i]) if i < len(self.sides) else 0,
            ))), default=0.0)
            for i in range(len(self.sides) + 1)
        ]

    def h_end(self, i: int, j: int, far_c: int, b: ldm.FossBorder) -> list[float]:
        """End shift (mm, per stroke) of horizontal line *b* on row edge *i*
        at column edge *j*; *far_c* is the column beyond the junction."""
        n = len(_strokes(b))
        up, down = self.v(i - 1, j), self.v(i, j)
        v = _wider(up, down)
        if v is None or self.h(i, far_c) is not None:
            return [0.0] * n  # nothing to meet, or the line runs on
        if up is not None and down is not None:
            return [-_extent_mm(v) / 2] * n  # the vertical runs through
        if n > 1 and len(_strokes(v)) > 1:
            return _mitre(b, v, 1 if down is not None else -1)
        return [_extent_mm(v) / 2] * n  # corner: cover the vertical

    def v_end(self, i: int, j: int, far_r: int, b: ldm.FossBorder) -> list[float]:
        """End shift (mm, per stroke) of vertical line *b* on column edge *j*
        at row edge *i*; *far_r* is the row beyond the junction."""
        n = len(_strokes(b))
        left, right = self.h(i, j - 1), self.h(i, j)
        h = _wider(left, right)
        if h is None:
            return [0.0] * n
        runs_on = self.v(far_r, j) is not None
        if runs_on and (left is None or right is None):
            return [0.0] * n  # runs through a line ending here
        if not runs_on and (left is None) != (right is None) \
                and n > 1 and len(_strokes(h)) > 1:
            return _mitre(b, h, 1 if right is not None else -1)
        return [-_extent_mm(h) / 2] * n  # stop at the horizontal line


def _mitre(b: ldm.FossBorder, other: ldm.FossBorder, sign: int) -> list[float]:
    """End shifts of the strokes of multi-line *b* at a corner with
    multi-line *other*, which leaves the corner towards +*sign* across *b*:
    the strokes nest as frames (Table Elegant: outer lines meet at the outer
    corner, inner lines at the inner one)."""
    w_b = _strokes(b)[0][1]
    w_o = _strokes(other)[0][1]
    return [-sign * off * w_o / w_b + w_o / 2 for off, _ in _strokes(b)]
