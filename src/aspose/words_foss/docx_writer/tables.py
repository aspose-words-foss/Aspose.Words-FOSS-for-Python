"""Table (``<w:tbl>``) rendering — rows, cells, borders, shading."""

from bisect import bisect_right
from itertools import accumulate
from typing import Mapping, Optional

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss._visible_runs import cell_blocks
from aspose.words_foss.model.enums.table import FossPreferredWidthType as _PWT

from aspose.words_foss.docx_writer.bookmarks import BookmarkState
from aspose.words_foss.docx_writer.drawing import ImageRenderState
from aspose.words_foss.docx_writer.constants import (
    ALIGNMENT_VAL,
    LINE_STYLE_VAL,
    pt_to_eighths,
    pt_to_twips,
)
from aspose.words_foss.docx_writer.paragraphs import render_paragraph
from aspose.words_foss.docx_writer.runs import color_to_hex
from aspose.words_foss.docx_writer.xml_utils import el

_EMPTY_NUM_ID_MAP: Mapping[int, int] = {}

# Border slot indices matching :class:`BorderType` (0..7):
# 0=Bottom, 1=Left, 2=Right, 3=Top, 4=Horizontal (insideH / between),
# 5=Vertical (insideV), 6=DiagonalDown (tl2br), 7=DiagonalUp (tr2bl).
_SLOT_BOTTOM, _SLOT_LEFT, _SLOT_RIGHT, _SLOT_TOP = 0, 1, 2, 3
_SLOT_HORIZONTAL, _SLOT_VERTICAL = 4, 5
_SLOT_DIAG_DOWN, _SLOT_DIAG_UP = 6, 7

# Side-name → slot-index, in OOXML CT_TblBorders / CT_TcBorders schema
# order (top, left, bottom, right, insideH, insideV [, tl2br, tr2bl]).
_TBL_BORDER_SIDES: tuple[tuple[str, int], ...] = (
    ("top", _SLOT_TOP),
    ("left", _SLOT_LEFT),
    ("bottom", _SLOT_BOTTOM),
    ("right", _SLOT_RIGHT),
    ("insideH", _SLOT_HORIZONTAL),
    ("insideV", _SLOT_VERTICAL),
)
_TC_BORDER_SIDES: tuple[tuple[str, int], ...] = _TBL_BORDER_SIDES + (
    ("tl2br", _SLOT_DIAG_DOWN),
    ("tr2bl", _SLOT_DIAG_UP),
)
_VERT_ALIGN_VAL = {0: "top", 1: "center", 2: "bottom"}
_VERT_MERGE_VAL = {0: None, 1: "restart", 2: "continue"}


def _border_element(name: str, border: ldm.FossBorder) -> str:
    val = LINE_STYLE_VAL.get(border.line_style, "none")
    sz = pt_to_eighths(border.line_width) if border.line_width else 0
    color = color_to_hex(border.color) or "auto"
    space = int(border.distance_from_text) if border.distance_from_text else 0
    attrs: dict[str, object] = {
        "w:val": val, "w:sz": sz, "w:space": space, "w:color": color,
    }
    if border.shadow:
        attrs["w:shadow"] = "1"
    return el(f"w:{name}", attrs)


def _is_empty_border(border: ldm.FossBorder) -> bool:
    if not border.is_visible:
        # Explicit ``w:val="none"`` suppresses an inherited (style) border;
        # it must be emitted, not skipped.
        return False
    return border.line_style == 0 and border.line_width == 0.0


def _by_slot(
    borders: list[ldm.FossBorder],
    pairs: tuple[tuple[str, int], ...],
) -> list[str]:
    """Emit ``<w:NAME>`` elements aligned to the BorderType slot list.

    Each pair is ``(side-name, slot-index)`` from
    :data:`BORDER_SLOTS`.  Slots beyond the supplied list — or those
    carrying an empty Border — are omitted so the resulting XML stays
    minimal and the reader round-trips back to the same trimmed
    ``_empty_borders`` shape.
    """
    if not borders:
        return []
    out: list[str] = []
    for side, slot in pairs:
        if slot >= len(borders):
            continue
        border = borders[slot]
        if _is_empty_border(border):
            continue
        out.append(_border_element(side, border))
    return out


