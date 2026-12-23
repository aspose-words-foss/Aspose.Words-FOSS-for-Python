from __future__ import annotations
import re
from typing import Iterator

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.fields.expressions.references.icellrange import ICellRange
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
    from aspose.words_foss.model.fields.expressions.fieldcontext import FieldContext
    from aspose.words_foss.model.fields import fieldutil
else:
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')


class RectangularCellRange(ICellRange):
    __table_group: int = 2
    __one_cell_group: int = 4
    __range_group: int = 7
    __start_group: int = 8
    __end_group: int = 9
    __cell_range_regex: re.Pattern[str] = re.compile(
        r"^((\w+)\s+)?"  # Table bookmark name (optional).
        r"((([A-Z]+\d+)|(R\d+C\d+))|"  # One cell range (A2 or R2C3).
        r"(([A-Z]+|\d+|[A-Z]+\d+):([A-Z]+|\d+|[A-Z]+\d+)))$",  # Multiple cells range (A2:D2, B:B, 3:4).
        re.IGNORECASE,
    )

    def __init__(self, start: "CellPosition", end: "CellPosition") -> None:
        self.__start: "CellPosition" = start
        self.__end: "CellPosition" = end

    @property
    def always_evaluate_cell_text(self) -> bool:
        return True

    @property
    def empty_cell_value(self) -> Constant:
        return DoubleConstant(0.0)

    @property
    def end(self) -> "CellPosition":
        return self.__end

    def get_enumerator(self) -> Iterator[Cell]:
        return RectangularCellRange.RectangularCellRangeEnumerator(self)

    def __iter__(self):
        return iter(self.get_enumerator())

    @property
    def is_one_cell(self) -> bool:
        from aspose.words_foss.model.fields.expressions.references.cellposition import CellPosition

        return CellPosition.are_same(self.__start, self.__end)

    @property
    def is_rectangular(self) -> bool:
        return True

    @staticmethod
    def parse(table: Table, startName: str, endName: str) -> ICellRange:
        from aspose.words_foss.model.fields.expressions.references.cellposition import CellPosition

        start_cell = CellPosition.try_parse(table, startName, 0)
        end_cell = CellPosition.try_parse(table, endName, 2147483647)
        return RectangularCellRange(start_cell, end_cell) if start_cell is not None and end_cell is not None else None

    @property
    def start(self) -> "CellPosition":
        return self.__start

    @staticmethod
    def try_get_bookmarked_table(context: FieldContext, bookmarkName: str) -> tuple[Constant, Table]:
        table = None

        # SPEED Get a bookmark from a cache.
        bookmark = fieldutil.get_cached_bookmark(context.field, bookmarkName)
        if bookmark is None:
            # No such bookmark in the document.
            return (ErrorConstant(f"!Undefined Bookmark, {bookmarkName.upper()}"), table)

        bookmark_start_table = bookmark.bookmark_start.get_ancestor(NodeType.Table)
        bookmark_end_table = bookmark.bookmark_end.get_ancestor(NodeType.Table)

        is_bookmark_start_valid = bookmark_start_table is not None
        # Word treats okay a situation when a bookmark end is right after a table.
        is_bookmark_end_valid = (
            bookmark_end_table is not None
            or bookmark.bookmark_end.previous_non_annotation_sibling is bookmark_start_table
            or bookmark.bookmark_end.first_non_markup_parent_node.previous_non_annotation_sibling is bookmark_start_table
        )

        if not is_bookmark_end_valid:
            return (ErrorConstant(f"!{bookmarkName} Is Not In Table"), table)

        if not is_bookmark_start_valid:
            return (DoubleConstant(0.0), table)

        table = bookmark_start_table
        return (None, table)

    @staticmethod
    def try_parse(context: FieldContext, name: str, areMultipleCellsAllowed: bool) -> tuple[Constant, ICellRange]:
        range_ = None

        match = RectangularCellRange.__cell_range_regex.search(name)
        if match is None:
            return (None, range_)

        range_table = None
        bookmarked_table = None

        table_name = match.group(RectangularCellRange.__table_group)
        if table_name is not None:
            result, bookmarked_table = RectangularCellRange.try_get_bookmarked_table(context, table_name)
            if result is not None:
                # Something wrong with finding the bookmark.
                return (result, range_)

        if bookmarked_table is not None:
            range_table = bookmarked_table
        elif context.parent_table is not None:
            range_table = context.parent_table

        one_cell_group = match.group(RectangularCellRange.__one_cell_group)
        if one_cell_group is not None:
            # One cell/one row/one column range.
            range_ = RectangularCellRange.parse(range_table, one_cell_group, one_cell_group)
        elif match.group(RectangularCellRange.__range_group) is not None:
            # Rectangular range.
            range_ = RectangularCellRange.parse(
                range_table,
                match.group(RectangularCellRange.__start_group),
                match.group(RectangularCellRange.__end_group),
            )

        if range_ is None:
            if bookmarked_table is not None:
                return (ErrorConstant.create_syntax_error(), range_)
            return (None, range_)

        if range_table is None:
            return (ErrorConstant("!The Formula Not In Table"), range_)

        if not areMultipleCellsAllowed and not range_.is_one_cell:
            return (ErrorConstant.create_syntax_error(), range_)

        return (None, range_)

    class RectangularCellRangeEnumerator:
        def __init__(self, range: ICellRange) -> None:
            self.__range: ICellRange = range
            self.__current_position: "CellPosition" = None
            self.__is_started: bool = False

        def __iter__(self):
            return self

        def __next__(self):
            if not self.move_next():
                raise StopIteration
            return self.current

        @property
        def current(self) -> "Cell | object":
            return self.__current_position.cell if self.__is_started else None

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            one_cell_forward = 1

            if self.__is_started:
                is_new_position_valid = self.__current_position.move_right(one_cell_forward)
            else:
                self.__is_started = True
                self.__current_position = self.__range.start.clone()
                is_new_position_valid = self.__current_position.is_valid

            # Check the range.
            if is_new_position_valid and (
                self.__current_position.column_index <= self.__range.end.column_index
            ):
                return True

            # End of range row. Move down until the first leftmost cell of the range is valid.
            self.__current_position.column_index = 0
            while self.__current_position.move_down(one_cell_forward) and (
                self.__current_position.row_index <= self.__range.end.row_index
            ):
                # Move to leftmost range column.
                if self.__current_position.move_right(self.__range.start.column_index):
                    return True

            # No more rows.
            return False

        def reset(self) -> None:
            self.__is_started = False

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()
