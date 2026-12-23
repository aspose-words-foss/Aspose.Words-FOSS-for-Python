from __future__ import annotations
from aspose.foundation.base import convertutilcore, debug
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.formatting.icellattrsource import ICellAttrSource
    from aspose.words_foss.model.drawing.shapeadaptor import ShapeAdaptor
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    ShapeAdaptor = _lazy_import(globals(), 'ShapeAdaptor', 'aspose.words_foss.model.drawing.shapeadaptor', 'ShapeAdaptor')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')

MaxTableWidthTwips: int = int(6000 * convertutilcore.TwipsPerPoint)


def get_cell_border_twips(cell: Cell, borderAttrKey: int) -> int:

    border = cell.fetch_cell_attr(borderAttrKey)
    conflicting_border = get_conflicting_border(cell, borderAttrKey)
    border = Border.get_winning_border(border, conflicting_border)

    # Cannot use border.BorderWidth as it returns 0.25 for zero width.
    points = Border.get_actual_width(border.line_style, float(border.line_width))
    twips = convertutilcore.point_to_twip(points)

    # The above logic may not work correctly for borders like 0.125pt.
    # Assertion below fires for Test23326 and some other tests.
    # I've submitted WORDSNET-26272 for the issue.

    return twips


def get_cell_borders_and_padding_twips(cell: Cell) -> int:
    left_border = get_left_border_twips(cell)
    left_padding = resolved_left_padding(cell)

    right_border = get_right_border_twips(cell)
    right_padding = resolved_right_padding(cell)

    border_width = left_border + right_border
    padding_width = left_padding + right_padding

    # C# integer division truncates toward zero.
    half_border_width = border_width // 2 if border_width >= 0 else -((-border_width) // 2)

    # Without cell spacing, half of the border is included in the cell minimum.
    # With cell spacing, full border width is included.
    border_and_padding = (padding_width + border_width
                          if cell.parent_table.allow_cell_spacing
                          else max(padding_width, half_border_width))

    return border_and_padding


def get_cell_spacing_width_delta(cell: Cell) -> int:
    half_spacing = cell.parent_row.cell_spacing

    # Parent cell spacing depends on cell position in a row.
    # Half of the actual table spacing is stored in the model.
    delta = half_spacing * 2

    is_in_leftmost_column = cell.previous_cell is None
    if is_in_leftmost_column:
        delta += half_spacing

    is_in_rightmost_column = cell.next_cell is None
    if is_in_rightmost_column:
        delta += half_spacing

    return delta


def get_conflicting_border(cell: Cell, borderAttrKey: int) -> Border:

    # The logic is not needed for tables with cell spacing (adjacent borders do not conflict).
    if cell.parent_row is not None and cell.parent_table is not None and cell.parent_table.allow_cell_spacing:
        return Border.Empty

    # Horizontal cell merges are handled by the caller.
    if borderAttrKey == cellattr.BorderLeft:
        conflicting_border_attr = cellattr.BorderRight
        adjacent_cell = cell.previous_cell
    elif borderAttrKey == cellattr.BorderRight:
        conflicting_border_attr = cellattr.BorderLeft
        adjacent_cell = cell.next_cell
    else:
        return Border.Empty

    # Do not resolve conflicts with merged cells.
    if adjacent_cell is None:
        return Border.Empty

    conflicting_border = adjacent_cell.fetch_cell_attr(conflicting_border_attr)
    return conflicting_border


