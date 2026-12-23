from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.tablelayout import extensions
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.tables.preferredwidthtype import PreferredWidthType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import tableattr
    from aspose.foundation.base import mathutil
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.words_foss.model.tables.gridstate import GridState
    from aspose.words_foss.model.tables.tablealignment import TableAlignment
    from aspose.words_foss.model.tables.tablegridcolumnsattr import TableGridColumnsAttr
    from aspose.words_foss.model.tables.tablegridfromcellwidth import TableGridFromCellWidth
else:
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')
    GridState = _lazy_import(globals(), 'GridState', 'aspose.words_foss.model.tables.gridstate', 'GridState')
    TableAlignment = _lazy_import(globals(), 'TableAlignment', 'aspose.words_foss.model.tables.tablealignment', 'TableAlignment')
    TableGridColumnsAttr = _lazy_import(globals(), 'TableGridColumnsAttr', 'aspose.words_foss.model.tables.tablegridcolumnsattr', 'TableGridColumnsAttr')
    TableGridFromCellWidth = _lazy_import(globals(), 'TableGridFromCellWidth', 'aspose.words_foss.model.tables.tablegridfromcellwidth', 'TableGridFromCellWidth')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cell import Cell
    from aspose.words_foss.model.tables.table import Table


class TableMerger_partial_part_1:

    @staticmethod
    def add_to_grid(grid: SortedIntegerListGeneric[object], column: int) -> None:
        if not grid.contains_key(column):
            grid[column] = None

    @staticmethod
    def get_border_and_padding_shift_compatibility(firstCell: Cell) -> int:
        if firstCell.parent_table.is_nested:
            border_and_padding_shift = TableMerger_partial_part_1.get_border_shift(firstCell)
        else:
            # In compatibility mode, tables are shifted to the left of the column margins
            # because of borders and cell padding. It affects how they are merged.
            padding = extensions.resolved_left_padding(firstCell)
            border_shift = TableMerger_partial_part_1.get_border_shift(firstCell)
            border_and_padding_shift = -max(padding, border_shift)

        return border_and_padding_shift

    @staticmethod
    def get_border_shift(firstCell: Cell) -> int:
        # Even if there is widthBefore the first cell in the first row, the table position is
        # still determined by its left border width.
        border_width = extensions.get_left_border_twips(firstCell)

        # In 2013 mode, the border of the first cell is aligned to the container margin.
        # So the grid actually starts half a border later.
        return mathutil.divide(border_width, 2)

    @staticmethod
    def get_column_count(table: Table) -> int:
        max_column_count = 0
        for row in table.rows:
            # Only spanCounts are used here. The widths are not used.
            column_count = row.table_pr.grid_before
            for cell in row.cells:
                column_count += cell.cell_pr.grid_span

            if max_column_count < column_count:
                max_column_count = column_count

        return max_column_count

    @staticmethod
    def get_column_count_from_combined_grid(combinedGrid: SortedIntegerListGeneric[object], columnRight: int) -> int:
        column_index = combinedGrid.index_of_key(columnRight)

        # All cell boundaries should be present in the combined grid.
        return column_index

    @staticmethod
    def get_column_right_from_table_grid(tableGrid: IntList, firstColumn: int, columnLeft: int, columnCount: int) -> int:
        column_right = columnLeft
        for i in range(columnCount):
            column = firstColumn + i
            is_table_grid_column_present = column < tableGrid.count
            column_right += (
                tableGrid[column]
                if is_table_grid_column_present
                else TableGridFromCellWidth.DefaultFixedColumnWidthTwips
            )
        # An array with cumulative column widths sums could be more effective.
        # Leave it be for now, this way there is less code, there is no need for additional arrays
        # and it is not a performance problem.

        return column_right

    def get_combined_grid(self, tables: list[Table]) -> SortedIntegerListGeneric[object]:

        leftmost_table = self.get_leftmost_table(tables)

        # Test26496(): a very special behavior under a weird condition.
        self.set_write_width_before_table_x(leftmost_table)

        combined_grid = SortedIntegerListGeneric()
        min_table_x = self.get_table_x(leftmost_table)
        self.add_to_grid(combined_grid, min_table_x)

        for table in tables:
            # Insert column boundaries for this table into combined grid.
            table_x = self.get_table_x(table)

            # Test26496(): insert the left table boundary into the grid under a special condition.
            if self.write_width_before_table_x:
                self.add_to_grid(combined_grid, table_x)

            column_right = table_x
            table_grid = self.get_table_grid(table)
            # Column count may be greater than the grid count in case grid columns are missing.
            column_count = self.get_column_count(table)
            # The right table boundary is treated specially.
            for col in range(column_count):
                # Default width is returned for columns missing in the grid.
                column_width = self.get_grid_column_width(table_grid, col)
                column_right += column_width
                self.add_to_grid(combined_grid, column_right)

        return combined_grid

    @staticmethod
    def get_grid_column_width(grid: IntList, column: int) -> int:
        return (
            grid[column]
            if column < grid.count
            else TableGridFromCellWidth.DefaultFixedColumnWidthTwips
        )

    @staticmethod
    def get_leftmost_table(tables: list[Table]) -> Table:

        leftmost_table = None
        min_table_left = 2147483647
        for table in tables:
            table_left = TableMerger_partial_part_1.get_table_x(table)
            if table_left < min_table_left:
                min_table_left = table_left
                leftmost_table = table

        return leftmost_table

    @staticmethod
    def get_table_grid(table: Table) -> IntList:
        if table.is_calculated_grid_applied:
            # Use the calculated grid if there is any.
            grid = table.table_pr.calculated_grid.columns
        else:
            # Use the original grid stored in the document.
            grid_from_doc = table.table_pr.get_direct_attr(tableattr.Sys_TableGridForNewAlgorithm)

            # Return an empty list if there is no grid in the document.
            grid = IntList() if grid_from_doc is None else grid_from_doc.GridColumns

        TableMerger_partial_part_1.remove_invalid_grid_columns(grid)
        return grid

    @staticmethod
    def get_table_x(table: Table) -> int:
        # Disregard negative indents.
        indent = max(0, table.first_row.table_pr.left_indent)

        # The code somewhat parallels the code in layout, because it calculates similar things.
        # See RowMetrics.GetXForWord2010OrPriorCompatible() and CellMetrics.GetSpaceLeft().
        border_and_padding_shift = 0
        first_cell = table.first_row.first_cell
        if first_cell is not None:
            if table.document.doc_pr.CompatibilityOptions.is_word_2013_or_later_compatible:
                border_and_padding_shift = TableMerger_partial_part_1.get_border_shift(first_cell)
            else:
                border_and_padding_shift = TableMerger_partial_part_1.get_border_and_padding_shift_compatibility(first_cell)

        # TestTableMergeIndentI confirms that border and padding must be accounted for.
        return indent + border_and_padding_shift

    def has_mergeable_tables_before(self, table: Table) -> bool:
        if len(self._TableMerger__adjacent_table_lists) == 0:
            return False

        top_list = self._TableMerger__adjacent_table_lists[-1]

        first_in_merge = top_list[0]
        return first_in_merge.parent_node is table.parent_node

    def join_adjacent_tables(self, table: Table, combineGrids: bool) -> Table:
        from aspose.words_foss.model.tables.tablemerger import TableMerger

        if TableMerger.is_next_table_merge_needed(table, combineGrids):
            # Just remember the table, it will be merged when the last table to be merged is found.
            self.remember_table(table)
            return None

        if not self.has_mergeable_tables_before(table):
            # The table does not need merging, just return the table.
            return table

        adjacent_tables = self._TableMerger__adjacent_table_lists.pop()

        first_table = adjacent_tables[0]
        adjacent_tables.append(table)

        all_grids_applied = True
        for tbl in adjacent_tables:
            all_grids_applied = all_grids_applied and tbl.is_calculated_grid_applied

        # Use the new logic that combines grids:
        # - on loading, always;
        # - on validation (before saving), if the new grids are applied.
        if combineGrids or all_grids_applied:
            combined_grid = self.get_combined_grid(adjacent_tables)
            self.update_span_counts_for_combined_grid(adjacent_tables, combined_grid)

            # Set the combined grid.
            combined_widths = TableGridColumnsAttr(self.to_int_list(combined_grid))
            first_table.table_pr.set_attr(tableattr.Sys_TableGridForNewAlgorithm, combined_widths)

            # Unneeded indents in the merged tables are left in place; see TestJira14246 and TestDefect5221.
        else:
            # Use the older logic that just moves all rows into a single table
            # not trying to re-calculate grid spans or taking grids into account.
            calculated_grid = first_table.table_pr.calculated_grid
            if calculated_grid is not None:
                calculated_grid.state = GridState.CalculationFailed

        # Move all rows to the first merged table.
        self.merge_tables(adjacent_tables)

        return first_table

    def join_adjacent_tables_combine_grids(self, table: Table) -> Table:
        # Set "missing default table style condition" only when combining grids (in postLoader).
        self.set_is_table_normal_missing_on_loading(table)
        return self.join_adjacent_tables(table, True)

    def join_adjacent_tables_discard_grids(self, table: Table) -> Table:
        return self.join_adjacent_tables(table, False)

    @staticmethod
    def merge_tables(adjacentTables: list[Table]) -> None:
        from aspose.words_foss.model.tables.table import Table

        first_table = adjacentTables[0]

        # Start from the next table.
        for table_index in range(1, len(adjacentTables)):
            table = adjacentTables[table_index]

            # WORDSNET-10636 Table in glossary may not have parent.
            # Also table can be removed by TableValidator.
            if table.parent_node is None:
                continue

            prev_table = table.previous_non_annotation_sibling
            if not isinstance(prev_table, Table):
                prev_table = None
            if prev_table is None:
                continue

            # Move annotation nodes between tables to row level.
            prev_table.insert_after(prev_table.next_sibling, table, prev_table.last_child)

            # Move rows.
            while table.first_child is not None:
                prev_table.append_child(table.first_child)

            table.remove()

    def remember_table(self, table: Table) -> None:
        if not self.has_mergeable_tables_before(table):
            # The table is on a different level (can happen for nested tables).
            # Add a new list.
            self._TableMerger__adjacent_table_lists.append([])

        top_list = self._TableMerger__adjacent_table_lists[-1]
        top_list.append(table)

    @staticmethod
    def remove_invalid_grid_columns(grid: IntList) -> None:
        if grid is None:
            return

        for i in range(grid.count):
            if grid[i] <= 0:
                all_the_rest = grid.count - i
                grid.remove_range(i, all_the_rest)
                break

    def set_write_width_before_table_x(self, leftmostTable: Table) -> None:
        # A weird condition that fixes Test26946.
        # Actually, MS Word behavior seems to depend on presence of a table style with w:default="1".
        # But since we do not read this style attribute, this is what I came up with.
        # The case of missing default table styles with adjacent tables in the document present should be rare.
        self._TableMerger__write_width_before_table_x = (
            self.is_table_normal_missing_on_loading
            and leftmostTable.alignment != TableAlignment.Left
        )
        # TODO: what happens if there is a mix of differently aligned tables at 0 position?

    @staticmethod
    def to_int_list(columns: SortedIntegerListGeneric[object]) -> IntList:
        grid = IntList(max(columns.count - 1, 0))
        for column_index in range(1, columns.count):
            column_width = columns.get_key(column_index) - columns.get_key(column_index - 1)
            grid.add(column_width)

        return grid

    def update_span_counts_for_combined_grid(self, tables: list[Table], combinedGrid: SortedIntegerListGeneric[object]) -> None:
        # The left of the first column (table.X) is present in the combined grid, decrease 1 to get column count.
        combined_grid_column_count = combinedGrid.count - 1
        combined_grid_right = combinedGrid.get_key(combined_grid_column_count)
        combined_grid_x = combinedGrid.get_key(0)

        for table in tables:
            table_grid = self.get_table_grid(table)

            table_x = self.get_table_x(table)
            # tableX is (normally) not written to the combined grid, so there may not be a matching grid column boundary.
            # Look for maximum combined grid column that is before (or equals) this tableX.
            table_x_grid = 0
            for col_idx in range(combinedGrid.count):
                next_column = combinedGrid.get_key(col_idx)
                if next_column <= table_x:
                    table_x_grid = next_column
                else:
                    break
            # This will effectively widen the first cell (or grid before)
            # in tables indented relatively to the leftmost tables,
            # unless they happen to align with a combined grid column boundary.

            for row in table.rows:
                # Only spanCounts are used here. The widths are not used.
                first_cell_column = 0
                cell_left = 0
                cell_right = 0
                combined_column_right = table_x_grid

                cell_span_count = row.table_pr.grid_before
                if cell_span_count > 0:
                    cell_right = self.get_column_right_from_table_grid(table_grid, first_cell_column, cell_left, cell_span_count)
                    combined_column_right = table_x + cell_right
                combined_columns = self.get_column_count_from_combined_grid(combinedGrid, combined_column_right)

                # WidthBefore without gridBefore is ignored by the above code.
                # It seems, MS Word currently works this way, see the document in TestTableMergWidthBeforeWtGridBefore().
                row.table_pr.set_attr(tableattr.Sys_GridBefore, combined_columns)

                # Only write widthBefore under a very special and rare condition.
                if combined_columns > 0 and self.write_width_before_table_x:
                    width_before_twips = combined_column_right - combined_grid_x
                    width_before = PreferredWidth.from_twips_safe(width_before_twips)
                    row.table_pr.set_attr(tableattr.WidthBefore, width_before)
                    # Set the original width before as it is no longer valid for the combined table. Test26496().
                    row.table_pr.set_attr(tableattr.WidthBeforeOriginal, width_before)

                first_cell_column += cell_span_count
                cell_left = cell_right
                combined_columns_before_cell = combined_columns

                for cell in row.cells:
                    # For cells with horizontal merge it will produce a strange mix of cells
                    # where both merge and grid spans are set.
                    # It does not affect grid calculation.
                    cell_span_count = cell.cell_pr.grid_span
                    cell_right = self.get_column_right_from_table_grid(table_grid, first_cell_column, cell_left, cell_span_count)

                    combined_column_right = table_x + cell_right
                    combined_columns = self.get_column_count_from_combined_grid(combinedGrid, combined_column_right)
                    combined_columns_count = combined_columns - combined_columns_before_cell

                    # WORDSJAVA-2144 - Can't load RTF with 0-columns merged table inside.

                    cell.cell_pr.grid_span = combined_columns_count

                    # Test19871autoB: do not set twip width to zero pct preferred.
                    cell_preferred = cell.cell_pr.preferred_width
                    if not table.allow_auto_fit and cell_preferred.is_auto and cell_preferred.type_ != PreferredWidthType.Percent:
                        # Without this setting, "auto" fixed width may be wrong in a combined table.
                        cell.cell_pr.preferred_width = PreferredWidth.from_twips_safe(cell_right - cell_left)

                    first_cell_column += cell_span_count
                    cell_left = cell_right
                    combined_columns_before_cell = combined_columns

                # Update widthAfter.
                width_after = combined_grid_right - combined_column_right
                if width_after > 0:
                    row.table_pr.width_after_twips = width_after
                    grid_after = combined_grid_column_count - combined_columns
                    row.table_pr.set_attr(tableattr.Sys_GridAfter, grid_after)