def _table_borders(borders: list[ldm.FossBorder]) -> str:
    sides = _by_slot(borders, _TBL_BORDER_SIDES)
    return el("w:tblBorders", None, sides) if sides else ""


def _cell_borders(borders: list[ldm.FossBorder]) -> str:
    sides = _by_slot(borders, _TC_BORDER_SIDES)
    return el("w:tcBorders", None, sides) if sides else ""


def _preferred_width_attrs(pw: ldm.FossPreferredWidth) -> dict[str, object]:
    """Convert a :class:`PreferredWidth` into OOXML ``w:tblW`` / ``w:tcW``
    attributes (``w:w`` + ``w:type``).
    """
    if pw.type == _PWT.PERCENT:
        return {"w:w": int(round(pw.value * 50.0)), "w:type": "pct"}
    if pw.type == _PWT.POINTS:
        return {"w:w": pt_to_twips(pw.value), "w:type": "dxa"}
    return {"w:w": 0, "w:type": "auto"}


def _render_tblW(pw: ldm.FossPreferredWidth) -> str:
    """Render ``<w:tblW>`` from a :class:`PreferredWidth`."""
    return el("w:tblW", _preferred_width_attrs(pw))


def _render_tcMar(fmt: ldm.FossCellFormat) -> str:
    """Build a ``<w:tcMar>`` for the cell's per-side padding.

    OOXML schema (CT_TcMar) accepts ``top`` / ``left`` / ``bottom`` /
    ``right`` children, each carrying ``w:w`` (twips) + ``w:type="dxa"``.
    Only sides with a non-zero LDM value are emitted so cells without
    custom padding don't get a noisy element.
    """
    sides: list[tuple[str, float]] = [
        ("w:top", fmt.top_padding),
        ("w:left", fmt.left_padding),
        ("w:bottom", fmt.bottom_padding),
        ("w:right", fmt.right_padding),
    ]
    children = [
        el(side, {"w:w": pt_to_twips(value), "w:type": "dxa"}) for side, value in sides if value
    ]
    if not children:
        return ""
    return el("w:tcMar", None, children)


def _tcPr(cell: ldm.FossCell, grid_span: int = 1) -> str:
    """Build a ``<w:tcPr>`` honouring the OOXML schema order.

    ``CT_TcPrBase`` requires:
    cnfStyle → tcW → gridSpan → hMerge → vMerge → tcBorders → shd →
    noWrap → tcMar → textDirection → tcFitText → vAlign → hideMark →
    headers.
    """
    fmt = cell.cell_format
    children: list[str] = []

    # ``<w:cnfStyle>`` is the *first* child of CT_TcPrBase — emitting it
    # last produced a schema-invalid order that Word flags as document
    # corruption (other parsers accept it silently).
    if fmt.conditional_style:
        children.append(el("w:cnfStyle", {"w:val": fmt.conditional_style.to_val()}))

    # Always emit <w:tcW/> — Word / Aspose fixtures carry it on every
    # cell, falling back to ``w:type="auto"`` when no explicit width.
    if fmt.width > 0:
        children.append(
            el("w:tcW", {"w:w": pt_to_twips(fmt.width), "w:type": "dxa"})
        )
    else:
        children.append(el("w:tcW", _preferred_width_attrs(fmt.preferred_width)))

    if grid_span > 1:
        children.append(el("w:gridSpan", {"w:val": grid_span}))

    if fmt.horizontal_merge == 1:
        children.append(el("w:hMerge", {"w:val": "restart"}))
    elif fmt.horizontal_merge == 2:
        children.append(el("w:hMerge", {"w:val": "continue"}))

    vert_merge = _VERT_MERGE_VAL.get(fmt.vertical_merge)
    if vert_merge is not None:
        children.append(el("w:vMerge", {"w:val": vert_merge}))

    borders = _cell_borders(fmt.borders)
    if borders:
        children.append(borders)

    shading_hex = color_to_hex(fmt.shading.background_pattern_color)
    if shading_hex:
        children.append(
            el(
                "w:shd",
                {"w:val": "clear", "w:color": "auto", "w:fill": shading_hex},
            )
        )
    elif fmt.shading.background_pattern_color:
        # Non-hex sentinel ("auto") — re-emit verbatim so the reader
        # recovers the same string instead of dropping the field to "".
        children.append(
            el(
                "w:shd",
                {
                    "w:val": "clear",
                    "w:color": "auto",
                    "w:fill": fmt.shading.background_pattern_color,
                },
            )
        )

    if not fmt.wrap_text:
        children.append(el("w:noWrap"))

    tcMar = _render_tcMar(fmt)
    if tcMar:
        children.append(tcMar)

    if fmt.orientation != 0:
        td_val = {1: "btLr", 2: "tbRl", 3: "lrTbV", 4: "tbRlV", 5: "tbLrV"}.get(
            fmt.orientation, ""
        )
        if td_val:
            children.append(el("w:textDirection", {"w:val": td_val}))

    valign = _VERT_ALIGN_VAL.get(fmt.vertical_alignment)
    if valign and valign != "top":
        children.append(el("w:vAlign", {"w:val": valign}))

    if not children:
        return ""
    return el("w:tcPr", None, children)