def get_container_width_delta_impl(table: Table, useLegacyLogic: bool) -> int:
    first_cell = table.first_row.first_cell
    left_border_twips = get_left_border_twips(first_cell)
    left_border_twips_half = mathutil.divide(left_border_twips, 2)
    left_padding = resolved_left_padding(first_cell)

    last_cell = get_last_cell(table.first_row)
    right_border_twips = get_right_border_twips(last_cell)
    right_border_twips_half = mathutil.divide(right_border_twips, 2)
    right_padding = resolved_right_padding(last_cell)

    spacing_delta_legacy = get_spacing_delta_legacy(table, left_border_twips, right_border_twips)

    if table.is_nested:
        # Outer part of the nested table borders do not overlap the container cell margins/borders.
        delta = -(left_border_twips_half + right_border_twips_half)

        # Container border and margins decrease the available width.
        parent_cell = table.first_non_markup_parent_node
        parent_padding_sum = resolved_left_padding(parent_cell) + resolved_right_padding(parent_cell)
        parent_border_sum = get_left_border_twips(parent_cell) + get_right_border_twips(parent_cell)
        parent_border_half_sum = mathutil.divide(parent_border_sum, 2)

        if useLegacyLogic:
            delta += spacing_delta_legacy
        else:
            delta -= get_cell_spacing_width_delta(parent_cell)

        use_new_spacing_logic = parent_cell.parent_table.allow_cell_spacing and not useLegacyLogic
        if use_new_spacing_logic:
            delta -= parent_padding_sum + parent_border_sum
        else:
            delta -= max(parent_padding_sum, parent_border_half_sum)
    else:
        # Word positions a table slightly extended to margins in compatibility mode.
        # In 2013 mode, borders are inside the container, so the table width is reduced.
        if table.document.doc_pr.CompatibilityOptions.is_word_2013_or_later_compatible:
            delta = -(left_border_twips_half + right_border_twips_half)
        else:
            use_new_spacing_logic = table.allow_cell_spacing and not useLegacyLogic
            if use_new_spacing_logic:
                delta = (table.first_row.cell_spacing * 4 + left_padding + right_padding
                         + left_border_twips + right_border_twips)
            else:
                delta = max(left_border_twips_half, left_padding) + max(right_border_twips_half, right_padding)

            if useLegacyLogic:
                delta += spacing_delta_legacy

    # Table indent squeezes the table width when it does not fit into container.
    delta -= convertutilcore.point_to_twip(table.left_indent)

    delta += get_shape_container_width_adjustment_twips(table)

    return delta


def get_container_width_delta_legacy(table: Table) -> int:
    useLegacyLogic = True
    return get_container_width_delta_impl(table, useLegacyLogic)


def get_horizontal_merge_span(cell: Cell) -> int:
    span = 0
    next_cell = cell
    while True:
        span += next_cell.cell_pr.grid_span
        next_cell = next_cell.next_cell
        if not (next_cell is not None and next_cell.cell_pr.horizontal_merge == CellMerge.Previous):
            break

    return span


def get_last_cell(row: Row) -> Cell:
    last = row.last_cell
    while last is not None and last.cell_pr.horizontal_merge == CellMerge.Previous:
        last = last.previous_cell

    return last


def get_left_border_twips(cell: Cell) -> int:
    # TestJira16768 passes null here when validating a table with no cells in row 1.
    if cell is None:
        return 0

    is_merged_to_previous = (cell.cell_pr.horizontal_merge == CellMerge.Previous
                             and cell.previous_cell is not None
                             and cell.previous_cell.cell_pr.horizontal_merge != CellMerge.None_)

    # So, left border will be returned only for the first-in merge cell.
    if is_merged_to_previous:
        return 0
    return get_cell_border_twips(cell, cellattr.BorderLeft)


def get_max_allowed_width_from_container(table: Table, containerWidthDelta: int) -> int:
    from aspose.words_foss.model.tablelayout.tablelayouter import TableLayouter

    # An unnecessary conversion twips->points->twips here may possibly be a source of a minor inaccuracy.
    container_width = convertutilcore.point_to_twip(
        TableLayouter.get_container_width(table.first_non_markup_parent_node))
    # The result may be negative, but as the caller might add indent for pct tables, it should not be set to 0.
    return container_width + containerWidthDelta


