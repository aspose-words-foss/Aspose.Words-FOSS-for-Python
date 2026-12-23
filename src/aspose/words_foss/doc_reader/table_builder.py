"""
LDM table builder mixin for DOC files.

Extracts table-related logic from DocFileReader into a reusable mixin.
Methods here rely on attributes and helpers provided by DocFileReaderCore
and DocFileReader (e.g. ``_text``, ``_para_props``, ``_get_para_props_at``,
``_build_ldm_paragraph``, ``_place_shapes``, ``_get_style_chain``).
"""

from itertools import groupby

from aspose.words_foss.doc_reader.properties import ParaProps, parse_table_row_sprms
from aspose.words_foss.doc_reader.text import LINE_BREAK
from aspose.words_foss import light_document_model as ldm
from aspose.words_foss.model.enums import FossStyleIdentifier, FossStyleType


_HORZ_SPEC = {1: "center", 2: "right"}
# Floating table position (MS-DOC sprmTDxaAbs / sprmTDyaAbs: XAS / YAS alignment codes; sprmTPc anchors)
# → w:tblpPr tokens.
_XAS_SPEC = {-4: "center", -8: "right", -12: "inside", -16: "outside"}
_YAS_SPEC = {-4: "top", -8: "center", -12: "bottom", -16: "inside", -20: "outside"}
_PC_VERT_ANCHOR = {0: "margin", 1: "page", 2: "text"}
_PC_HORZ_ANCHOR = {0: "text", 1: "margin", 2: "page"}
# Run text cleanup in a cell: no cell mark or NUL (not legal XML); a paragraph mark inside the cell range is
# a line break, as is a DOC line break (0x0B); a column break (0x0E) is dropped.  A page break (0x0C) stays
# "\f" in its run, as the DOCX reader keeps ``<w:br w:type="page"/>`` in a cell.
_NOT_CELL_TEXT = {0x07: None, 0x00: None, 0x0D: "\n", **LINE_BREAK}


# DOC border order → LDM border slot (BorderType: 0 bottom, 1 left, 2 right, 3 top, 4 horizontal, 5 vertical,
# 6 diagonal down, 7 diagonal up).  Table (sprmTTableBorders): top, left, bottom, right, insideH, insideV; cell
# (TC80 + sprmTSetBrc): top, left, bottom, right, tl2br, tr2bl; paragraph: top, left, bottom, right, between
# (bar has no LDM slot).
_DOC_BORDER_SLOTS = (3, 1, 0, 2, 4, 5)
_DOC_CELL_BORDER_SLOTS = (3, 1, 0, 2, 6, 7)
DOC_PARA_BORDER_SLOTS = (3, 1, 0, 2, 4)


def ldm_borders(doc_borders: list, slots: tuple = _DOC_BORDER_SLOTS) -> list[ldm.FossBorder]:
    """LDM border slots from DOC-ordered border tuples (brcType, width pt, color, space pt).

    None = not set (empty border); brcType 0 = set to no border, kept as an explicit "none" (is_visible False)
    so that it hides the border it overrides (the table's for a cell, the style's for a paragraph).
    """
    used = [(slot, brc) for slot, brc in zip(slots, doc_borders) if brc is not None]
    out = [ldm.FossBorder() for _ in range(max(slots[: len(doc_borders)], default=-1) + 1)]
    for slot, (brc_type, width_pt, color_str, dpt_space) in used:
        out[slot] = ldm.FossBorder(
            line_style=brc_type, line_width=width_pt, color=color_str, distance_from_text=float(dpt_space),
            is_visible=brc_type != 0,
        )
    return out


