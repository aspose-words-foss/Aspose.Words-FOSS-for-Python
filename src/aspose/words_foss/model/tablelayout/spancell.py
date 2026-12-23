from typing import overload

from aspose.words_foss.model.tablelayout import extensions
from aspose.words_foss.model.tables.cell import Cell


class SpanCell:
    """A horizontal merge span of a cell. A value type: it is immutable, so copies are never observable."""

    @overload
    def __init__(self, cell: Cell, columnIndex: int, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, cell: Cell = ..., columnIndex: int = ..., /) -> None:
        if cell is ... and columnIndex is ...:
            # The parameterless constructor C# gives every struct: every field zero.
            self.__cell = None
            self.__span = 0
            self.__column_index = 0
            return
        self.__cell = cell
        self.__column_index = columnIndex

        self.__span = extensions.get_horizontal_merge_span(cell)
        # The object should be created for multi-column cells only.

    @property
    def cell(self) -> Cell:
        return self.__cell

    @property
    def column_index(self) -> int:
        return self.__column_index

    @property
    def span(self) -> int:
        return self.__span

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SpanCell):
            return NotImplemented
        return (self.__cell is other.__cell
                and self.__span == other.__span
                and self.__column_index == other.__column_index)

    def __hash__(self) -> int:
        return hash((id(self.__cell), self.__span, self.__column_index))