def _render_cell(
    cell: ldm.FossCell,
    rels: dict,
    *,
    grid_span: int = 1,
    num_id_map: Mapping[int, int] = _EMPTY_NUM_ID_MAP,
    image_state: Optional[ImageRenderState] = None,
    bookmark_state: Optional[BookmarkState] = None,
    style_pf_map: Optional[Mapping[str, ldm.FossParagraphFormat]] = None,
    style_id_map: Optional[Mapping[str, str]] = None,
    style_font_map: Optional[Mapping[str, ldm.FossFont]] = None,
) -> str:
    """Render a single LDM cell.

    OOXML allows tables to nest inside cells (``w:tc/w:tbl``); they are
    emitted in order with the cell's paragraphs.  Per the spec the cell
    must end with a paragraph, so a synthetic empty ``<w:p>`` is appended
    when its last block is a nested table.
    """
    children: list[str] = []
    tcPr = _tcPr(cell, grid_span)
    if tcPr:
        children.append(tcPr)

    blocks = cell_blocks(cell)
    for block in blocks:
        render = render_table if isinstance(block, ldm.FossTable) else render_paragraph
        children.append(
            render(
                block,
                rels,
                num_id_map=num_id_map,
                image_state=image_state,
                bookmark_state=bookmark_state,
                style_pf_map=style_pf_map,
                style_id_map=style_id_map,
                style_font_map=style_font_map,
            )
        )

    # OOXML requires every w:tc to end with a w:p.  Append a placeholder
    # paragraph after a trailing nested table, or as the only child if
    # the cell is empty.
    if not blocks or isinstance(blocks[-1], ldm.FossTable):
        children.append(el("w:p"))
    return el("w:tc", None, children)


def _trPr(row: ldm.FossRow, grid_after: int = 0) -> str:
    """Build a ``<w:trPr>`` honouring the OOXML schema order.

    ``CT_TrPrBase`` requires:
    cnfStyle → divId → gridBefore → gridAfter → wBefore → wAfter →
    cantSplit → trHeight → tblHeader → tblCellSpacing → jc → hidden.
    """
    fmt = row.row_format
    children: list[str] = []
    # ``<w:cnfStyle>`` is the *first* child of CT_TrPrBase — emitting it
    # last produced a schema-invalid order that Word flags as document
    # corruption (other parsers accept it silently).
    if fmt.conditional_style:
        children.append(el("w:cnfStyle", {"w:val": fmt.conditional_style.to_val()}))
    if grid_after:
        children.append(el("w:gridAfter", {"w:val": grid_after}))
    if not fmt.allow_break_across_pages:
        children.append(el("w:cantSplit"))
    if fmt.height > 0:
        rule = {0: "atLeast", 1: "exact", 2: "auto"}.get(fmt.height_rule, "atLeast")  # HeightRule
        children.append(el("w:trHeight", {"w:val": pt_to_twips(fmt.height), "w:hRule": rule}))
    if fmt.heading_format:
        children.append(el("w:tblHeader"))
    if not children:
        return ""
    return el("w:trPr", None, children)


