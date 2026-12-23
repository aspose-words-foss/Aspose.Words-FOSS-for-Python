from __future__ import annotations
import datetime
from typing import overload

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.tables.row import Row
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.rw.celler.cellertable import CellerTable
    from aspose.words_foss.rw.celler.cellertableoptions import CellerTableOptions
    from aspose.words_foss.model.revisions.formatrevision import FormatRevision
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.tables.tablegridattr import TableGridAttr
    from aspose.words_foss.model.tables.tablegridfromcellwidth import TableGridFromCellWidth
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    CellerTable = _lazy_import(globals(), 'CellerTable', 'aspose.words_foss.rw.celler.cellertable', 'CellerTable')
    CellerTableOptions = _lazy_import(globals(), 'CellerTableOptions', 'aspose.words_foss.rw.celler.cellertableoptions', 'CellerTableOptions')
    FormatRevision = _lazy_import(globals(), 'FormatRevision', 'aspose.words_foss.model.revisions.formatrevision', 'FormatRevision')
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    TableGridAttr = _lazy_import(globals(), 'TableGridAttr', 'aspose.words_foss.model.tables.tablegridattr', 'TableGridAttr')
    TableGridFromCellWidth = _lazy_import(globals(), 'TableGridFromCellWidth', 'aspose.words_foss.model.tables.tablegridfromcellwidth', 'TableGridFromCellWidth')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')


