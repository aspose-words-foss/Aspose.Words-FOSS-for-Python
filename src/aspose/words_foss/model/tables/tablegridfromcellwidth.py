from __future__ import annotations
from enum import IntEnum
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.tables.row import Row
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.foundation.collections.auto.intlist import IntList
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.table import Table


class TableGridFromCellWidth:
    class WidthBeforeType(IntEnum):
        AttrRevisionAware = 0
        FromWord97Attributes = 1
        AttrDirect = 2
        FromDxaDocRtfAttributes = 3

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    DefaultFixedColumnWidthTwips: int = 360

    @overload
    def __init__(self, table: 'Table', /) -> None: ...
    @overload
    def __init__(self, table: 'Table', isRevision: bool, useSystemAttrs: bool = False, /) -> None: ...
    def __init__(self, table: 'Table', isRevision: bool = ..., useSystemAttrs: bool = ..., /) -> None:
        # The one-argument constructor is this(table, false).
        if isRevision is ...:
            isRevision = False
        if useSystemAttrs is ...:
            useSystemAttrs = False

        self.__column_widths: list[int] = []
        self.__cell_index: int = 0
        self.__grid_spans: list[int] = None  # null until the first row is read
        self.__grid_before: int = 0
        self.__before: int = 0
        self.__grid_after: int = 0
        self.__after: int = 0
        self.__leftmost_row_position: int = 0
        self.__revisions_view: RevisionsView = (
            RevisionsView.Final if isRevision else RevisionsView.Original
        )
        # Set strategy for getting width before row.
        self.__width_before_method = self.get_width_before_method(table, useSystemAttrs)

        self.calc_column_widths_and_row_indents(table)

    @property
    def after(self) -> int:
        return self.__after

    @property
    def before(self) -> int:
        return self.__before

    def calc_column_widths_and_row_indents(self, table: 'Table') -> None:
        # The keys of the column positions: each position once, in order.
        column_positions = set()

        # Calculate column positions and width before rows.
        row = table.first_row
        while row is not None:
            # Add all column positions of all rows as keys.
            position = self.get_width_before_row(row)
            column_positions.add(position)

            cells = row.cells
            for cell_index in range(cells.count):
                cell = cells[cell_index]
                # Use CellPr used by MS Word to render cell to calculate grid.
                cell_width = int(cell.cell_pr.fetch_attr(cellattr.Width, self.__revisions_view))
                position += cell_width
                column_positions.add(position)

            row = row.next_row

        positions = sorted(column_positions)
        column_widths = [0] * max(len(positions) - 1, 0)
        leftmost_row_position = positions[0]
        column_left = leftmost_row_position
        for column_index in range(len(column_widths)):
            column_right = positions[column_index + 1]
            column_widths[column_index] = column_right - column_left
            # Next column.
            column_left = column_right

        # Save the computed properties.
        self.__column_widths = column_widths
        self.leftmost_row_position = leftmost_row_position

    @property
    def column_widths(self) -> list[int]:
        return self.__column_widths

    @staticmethod
    def get_doc_rtf_grid_from_attrs(table: 'Table') -> 'TableGridFromCellWidth':
        use_final_revision = True
        use_system_attrs = True
        return TableGridFromCellWidth(table, use_final_revision, use_system_attrs)

    def get_grid_span(self, columnIndex: int, cellWidth: int) -> int:
        grid_span = 0
        remaining_width = cellWidth

        while remaining_width > self.width_tolerance() and columnIndex < len(self.__column_widths):
            remaining_width -= self.__column_widths[columnIndex]
            columnIndex += 1
            grid_span += 1

        return grid_span

    def get_width_before_from_attributes(self, tablePr: TablePr) -> int:
        attr_value = tablePr.fetch_attr(tableattr.WidthBefore, self.__revisions_view)
        # Fall back to dxa attributes for width before in percent units.
        width_before = (
            self.get_width_before_from_dxa_doc_rtf_attributes(tablePr)
            if attr_value.is_percent
            else attr_value.value_twips_safe
        )
        return width_before

    @staticmethod
    def get_width_before_from_dxa_doc_rtf_attributes(tablePr: TablePr) -> int:
        dxa_gap_half = int(tablePr.fetch_attr(tableattr.Sys_DxaGapHalf))
        dxa_left = int(tablePr.fetch_attr(tableattr.Sys_DxaLeft))
        return dxa_left - dxa_gap_half

    def get_width_before_method(self, table: 'Table', useSystemAttrs: bool) -> 'TableGridFromCellWidth.WidthBeforeType':
        if useSystemAttrs:
            # There are three different ways do get widthBefore for doc/rtf.
            use_word97_logic = bool(table.first_row.table_pr.fetch_attr(tableattr.Sys_Word97Logic))
            if use_word97_logic:
                # Use the value computed by readers from older Word97 attributes.
                return TableGridFromCellWidth.WidthBeforeType.FromWord97Attributes
            if self.is_width_before_applicable(table):
                # TableAttr.WidthBefore is present, use it.
                # The new algorithm does not handle revisions yet.
                return TableGridFromCellWidth.WidthBeforeType.AttrDirect
            # Compute from doc/rtf specific row attributes.
            return TableGridFromCellWidth.WidthBeforeType.FromDxaDocRtfAttributes
        # Read from TableAttr.WidthBefore, use revisions view.
        return TableGridFromCellWidth.WidthBeforeType.AttrRevisionAware

    def get_width_before_row(self, row: Row) -> int:
        method = self.__width_before_method
        if method == TableGridFromCellWidth.WidthBeforeType.AttrRevisionAware:
            width_before = self.get_width_before_from_attributes(row.table_pr)
        elif method == TableGridFromCellWidth.WidthBeforeType.FromWord97Attributes:
            # Tests like TestJira6544 and TestDefect18346 use values computed by the reader from Word97-specific attributes.
            base_indent = int(row.parent_table.first_row.table_pr.fetch_attr(tableattr.Sys_LeftIndent97Base))
            # Test18512: for RTL tables, the Sys_LeftIndent97 specifies width after the row.
            is_rtl = row.parent_table.first_row.table_pr.contains(tableattr.Sys_BidiTable97)
            indent = 0 if is_rtl else int(row.table_pr.fetch_attr(tableattr.Sys_LeftIndent97))
            width_before = indent - base_indent
        elif method == TableGridFromCellWidth.WidthBeforeType.AttrDirect:
            # Tests like TestCeller1 seem to use the value from the special attribute.
            width_before = self.get_width_before_from_attributes(row.table_pr)
        elif method == TableGridFromCellWidth.WidthBeforeType.FromDxaDocRtfAttributes:
            # Use the value computed from the attributes specifying row position explicitly.
            width_before = self.get_width_before_from_dxa_doc_rtf_attributes(row.table_pr)
        else:
            raise InvalidOperationException("Unknown widthBefore getting method.")
        return width_before

    @property
    def grid_after(self) -> int:
        return self.__grid_after

    @property
    def grid_before(self) -> int:
        return self.__grid_before

    def is_last_cell(self) -> bool:
        return (self.__grid_spans is not None) and (self.__cell_index >= len(self.__grid_spans))

    @staticmethod
    def is_width_before_applicable(table: 'Table') -> bool:
        from aspose.words_foss.model.tables import docrtfgridhandler  # written after this group: late import

        # Relying on doc/rtf specific attributes makes no sense for other formats.
        # Always rely on widthBefore for formats other than doc/rtf.
        if not docrtfgridhandler.is_grid_stored_in_cell_widths(table):
            return True

        # Check if width before is (was) actually present for a row at the time of reading.
        # Discarded width before values specified in percent units count as well.
        for row in table.rows:
            width_before = row.table_pr.get_direct_attr(tableattr.WidthBefore)
            if width_before is not None and not width_before.is_percent:
                return True

        return False

    @property
    def leftmost_row_position(self) -> int:
        return self.__leftmost_row_position

    @leftmost_row_position.setter
    def leftmost_row_position(self, value: int) -> None:
        self.__leftmost_row_position = value

    def next_cell(self) -> int:
        value = self.__grid_spans[self.__cell_index]
        self.__cell_index += 1
        return value

    def next_row(self, row: Row) -> None:
        column_index = 0
        self.__cell_index = 0

        # Calculate before and grid before.
        width_before = self.get_width_before_row(row)
        # Do not remove gridBefore common for all rows for the "old" grid algorithm to preserve the current behavior.
        if self.__width_before_method != TableGridFromCellWidth.WidthBeforeType.AttrRevisionAware:
            width_before -= self.leftmost_row_position

        indent = 0
        while indent < width_before and column_index < len(self.__column_widths):
            indent += self.__column_widths[column_index]
            column_index += 1

        self.__before = width_before
        self.__grid_before = column_index

        # Calculate grid spans.
        cells = row.cells
        cell_count = cells.count
        self.__grid_spans = [0] * cell_count

        for cell_index in range(cell_count):
            cell = cells[cell_index]
            cell_width = int(cell.cell_pr.fetch_attr(cellattr.Width, self.__revisions_view))
            grid_span = self.get_grid_span(column_index, cell_width)
            self.__grid_spans[cell_index] = grid_span
            column_index += grid_span

        # Calculate after and grid after.
        width_after = row.table_pr.fetch_attr(tableattr.WidthAfter, self.__revisions_view)
        self.__after = width_after.value_twips_safe
        self.__grid_after = len(self.__column_widths) - column_index

        if self.__grid_after == 0:
            # There are no columns after the row in the constructed grid, so there is no width after the row,
            # even if it is specified in the row properties.
            self.__after = 0

    def to_int_list(self) -> IntList:
        width_list = IntList(len(self.column_widths))
        for column in self.column_widths:
            width_list.add(column)

        return width_list

    @property
    def width_before_method(self) -> 'TableGridFromCellWidth.WidthBeforeType':
        return self.__width_before_method

    @staticmethod
    def width_tolerance() -> int:
        return 1
