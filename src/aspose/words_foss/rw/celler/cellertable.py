from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.rw.celler.cellertable_partial_part_1 import CellerTable_partial_part_1
from aspose.words_foss.model.tables.row import Row
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.words_foss.rw.celler.cellercell import CellerCell
    from aspose.words_foss.rw.celler.cellerrow import CellerRow
    from aspose.words_foss.rw.celler.cellertableoptions import CellerTableOptions
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tables.cellpr import CellPr
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.formatting import tableattr
else:
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    CellerCell = _lazy_import(globals(), 'CellerCell', 'aspose.words_foss.rw.celler.cellercell', 'CellerCell')
    CellerRow = _lazy_import(globals(), 'CellerRow', 'aspose.words_foss.rw.celler.cellerrow', 'CellerRow')
    CellerTableOptions = _lazy_import(globals(), 'CellerTableOptions', 'aspose.words_foss.rw.celler.cellertableoptions', 'CellerTableOptions')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.table import Table


def _row_slot(rows: list, index: int) -> int:
    if index < 0 or index >= len(rows):
        raise ArgumentOutOfRangeException("index")
    return index


def _cell_slot(cells: list, index: int) -> int:
    if index < 0 or index >= len(cells):
        raise IndexOutOfRangeException()
    return index


class CellerTable(CellerTable_partial_part_1):
    def __init__(self, tableNode: 'Table', options: CellerTableOptions = ..., /) -> None:
        if options is ...:
            options = CellerTableOptions.None_
        self.__table_node: 'Table' = tableNode
        self.__resolve_inherited_borders: bool = True
        self.__populate_empty_pad_borders: bool = False
        self.__resolve_inherited_paddings: bool = (options & CellerTableOptions.InheritedPadding) != 0
        self.__goto_merged_cells: bool = (options & CellerTableOptions.GotoMergedCells) != 0
        self.__table_left_visible: bool = False
        self.__table_right_visible: bool = False
        self.__table_top_visible: bool = False
        self.__table_bottom_visible: bool = False
        self.__table_horizontal_visible: bool = False
        self.__table_vertical_visible: bool = False
        self.__empty_border: Border = None
        self.__column_positions: SortedIntegerListGeneric[object] = SortedIntegerListGeneric()
        self.__rows: list[CellerRow] = []
        self.__cur_row_idx: int = 0
        self.__cur_col_idx: int = 0
        self.__has_row_without_misaligned_columns: bool = False
        self.__has_pad_cells: bool = False

        self.calc_column_positions()
        if self.column_count == 0:
            return

        self.create_cells()
        self.calc_cells_h()
        self.calc_cells_v()
        self.process_merged_rows()

        if self.__has_pad_cells:
            self.update_pad_cells_borders()

        self.mark_row_groups()

    @staticmethod
    def assign_cell_attr(dest: CellPr, destKey: int, src: CellPr, srcKey: int) -> bool:
        value = src.get_direct_attr(srcKey)
        result = value is not None
        if result:
            dest.set_attr(destKey, value)
        return result

    def calc_cells_h(self) -> None:
        for row_idx in range(len(self.__rows)):
            col_span = 1
            for col_idx in range(self.column_count - 1, -1, -1):
                row = self.__rows[_row_slot(self.__rows, row_idx)]
                cell = row.cells[_cell_slot(row.cells, col_idx)]
                merge = cell.cell_pr.horizontal_merge
                if merge in (CellMerge.First, CellMerge.None_):
                    cell.cell_pr.width = self.get_column_width(col_idx, col_span)
                    cell.col_span = col_span
                    col_span = 1
                elif merge == CellMerge.Previous:
                    col_span += 1
                else:
                    raise InvalidOperationException("Unknown CellMerge type.")

    def calc_cells_v(self) -> None:
        for col_idx in range(self.column_count):
            row_span = 1
            for row_idx in range(len(self.__rows) - 1, -1, -1):
                row = self.__rows[_row_slot(self.__rows, row_idx)]
                cell = row.cells[_cell_slot(row.cells, col_idx)]
                merge = cell.cell_pr.vertical_merge
                if merge in (CellMerge.First, CellMerge.None_):
                    cell.row_span = row_span
                    row_span = 1
                elif merge == CellMerge.Previous:
                    row_span += 1
                else:
                    raise InvalidOperationException("Unknown CellMerge type.")

    def calc_column_positions(self) -> None:
        row = self.__table_node.first_row
        while row is not None:
            x = CellerTable.get_row_left_origin(row)
            self.__column_positions[x] = None

            for cell in row.cells:
                x += CellerTable.get_cell_width(cell)
                self.__column_positions[x] = None

            row = row.next_row

    def calculate_merged_row_height(self) -> None:
        sum_merged_row_height: float = 0.0
        last_unmerged_row = self.__rows[_row_slot(self.__rows, 0)]
        for row in self.__rows:
            if row.is_merged:
                sum_merged_row_height += CellerTable.get_row_height_aproximate(row.row_node)
            else:
                if sum_merged_row_height > 0:
                    last_unmerged_row.merged_rows_height = (
                        sum_merged_row_height
                        + CellerTable.get_row_height_aproximate(last_unmerged_row.row_node)
                    )
                last_unmerged_row = row
                sum_merged_row_height = 0.0

        if sum_merged_row_height > 0:
            last_unmerged_row.merged_rows_height = (
                sum_merged_row_height
                + CellerTable.get_row_height_aproximate(last_unmerged_row.row_node)
            )

    def calculate_unmerged_row_spans(self) -> None:
        for row_index in range(len(self.__rows)):
            row = self.__rows[row_index]
            for cell in row.cells:
                if cell.row_span > 1:
                    last_row_in_row_span = self.__rows[
                        _row_slot(self.__rows, row_index + cell.row_span - 1)
                    ]
                    cell.unmerged_row_span = cell.row_span - (
                        last_row_in_row_span.merged_rows_above - row.merged_rows_above
                    )

    @property
    def column_count(self) -> int:
        return self.__column_positions.count - 1

    def create_cells(self) -> None:
        row_nodes = self.__table_node.rows
        row_node_count = row_nodes.count

        self.__has_row_without_misaligned_columns = False

        for row_node_idx in range(row_node_count):
            row = CellerRow(self.column_count, row_nodes[row_node_idx])
            self.__rows.append(row)

            self.create_pad_cells(row)

            cell_nodes = row.row_node.cells
            cell_node_count = cell_nodes.count

            has_misaligned_columns = False

            for cell_node_idx in range(cell_node_count):
                cur_cell_node = cell_nodes[cell_node_idx]
                cur_cell_node_pr = cur_cell_node.cell_pr.final_pr
                cur_cell_width = CellerTable.get_cell_width(cur_cell_node)

                if cur_cell_node_pr.is_merged_to_previous and cur_cell_width == 0:
                    continue

                cell = CellerCell.create_normal_cell(cur_cell_node_pr, cur_cell_node)

                left_of_cell = CellerTable.get_cell_left_origin(row.row_node, cell_node_idx)
                cell_idx = self.__column_positions.index_of_key(left_of_cell)
                right_of_cell = left_of_cell + CellerTable.get_cell_width(cur_cell_node)
                next_cell_idx = self.__column_positions.index_of_key(right_of_cell)
                row.cells[_cell_slot(row.cells, cell_idx)] = cell

                cell_node_right_border_source = cur_cell_node
                cell_node_bottom_border_source = cur_cell_node
                if cur_cell_node_pr.horizontal_merge == CellMerge.First:
                    for cell_node_idx2 in range(cell_node_idx + 1, cell_node_count):
                        right_neighbour_cell_node = cell_nodes[cell_node_idx2]
                        if right_neighbour_cell_node.cell_pr.final_pr.horizontal_merge != CellMerge.Previous:
                            break
                        cell_node_right_border_source = right_neighbour_cell_node

                if cur_cell_node_pr.vertical_merge == CellMerge.First:
                    for row_node_idx2 in range(row_node_idx + 1, row_node_count):
                        bottom_neighbour_cell_node = CellerTable.find_cell_matching_left(
                            row_nodes[row_node_idx2], left_of_cell
                        )
                        if (
                            bottom_neighbour_cell_node is None
                            or bottom_neighbour_cell_node.cell_pr.final_pr.vertical_merge != CellMerge.Previous
                        ):
                            break
                        cell_node_bottom_border_source = bottom_neighbour_cell_node

                cell_pr = cell.cell_pr
                self.get_cell_border_for_export(cell_pr, cur_cell_node, cellattr.BorderTop)
                self.get_cell_border_for_export(cell_pr, cur_cell_node, cellattr.BorderLeft)
                self.get_cell_border_for_export(cell_pr, cell_node_bottom_border_source, cellattr.BorderBottom)
                self.get_cell_border_for_export(cell_pr, cell_node_right_border_source, cellattr.BorderRight)
                self.get_cell_border_for_export(cell_pr, cur_cell_node, cellattr.BorderDiagonalDown)
                self.get_cell_border_for_export(cell_pr, cur_cell_node, cellattr.BorderDiagonalUp)

                self.get_cell_padding_for_export(cell_pr, cur_cell_node, cellattr.TopPadding)
                self.get_cell_padding_for_export(cell_pr, cur_cell_node, cellattr.LeftPadding)
                self.get_cell_padding_for_export(cell_pr, cur_cell_node, cellattr.BottomPadding)
                self.get_cell_padding_for_export(cell_pr, cur_cell_node, cellattr.RightPadding)

                for extra_cell_idx in range(cell_idx + 1, next_cell_idx):
                    row.cells[_cell_slot(row.cells, extra_cell_idx)] = CellerCell.create_horizontally_merged_cell(
                        cell_pr, cur_cell_node
                    )

                if next_cell_idx - cell_idx > 1:
                    has_misaligned_columns = True

            if not has_misaligned_columns:
                self.__has_row_without_misaligned_columns = True

    def create_pad_cells(self, row: CellerRow) -> None:
        left_of_first_cell = CellerTable.get_row_left_origin(row.row_node)
        first_cell_idx = self.__column_positions.index_of_key(left_of_first_cell)
        for i in range(first_cell_idx):
            row.cells[_cell_slot(row.cells, i)] = CellerCell.create_pad_cell()

        right_of_last_cell = CellerTable.get_cell_left_origin(row.row_node, row.row_node.cells.count)
        beyond_last_cell_idx = self.__column_positions.index_of_key(right_of_last_cell)
        for i in range(beyond_last_cell_idx, self.column_count):
            row.cells[_cell_slot(row.cells, i)] = CellerCell.create_pad_cell()

        if first_cell_idx > 0 or beyond_last_cell_idx < self.column_count:
            self.__has_pad_cells = True

    @staticmethod
    def find_cell_matching_left(neighbourRowNode: Row, left: int) -> Cell:
        neighbour_left = CellerTable.get_row_left_origin(neighbourRowNode)
        if neighbour_left <= left:
            neighbour_cells = neighbourRowNode.cells
            for cell in neighbour_cells:
                if neighbour_left == left:
                    return cell
                neighbour_left += CellerTable.get_cell_width(cell)

        return None

    def find_merged_rows(self) -> None:
        merged_rows_above = 0
        for row in self.__rows:
            is_merged = True
            for cell in row.cells:
                if cell.cell_pr.vertical_merge != CellMerge.Previous:
                    is_merged = False
                    break

            if is_merged:
                merged_rows_above += 1

            row.is_merged = is_merged
            row.merged_rows_above = merged_rows_above

    @staticmethod
    def get_cell_attrs_for_export(resolveInherited: bool, destPr: CellPr, srcNode: Cell, key: int) -> None:
        cell_attr_source = srcNode

        if resolveInherited:
            value = cell_attr_source.fetch_cell_attr(key)
        else:
            value = cell_attr_source.get_direct_cell_attr(key)

        if (
            resolveInherited
            and srcNode.parent_table.allow_cell_spacing
            and cell_attr_source.get_direct_cell_attr(key) is None
        ):
            if key == cellattr.BorderTop or key == cellattr.BorderBottom:
                value = srcNode.parent_row.fetch_row_attr(tableattr.BorderHorizontal)
            elif key == cellattr.BorderLeft or key == cellattr.BorderRight:
                value = srcNode.parent_row.fetch_row_attr(tableattr.BorderVertical)

        if value is not None:
            destPr.set_attr(key, value)

    def get_cell_border_for_export(self, destPr: CellPr, srcNode: Cell, key: int) -> None:
        CellerTable.get_cell_attrs_for_export(self.__resolve_inherited_borders, destPr, srcNode, key)

    @staticmethod
    def get_cell_left_origin(rowNode: Row, cellIndex: int) -> int:
        result = CellerTable.get_row_left_origin(rowNode)

        cells = rowNode.cells
        for i in range(cellIndex):
            result += CellerTable.get_cell_width(cells[i])

        return result

    def get_cell_padding_for_export(self, destPr: CellPr, srcNode: Cell, key: int) -> None:
        CellerTable.get_cell_attrs_for_export(self.__resolve_inherited_paddings, destPr, srcNode, key)

    @staticmethod
    def get_cell_width(cell: Cell) -> int:
        cell_pr = cell.cell_pr.final_pr
        width = cell_pr.width

        if width == 0 and not cell_pr.is_merged_to_previous:
            width = 1

        return width

    def get_column_position(self, index: int) -> int:
        return self.__column_positions.get_key(index)

    @overload
    def get_column_width(self, index: int, /) -> int: ...
    @overload
    def get_column_width(self, startIndex: int, count: int, /) -> int: ...
    def get_column_width(self, index: int, count: int = ..., /) -> int:
        if count is ...:
            count = 1
        return self.get_column_position(index + count) - self.get_column_position(index)

    @staticmethod
    def get_row_height_aproximate(row: Row) -> float:
        row_height: float = 0.0
        if row.first_cell is not None and row.first_cell.first_paragraph is not None:
            font = row.first_cell.first_paragraph.paragraph_break_font
            dr_font = row.document.font_provider.fetch_dr_font(
                font.name,
                float(font.size),
                FontStyle.Regular,
            )
            row_height = dr_font.line_spacing_points

        return max(row.row_format.height, row_height)

    @staticmethod
    def get_row_left_origin(rowNode: Row) -> int:
        table_pr = rowNode.table_pr.final_pr
        return rowNode.parent_table.get_table_left() + table_pr.width_before_twips

    @staticmethod
    def is_heading_row(row: Row) -> bool:
        is_heading = row.table_pr.final_pr.heading_format
        if not is_heading and row.previous_row is not None and row.previous_row.table_pr.final_pr.heading_format:
            cell = row.first_cell
            while cell is not None:
                if cell.cell_pr.vertical_merge == CellMerge.Previous:
                    is_heading = True
                    break
                cell = cell.next_cell
        return is_heading

    def mark_row_groups(self) -> None:
        table_has_header = False
        previous_celler_row = None
        for celler_row in self.__rows:
            celler_row.is_heading = (
                (previous_celler_row is None or previous_celler_row.is_heading)
                and CellerTable.is_heading_row(celler_row.row_node)
            )

            if celler_row.is_heading:
                table_has_header = True

            if table_has_header and (
                previous_celler_row is None or previous_celler_row.is_heading != celler_row.is_heading
            ):
                celler_row.is_first_in_group = True

            previous_celler_row = celler_row

    def process_merged_rows(self) -> None:
        self.find_merged_rows()
        self.calculate_merged_row_height()
        self.calculate_unmerged_row_spans()

    def update_one_pad_cell_border(self, cell: CellerCell, rowIdx: int, colIdx: int) -> bool:
        result = cell.is_pad
        if result:
            cell_pr = cell.cell_pr

            top_cell = (rowIdx == 0)
            bottom_cell = (rowIdx == len(self.__rows) - 1)

            top_assigned = (not top_cell) and CellerTable.assign_cell_attr(
                cell_pr,
                cellattr.BorderTop,
                self.__rows[rowIdx - 1].cells[colIdx].cell_pr,
                cellattr.BorderBottom,
            )
            bottom_assigned = (not bottom_cell) and CellerTable.assign_cell_attr(
                cell_pr,
                cellattr.BorderBottom,
                self.__rows[rowIdx + 1].cells[colIdx].cell_pr,
                cellattr.BorderTop,
            )

            if self.__empty_border is not None:

                if (top_cell and self.__table_top_visible) or (
                    not top_cell and self.__table_horizontal_visible and not top_assigned
                ):
                    cell_pr.border_top = self.__empty_border

                if (bottom_cell and self.__table_bottom_visible) or (
                    not bottom_cell and self.__table_horizontal_visible and not bottom_assigned
                ):
                    cell_pr.border_bottom = self.__empty_border

                left_cell = (colIdx == 0)
                right_cell = (colIdx == self.column_count - 1)

                left_assigned = (not left_cell) and CellerTable.assign_cell_attr(
                    cell_pr,
                    cellattr.BorderLeft,
                    self.__rows[rowIdx].cells[colIdx - 1].cell_pr,
                    cellattr.BorderRight,
                )
                right_assigned = (not right_cell) and CellerTable.assign_cell_attr(
                    cell_pr,
                    cellattr.BorderRight,
                    self.__rows[rowIdx].cells[colIdx + 1].cell_pr,
                    cellattr.BorderLeft,
                )

                if (left_cell and self.__table_left_visible) or (
                    not left_cell and self.__table_vertical_visible and not left_assigned
                ):
                    cell_pr.border_left = self.__empty_border

                if (right_cell and self.__table_right_visible) or (
                    not right_cell and self.__table_vertical_visible and not right_assigned
                ):
                    cell_pr.border_right = self.__empty_border

        return result

    def update_pad_cells_borders(self) -> None:

        if self.__populate_empty_pad_borders:
            table_pr = self.__table_node.first_row.table_pr.final_pr
            self.__table_left_visible = table_pr.contains_key(tableattr.BorderLeft)
            self.__table_right_visible = table_pr.contains_key(tableattr.BorderRight)
            self.__table_top_visible = table_pr.contains_key(tableattr.BorderTop)
            self.__table_bottom_visible = table_pr.contains_key(tableattr.BorderBottom)
            self.__table_horizontal_visible = table_pr.contains_key(tableattr.BorderHorizontal)
            self.__table_vertical_visible = table_pr.contains_key(tableattr.BorderVertical)

            table_any_visible = (
                self.__table_left_visible
                or self.__table_right_visible
                or self.__table_top_visible
                or self.__table_bottom_visible
                or self.__table_horizontal_visible
                or self.__table_vertical_visible
            )
            self.__empty_border = (
                Border(LineStyle.None_, 0, DrColor.Empty) if table_any_visible else None
            )

        for row_idx in range(len(self.__rows)):
            row = self.__rows[row_idx]

            col_idx = 0
            while self.update_one_pad_cell_border(row.cells[_cell_slot(row.cells, col_idx)], row_idx, col_idx):
                col_idx += 1

            col_idx = self.column_count - 1
            while self.update_one_pad_cell_border(row.cells[_cell_slot(row.cells, col_idx)], row_idx, col_idx):
                col_idx -= 1