def get_max_allowed_width_resolve_tblw_pct(table: Table) -> int:
    container_width_delta = get_container_width_delta_legacy(table)
    table_width = get_max_allowed_width_from_container(table, container_width_delta)

    # Resolve tblw in percent units.
    if table.preferred_width.is_percent and table.preferred_width.value_raw > 0:
        # WORDSNET-19625 Add back table indent for calculation of table preferred width in percent units.
        table_width += convertutilcore.point_to_twip(table.left_indent)
        table_width = round(table_width * table.preferred_width.value / 100.0)

    table_width = min(table_width, MaxTableWidthTwips)
    table_width = max(table_width, convertutilcore.MinSizeTwip)
    return table_width


def get_padding_and_border_width(cellAttrSource: ICellAttrSource) -> float:
    left_border = cellAttrSource.fetch_cell_attr(cellattr.BorderLeft)
    right_border = cellAttrSource.fetch_cell_attr(cellattr.BorderRight)

    left_padding = convertutilcore.twip_to_point(int(cellAttrSource.fetch_cell_attr(cellattr.LeftPadding)))
    right_padding = convertutilcore.twip_to_point(int(cellAttrSource.fetch_cell_attr(cellattr.RightPadding)))

    return left_padding + right_padding + left_border.border_width + right_border.border_width


def get_right_border_twips(cell: Cell) -> int:
    # TestJira16768 passes null here when validating a table with no cells in row 1.
    if cell is None:
        return 0

    # TestBorderConflictB() shows that for a series of horizontally merged cells,
    # right border from the last-in-merge cell is used.
    last_in_merge = cell
    if cell.cell_pr.horizontal_merge != CellMerge.None_:
        next_cell = last_in_merge.next_cell
        while next_cell is not None and next_cell.cell_pr.horizontal_merge == CellMerge.Previous:
            last_in_merge = next_cell
            next_cell = next_cell.next_cell

    # This will return the right border of the last-in-merge cell for any of the merged cells.
    return get_cell_border_twips(last_in_merge, cellattr.BorderRight)


def get_shape_container_width_adjustment_twips(table: Table) -> int:
    # Shape container width is only adjusted for table having tblw in percent units.
    if not table.preferred_width.is_percent:
        return 0

    table_container = table.first_meaningful_parent_node
    if table_container.node_type != NodeType.Shape:
        return 0

    # The adjustment is only needed for shapes that cannot grow to accommodate contents.
    shape_adaptor = ShapeAdaptor(table_container)
    if shape_adaptor.wrap_mode == TextBoxWrapMode.None_:
        return 0

    # MS Word seems to add 15 twips to the text box width in compatibility mode.
    MAGICAL_15_TWIPS = 15
    is_in_2013_mode = (table_container.document is not None
                       and table_container.document.doc_pr.CompatibilityOptions.is_word_2013_or_later_compatible)
    is_nested_in_table_cell = table_container.get_ancestor(NodeType.Cell) is not None
    # It seems, 15 twips are still used in 2013 mode for nested shapes.
    add_magical_twips = (not is_in_2013_mode) or is_nested_in_table_cell
    return MAGICAL_15_TWIPS if add_magical_twips else 0


def get_spacing_delta_legacy(table: Table, leftBorderWidth: int, rightBorderWidth: int) -> int:
    spacing = table.first_row.table_pr.cell_spacing.value_raw
    if spacing != 0:
        return leftBorderWidth + rightBorderWidth + spacing * 4
    return 0


def get_total_border_and_spacing_width(table: Table) -> float:
    if table.rows.count == 0:
        return 0.0

    # Getting inherited attribute this way we avoid to create inherited borders.
    first_row = table.first_row
    left_border = first_row.fetch_row_attr(tableattr.BorderLeft)
    right_border = first_row.fetch_row_attr(tableattr.BorderRight)

    return (left_border.border_width + right_border.border_width
            + table.cell_spacing * (table.get_column_count() + 1))


def resolved_left_padding(cell: Cell) -> int:
    if cell is None:
        return 0

    return int(cell.fetch_cell_attr(cellattr.LeftPadding))


def resolved_right_padding(cell: Cell) -> int:
    if cell is None:
        return 0

    return int(cell.fetch_cell_attr(cellattr.RightPadding))