def _render_row(
    row: ldm.FossRow,
    rels: dict,
    *,
    grid_spans: list[int],
    grid_after: int = 0,
    num_id_map: Mapping[int, int] = _EMPTY_NUM_ID_MAP,
    image_state: Optional[ImageRenderState] = None,
    bookmark_state: Optional[BookmarkState] = None,
    style_pf_map: Optional[Mapping[str, ldm.FossParagraphFormat]] = None,
    style_id_map: Optional[Mapping[str, str]] = None,
    style_font_map: Optional[Mapping[str, ldm.FossFont]] = None,
) -> str:
    children: list[str] = []
    # CT_Row order: tblPrEx (0), trPr (1), tc (2+).
    if not row.preferred_width.is_auto:
        children.append(
            el("w:tblPrEx", None, _render_tblW(row.preferred_width))
        )
    trPr = _trPr(row, grid_after)
    if trPr:
        children.append(trPr)
    for c, grid_span in zip(row.cells, grid_spans):
        children.append(
            _render_cell(
                c,
                rels,
                grid_span=grid_span,
                num_id_map=num_id_map,
                image_state=image_state,
                bookmark_state=bookmark_state,
                style_pf_map=style_pf_map,
                style_id_map=style_id_map,
                style_font_map=style_font_map,
            )
        )
    return el("w:tr", None, children)


def _tblPr(
    table: ldm.FossTable,
    *,
    style_id_map: Optional[Mapping[str, str]] = None,
) -> str:
    """Build a ``<w:tblPr>`` honouring the OOXML schema order.

    ``CT_TblPrBase`` requires:
    tblStyle → tblpPr → tblOverlap → bidiVisual → tblStyleRowBandSize →
    tblStyleColBandSize → tblW → jc → tblCellSpacing → tblInd →
    tblBorders → shd → tblLayout → tblCellMar → tblLook → tblCaption →
    tblDescription.

    ``style_id_map`` resolves ``table.style_name`` to the on-disk
    ``w:styleId`` the writer emitted for that style — without it a
    document carrying a table style whose source ``styleId`` was a
    short token like ``"-11"`` would end up with a ``<w:tblStyle
    w:val="-11"/>`` reference against a styles.xml that now declares
    the same style under a sanitized ``"ListTable1LightAccent1"`` id,
    leaving MS Word with a dangling reference it refuses to open.
    """
    children: list[str] = []
    if table.style_name:
        if style_id_map is not None:
            from aspose.words_foss.docx_writer.styles_part import _sanitize_style_id
            tbl_style_id = style_id_map.get(
                table.style_name,
                _sanitize_style_id(table.style_name.replace(" ", "")),
            )
        else:
            tbl_style_id = table.style_name
        children.append(el("w:tblStyle", {"w:val": tbl_style_id}))
    if table.text_wrapping:
        attrs = table._tblp_pr_attrs
        if attrs:
            children.append(el("w:tblpPr", {f"w:{k}": v for k, v in attrs.items()}))
    # Always emit <w:tblW/>; "Auto" round-trips as w:type="auto".
    children.append(_render_tblW(table.preferred_width))
    if table.alignment:
        val = ALIGNMENT_VAL.get(table.alignment)
        if val:
            children.append(el("w:jc", {"w:val": val}))
    if table.allow_cell_spacing and table.cell_spacing:
        children.append(
            el("w:tblCellSpacing", {"w:w": pt_to_twips(table.cell_spacing), "w:type": "dxa"})
        )
    if table.left_indent:
        children.append(
            el(
                "w:tblInd",
                {"w:w": pt_to_twips(table.left_indent), "w:type": "dxa"},
            )
        )

    if table.rows:
        tbl_borders = _table_borders(table.rows[0].row_format.borders)
        if tbl_borders:
            children.append(tbl_borders)

    margins: list[str] = []
    margin_map = {
        "top": table.top_padding,
        "left": table.left_padding,
        "bottom": table.bottom_padding,
        "right": table.right_padding,
    }
    for side, val in margin_map.items():
        # A table with a style holds the resolved margins: 0 must be written to override the style's.
        if val > 0 or table.style_name:
            margins.append(
                el(
                    f"w:{side}",
                    {"w:w": pt_to_twips(val), "w:type": "dxa"},
                )
            )
    if margins:
        children.append(el("w:tblCellMar", None, margins))
    if table.title:
        children.append(el("w:tblCaption", {"w:val": table.title}))
    if table.description:
        children.append(el("w:tblDescription", {"w:val": table.description}))

    if not children:
        return ""
    return el("w:tblPr", None, children)