class Table_partial_part_2:
    def cell_widths_to_table_grid(self) -> None:
        # If the grid re-calculated from table properties is available, use it.
        calculated_grid = self.table_pr.calculated_grid

        if TableGridAttr.is_applied(calculated_grid) and self.table_pr.get_direct_attr(tableattr.Sys_TableGrid) is not None:
            # Currently, the new algorithm does not support tables with revisions,
            # so the revisions logic is not needed here. Just use the calculated grid.
            return

        # Build two table grids: original is before-changes, final is after-changes.
        table_grid_original = TableGridFromCellWidth(self, False)
        table_grid_final = TableGridFromCellWidth(self, True)

        self.table_pr.set_attr(tableattr.Sys_TableGrid, IntList(table_grid_original.column_widths))

        # Update before-rows.
        for row in self.rows:
            table_grid_original.next_row(row)
            self.update_row_grid(row.table_pr, table_grid_original)

            # Update cell span.
            for cell in row.cells:
                cell.cell_pr.set_attr(cellattr.Sys_CellSpan, table_grid_original.next_cell())

        # If table grid is unchanged do not write changed table grid.
        if arrayutil.is_array_equal(table_grid_original.column_widths, table_grid_final.column_widths):
            # It could be that table had format revision before but now it has not. Remove formatting revision then.
            self.table_pr.reject_format_revision()
            return

        # Table grid changes saved into DOCX without revision author/date so this only internally used revision.
        if self.table_pr.format_revision is None:
            self.table_pr.format_revision = FormatRevision(TablePr(), "", datetime.datetime.min)

        # Store revised table grid.
        self.table_pr.revised_pr.set_attr(tableattr.Sys_TableGrid, IntList(table_grid_final.column_widths))

        for row in self.rows:
            # Regardless of table's revision row can has or has not revision independently.
            row_pr = row.table_pr.revised_pr

            table_grid_final.next_row(row)
            self.update_row_grid(row_pr, table_grid_final)

            for cell in row.cells:
                cell.cell_pr.revised_pr.set_attr(cellattr.Sys_CellSpan, table_grid_final.next_cell())

    def clear_shading(self) -> None:
        row = self.first_row
        while row is not None:
            row.table_pr.remove_shading()

            cell = row.first_cell
            while cell is not None:
                cell.cell_pr.remove_shading()
                cell = cell.next_cell

            row = row.next_row

    def convert_to_horizontally_merged_cells(self) -> None:
        # Use CellerTable to build table grid.
        celler = CellerTable(self, CellerTableOptions.GotoMergedCells)
        if celler.column_count == 0:
            return

        celler.goto_first_row()

        self.table_pr.remove(tableattr.Sys_CalculatedTableGrid)
        self.table_pr.remove(tableattr.Sys_TableGridForNewAlgorithm)

        for row in self.rows:
            spans = []
            cells = []

            # Collect spans to avoid side effect when table is modified.
            for cell in row.cells:
                col_span = 1

                celler.goto_first_cell()
                col = 0
                while col < celler.column_count:
                    if cell is celler.cur_cell.cell_node:
                        col_span = celler.cur_cell.col_span
                        break

                    celler.goto_next_cell()
                    col += 1

                cells.append(cell)
                spans.append(col_span)

            # Now we have spans for each cells, transform table.
            for i in range(len(cells)):
                cell = cells[i]
                span = spans[i]

                cell.cell_pr.remove(cellattr.Sys_CellSpan)

                if span == 1:
                    continue

                # First try next cell as it might be already merged by flag.
                # Naive check. We should go deeper and ensure that whole merge chain already exist. Postpone for a while.
                if cell.next_cell is not None and cell.next_cell.cell_pr.fetch_attr(cellattr.HorizontalMerge) == CellMerge.Previous:
                    continue

                cell.cell_pr.set_attr(cellattr.HorizontalMerge, CellMerge.First)
                for _ in range(span - 1):
                    merged_cell = cell.clone(False)
                    merged_cell.cell_pr.set_attr(cellattr.Width, 0)
                    merged_cell.cell_pr.set_attr(cellattr.PreferredWidth, PreferredWidth.from_points(0))
                    merged_cell.cell_pr.set_attr(cellattr.HorizontalMerge, CellMerge.Previous)
                    merged_cell.append_child(Paragraph(merged_cell.document))

                    cell.insert_next(merged_cell)

            celler.goto_next_row()

    def ensure_minimum(self) -> None:
        row = self.first_row
        if row is None:
            row = self.append_child(Row(self.document))

        row.ensure_minimum()

    def get_cells_width(self) -> int:
        if self.rows.count == 0:
            return 0

        max_width = 0
        for row in self.rows:
            width = 0
            for cell in row.cells:
                width += cell.cell_pr.width

            max_width = max(max_width, width)

        return max_width

    def get_header_row_count(self) -> int:
        result = 0
        row = self.first_row
        while row is not None:
            if row.table_pr.heading_format:
                result += 1
            else:
                break

            row = row.next_row

        return result

    def get_table_left(self) -> int:
        row = self.first_row
        if row is None:
            return 0

        first_cell_pr = row.first_cell.cell_pr
        return row.table_pr.get_table_left(first_cell_pr, self.is_nested)

    @staticmethod
    def get_vertical_merge(cell: Cell, view: RevisionsView) -> CellMerge:
        return CellMerge(cell.cell_pr.fetch_attr(cellattr.VerticalMerge, view))

    @property
    def has_revision(self) -> bool:
        for row in self.rows:
            if row.table_pr.has_revisions:
                return True

            for cell in row.cells:
                if cell.cell_pr.has_revisions:
                    return True

        return False

    @property
    def is_calculated_grid_applied(self) -> bool:
        return TableGridAttr.is_applied(self.table_pr.calculated_grid)

    @overload
    def normalize_vertical_merge(self) -> None: ...
    @overload
    def normalize_vertical_merge(self, view: RevisionsView, /) -> None: ...
    def normalize_vertical_merge(self, view: RevisionsView = ..., /) -> None:
        if view is ...:
            self.normalize_vertical_merge(RevisionsView.Original)
            if self.has_revision:
                self.normalize_vertical_merge(RevisionsView.Final)
            return

        # Check if there are some rows in this table.
        # If there are no rows, this method has nothing to do.
        if self.first_row is None:
            return

        table_grid = TableGridFromCellWidth(self, view == RevisionsView.Final)
        # Avoid to normalize tables with invalid table grid.
        if len(table_grid.column_widths) == 0:
            return

        # Due to OOXML specification, if a vertically merged group of cells do not span the same set of grid columns,
        # then this vertical merge is invalid. Such invalid merged cells can corrupt a document or cause problems upon rendering.

        # This hashtable is used to store information about vertically merged cells.
        # This is needed to avoid invalid vertical merge. Key is number of grid columns before vertically merged cell,
        # value is number of grid columns spanned by the cell.
        previous_row_merged_regions = IntToIntDictionary()

        # In this hashtable we will store cells, which are vertically merged.
        # Key is number of grid columns before vertically merged region, value is actually Cell.
        # This is needed to reset VerticalMerge, if it is necessary.
        previous_row_merged_cells = IntToObjDictionary()

        row = self.first_row
        while row is not None:
            table_grid.next_row(row)

            current_row_merged_regions = IntToIntDictionary()
            current_row_merged_cells = IntToObjDictionary()

            # This value represents current grid position, it is used as a key in MergedRegions and MergedCells tables.
            # Since rows can be indented differently, currentGridPosition not always starts from zero.
            current_grid_position = table_grid.grid_before
            cell = row.first_cell
            while cell is not None:
                grid_span = table_grid.next_cell()

                # For further processing we are interested only in vertically merged cells.
                if self.get_vertical_merge(cell, view) != CellMerge.None_:
                    previous_grid_span = previous_row_merged_regions[current_grid_position]

                    if IntToIntDictionary.is_null_substitute(previous_grid_span):
                        previous_grid_span = cell.cell_pr.grid_span

                    # WORDSNET-19247 Use grid span of previous merged cell to compare with current cell "GridSpan" property.
                    if previous_row_merged_cells.contains_key(current_grid_position):
                        prev_merged_grid_span = previous_row_merged_cells[current_grid_position].cell_pr.grid_span
                    else:
                        prev_merged_grid_span = previous_grid_span

                    # Merged regions should start at the same grid position and span the same number of grid columns.
                    # Otherwise consider the cell as the first in a vertically merged region.
                    # WORDSNET-16216 gridSpan can be equal 0 if this cell is merged in previous cell,
                    # in this case compare with cells GridSpan property, it has right value.
                    # WORDSNET-23156 The Word allows vertical merge when the grid span of an upper cell greater than current one.
                    if previous_grid_span < grid_span and prev_merged_grid_span < cell.cell_pr.grid_span:
                        cell.cell_pr.set_attr_revision_aware(cellattr.VerticalMerge, CellMerge.First, view)

                    # WORDSNET-8818 If it is a one-column row without RowHeightRule, we should specify RowHeightRule.
                    # WORDSNET-25744 The explicitly set HeightRule.Auto shall also be processed.
                    height_rule_needs_specifying = row.table_pr.height_rule == HeightRule.Auto and row.cells.count == 1
                    if height_rule_needs_specifying:
                        from aspose.words_foss.model.tables.table import Table
                        Table.specify_row_height_rule(row)

                    current_row_merged_regions[current_grid_position] = grid_span
                    current_row_merged_cells[current_grid_position] = cell

                # There can be not normalized horizontal merge (for example if we save to DOC format).
                # So consider merge flag when advance grid position.
                current_grid_position += cell.cell_pr.grid_span

                cell = cell.next_cell

            # There could be cells which are vertically merged to previous but there are no cells merged in previous row.
            # Make them first in merge.
            enumerator = current_row_merged_cells.get_enumerator()
            while enumerator.move_next():
                current_cell = enumerator.current_value
                if self.get_vertical_merge(current_cell, view) == CellMerge.Previous and previous_row_merged_cells[enumerator.current_key] is None:
                    current_cell.cell_pr.set_attr_revision_aware(cellattr.VerticalMerge, CellMerge.First, view)

            # There could be cells, which are the first cells in the vertically merged region,
            # but there are no cells merged with them in the next row. In such case we can reset VerticalMerge.
            enumerator = previous_row_merged_cells.get_enumerator()
            while enumerator.move_next():
                previous_cell = enumerator.current_value
                if self.get_vertical_merge(previous_cell, view) == CellMerge.First and current_row_merged_cells[enumerator.current_key] is None:
                    previous_cell.cell_pr.set_attr_revision_aware(cellattr.VerticalMerge, CellMerge.None_, view)

            previous_row_merged_regions = current_row_merged_regions
            previous_row_merged_cells = current_row_merged_cells

            row = row.next_row

        # Resiliency: Cells in the last row should not be first vertically merged.
        cell = self.last_row.first_cell
        while cell is not None:
            if self.get_vertical_merge(cell, view) == CellMerge.First:
                cell.cell_pr.set_attr_revision_aware(cellattr.VerticalMerge, CellMerge.None_, view)

            cell = cell.next_cell

    def remove_calculated_grid(self) -> None:
        if self.table_pr.calculated_grid is not None:
            self.table_pr.remove(tableattr.Sys_CalculatedTableGrid)

    @staticmethod
    def update_row_grid(rowPr: TablePr, tableGrid: TableGridFromCellWidth) -> None:
        rowPr.set_attr(tableattr.Sys_GridBefore, tableGrid.grid_before)
        rowPr.set_attr(tableattr.Sys_GridAfter, tableGrid.grid_after)
        if tableGrid.before > 0:
            rowPr.width_before_twips = tableGrid.before
        else:
            rowPr.remove(tableattr.WidthBefore)

        if tableGrid.after > 0:
            rowPr.width_after_twips = tableGrid.after
        else:
            rowPr.remove(tableattr.WidthAfter)