class DocTableBuilderMixin:
    """Mixin that adds table-building helpers to the DOC reader."""

    def _table_regions(self, end: int) -> list[tuple[int, int]]:
        """CP ranges of the tables before *end*.

        A table is a run of consecutive paragraphs with sprmPFInTable (MS-DOC: every paragraph of a cell and
        every row end has it, the paragraphs around a table do not), whatever marks end them.
        """
        regions: list[tuple[int, int]] = []
        prev_in_table = False
        for s, e, props in self._para_props:
            if e > end:
                break
            if props.in_table:
                start = regions.pop()[0] if prev_in_table else s
                regions.append((start, e))
            prev_in_table = props.in_table
        # Without a cell mark there is nothing to build a table from.
        return [(s, e) for s, e in regions if "\x07" in self._text[s:e]]

    def _build_ldm_table(self, start: int, end: int) -> ldm.FossTable:
        """Build the table of the region [*start*, *end*) (see :meth:`_table_regions`)."""
        return self._table_from_paragraphs([p for p in self._para_props if start <= p[0] < end], 1)

    def _table_from_paragraphs(self, paras: list[tuple[int, int, ParaProps]], depth: int) -> ldm.FossTable:
        """Build the table of *depth* from its paragraphs (CP range with the end mark, properties).

        At depth 1 ``\x07`` closes a cell and sprmPFTtp a row; deeper the marks are ``\r`` and
        sprmPFInnerTableCell / sprmPFInnerTtp tell what they close (MS-DOC 2.4.3).  A run of deeper
        paragraphs is a table nested in the current cell.
        """
        tbl = ldm.FossTable()
        row_ends: list[ParaProps] = []
        row = ldm.FossRow()
        cell = ldm.FossCell()

        for is_nested, group in groupby(paras, key=lambda p: p[2].table_depth > depth):
            if is_nested:
                nested = list(group)
                cell.children.append(self._table_from_paragraphs(nested, min(p[2].table_depth for p in nested)))
                continue
            for s, e, props in group:
                if depth == 1:
                    ends_row, ends_cell = props.is_table_terminator, self._text[e - 1] == "\x07"
                else:
                    ends_row, ends_cell = props.is_inner_table_terminator, props.is_inner_cell_end
                if not ends_row:
                    cell.children.append(self._cell_paragraph(s, e))
                    if not ends_cell:
                        continue
                if cell.children:
                    row.cells.append(cell)
                    cell = ldm.FossCell()
                if ends_row and row.cells:
                    tbl.rows.append(row)
                    row_ends.append(props)
                    row = ldm.FossRow()

        # Damaged text: the last cell / row has no end mark.
        if cell.children:
            row.cells.append(cell)
        if row.cells:
            tbl.rows.append(row)

        self._apply_table_row_props(tbl, row_ends)
        return tbl

    def _cell_paragraph(self, start: int, end: int) -> ldm.FossParagraph:
        """Build a cell's paragraph [*start*, *end*) (paragraph / cell mark included) like a body one."""
        para = self._build_ldm_paragraph(start, end - 1, _NOT_CELL_TEXT)
        self._place_shapes(para, start, end - 1)
        return para

    def _build_ldm_table_from_text_legacy(self, p_start: int, p_end: int) -> tuple[ldm.FossTable, str]:
        """Plain ``\x07`` segmentation of the paragraph [*p_start*, *p_end*) for text without PFInTable.

        Returns the table and the text after its last row.
        """
        tbl = ldm.FossTable()
        current_row: list[tuple[int, int]] = []
        pos = p_start
        for seg in self._text[p_start:p_end].split("\x07"):
            if seg:
                current_row.append((pos, pos + len(seg) + 1))
            elif current_row:
                tbl.rows.append(ldm.FossRow(cells=[
                    ldm.FossCell(children=[self._cell_paragraph(s, e)]) for s, e in current_row
                ]))
                current_row = []
            pos += len(seg) + 1

        trailing = self._text[current_row[0][0]:p_end] if current_row else ""
        row_ends = [props for s, _e, props in self._para_props
                    if p_start <= s < p_end and props.is_table_terminator]
        self._apply_table_row_props(tbl, row_ends)
        return tbl, trailing

    def _apply_table_row_props(self, tbl: ldm.FossTable, row_ends: list[ParaProps]) -> None:
        """Apply the table SPRMs of the row-end paragraphs (*row_ends*, one per row) to the LDM table."""
        if not tbl.rows or not row_ends:
            return

        row_sprms_list = [parse_table_row_sprms(props._raw_grpprl or b"") for props in row_ends]
        style_istd = next((props.table_istd for props in row_ends if props.table_istd >= 0), -1)

        first_tp = row_sprms_list[0]

        if first_tp.table_width > 0:
            tbl.preferred_width = ldm.FossPreferredWidth.from_points(first_tp.table_width)
        elif first_tp.has_positioning and first_tp.cell_widths:
            total_width = sum(first_tp.cell_widths)
            if total_width > 0:
                tbl.preferred_width = ldm.FossPreferredWidth.from_points(total_width)

        if first_tp.jc in (0, 1, 2):  # FossTable.alignment = TableAlignment: 0 left, 1 center, 2 right
            tbl.alignment = first_tp.jc

        if first_tp.has_positioning:
            tbl.text_wrapping = 1
            attrs: dict[str, str] = {}
            if first_tp.dxa_from_text:
                attrs["leftFromText"] = str(first_tp.dxa_from_text)
            if first_tp.dxa_from_text_right:
                attrs["rightFromText"] = str(first_tp.dxa_from_text_right)
            if first_tp.tblp_y in _YAS_SPEC:
                attrs["tblpYSpec"] = _YAS_SPEC[first_tp.tblp_y]
            elif first_tp.tblp_y:
                attrs["tblpY"] = str(first_tp.tblp_y)
            # sprmTPc (TPC operand as PositionCodeOperand): pcVert in bits 4-5, pcHorz in bits 6-7.
            attrs["vertAnchor"] = _PC_VERT_ANCHOR.get((first_tp.tpc >> 4) & 0x03, "text")
            attrs["horzAnchor"] = _PC_HORZ_ANCHOR.get((first_tp.tpc >> 6) & 0x03, "margin")
            if first_tp.tblp_x in _XAS_SPEC:
                attrs["tblpXSpec"] = _XAS_SPEC[first_tp.tblp_x]
            elif first_tp.tblp_x:
                attrs["tblpX"] = str(first_tp.tblp_x)
            elif first_tp.horz_pos in _HORZ_SPEC:
                attrs["tblpXSpec"] = _HORZ_SPEC[first_tp.horz_pos]
            tbl._tblp_pr_attrs = attrs

        # The table's style: sprmTIstd, without it the default table style ("Normal Table").
        if style_istd < 0:
            style_istd = self._default_table_istd()
        style = self._style_data.get(style_istd)
        default_padding: dict[str, float] = {}
        if style is not None and style.stk == FossStyleType.TABLE:
            tbl.style_name = style.name
            for sd in reversed(self._get_style_chain(style_istd)):
                default_padding.update(sd.default_padding)
        default_padding.update(first_tp.default_padding)

        # Table-level default cell margins (sprmTCellPaddingDefault → tblCellMar), direct over the style chain.
        # Mirror the DOCX reader: keep the default on the table *and* cascade
        # it onto every cell so a DOC and the equivalent DOCX yield the same
        # effective per-cell padding in the LDM.
        if first_tp.cell_spacing:
            tbl.allow_cell_spacing = True
            tbl.cell_spacing = first_tp.cell_spacing
        for side, value in default_padding.items():
            setattr(tbl, f"{side}_padding", value)
        default_sides = ("left", "right", "top", "bottom")

        for row_idx, row in enumerate(tbl.rows):
            tp = row_sprms_list[row_idx] if row_idx < len(row_sprms_list) else first_tp
            for cell in row.cells:
                cf = cell.cell_format
                for side in default_sides:
                    setattr(cf, f"{side}_padding", getattr(tbl, f"{side}_padding"))
            # Per-cell margin overrides (sprmTCellPadding → tcMar).
            for itc_first, itc_lim, sides in tp.cell_padding:
                for cell_idx in range(itc_first, min(itc_lim, len(row.cells))):
                    cf = row.cells[cell_idx].cell_format
                    for side, value in sides.items():
                        setattr(cf, f"{side}_padding", value)
            if tp.borders:
                row.row_format.borders = ldm_borders(tp.borders)
            rf = row.row_format
            if tp.row_height:
                # sprmTDyaRowHeight sign → HeightRule (0 at least, 1 exactly), as the DOCX reader maps w:hRule.
                rf.height, rf.height_rule = abs(tp.row_height), (1 if tp.row_height < 0 else 0)
            rf.allow_break_across_pages = not tp.cant_split
            rf.heading_format = tp.table_header
            for cell_idx, cell in enumerate(row.cells):
                cf = cell.cell_format
                if cell_idx < len(tp.cell_widths):
                    cf.width = tp.cell_widths[cell_idx]
                if cell_idx < len(tp.cell_borders) and any(tp.cell_borders[cell_idx]):
                    cf.borders = ldm_borders(tp.cell_borders[cell_idx], _DOC_CELL_BORDER_SLOTS)
                if cell_idx < len(tp.cell_shading) and tp.cell_shading[cell_idx]:
                    cf.shading = ldm.FossShading(background_pattern_color=tp.cell_shading[cell_idx])

    def _default_table_istd(self) -> int:
        """istd of the built-in "Normal Table" style, -1 when the style sheet has none (before Word 2000)."""
        return next(
            (istd for istd, sd in self._style_data.items()
             if sd.sti == FossStyleIdentifier.TABLE_NORMAL and sd.stk == FossStyleType.TABLE),
            -1,
        )