def _grid(table: ldm.FossTable) -> tuple[list[int], list[tuple[list[int], int]]]:
    """Grid column widths (twips) and, for each row, the columns its cells span and those left after it."""
    rows = [[cell.cell_format.width for cell in row.cells] for row in table.rows]
    columns = [pt_to_twips(width) if width > 0 else 2400 for width in rows[0]] if rows else []
    unmerged = [([1] * len(row), 0) for row in rows]
    if any(width <= 0 for row in rows for width in row):
        return columns, unmerged
    edges = [[0, *map(pt_to_twips, accumulate(row))] for row in rows]
    lines = [0]
    for edge in sorted({edge for row in edges for edge in row}):
        # why: the same edge, rounded to whole twips in each row, differs by one at most
        if edge > lines[-1] + 1:
            lines.append(edge)
    places = [[bisect_right(lines, edge) for edge in row] for row in edges]
    spans = [[b - a for a, b in zip(row, row[1:])] for row in places]
    if any(span < 1 for row in spans for span in row):  # a cell narrower than the rounding
        return columns, unmerged
    if len(lines) - 1 != len(columns):
        columns = [b - a for a, b in zip(lines, lines[1:])]
    return columns, [(row, len(columns) - sum(row)) for row in spans]


def render_table(
    table: ldm.FossTable,
    rels: dict,
    *,
    num_id_map: Mapping[int, int] = _EMPTY_NUM_ID_MAP,
    image_state: Optional[ImageRenderState] = None,
    bookmark_state: Optional[BookmarkState] = None,
    style_pf_map: Optional[Mapping[str, ldm.FossParagraphFormat]] = None,
    style_id_map: Optional[Mapping[str, str]] = None,
    style_font_map: Optional[Mapping[str, ldm.FossFont]] = None,
) -> str:
    """Render a single LDM table to ``<w:tbl>...</w:tbl>``.

    The optional state args (``image_state`` / ``bookmark_state`` /
    ``style_pf_map`` / ``style_id_map`` / ``style_font_map``) thread
    through to every paragraph emitted from a cell so cells share the
    document-wide relationship counters and style maps.
    """
    children: list[str] = []
    tblPr = _tblPr(table, style_id_map=style_id_map)
    if tblPr:
        children.append(tblPr)
    columns, rows = _grid(table)
    children.append(el("w:tblGrid", None, [el("w:gridCol", {"w:w": width}) for width in columns]))
    for r, (grid_spans, grid_after) in zip(table.rows, rows):
        children.append(
            _render_row(
                r,
                rels,
                grid_spans=grid_spans,
                grid_after=grid_after,
                num_id_map=num_id_map,
                image_state=image_state,
                bookmark_state=bookmark_state,
                style_pf_map=style_pf_map,
                style_id_map=style_id_map,
                style_font_map=style_font_map,
            )
        )
    return el("w:tbl", None, children)
