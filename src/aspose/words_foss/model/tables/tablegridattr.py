from __future__ import annotations

from typing import overload

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.model.tables.gridstate import GridState
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    GridState = _lazy_import(globals(), 'GridState', 'aspose.words_foss.model.tables.gridstate', 'GridState')


class TableGridAttr(IComplexAttr):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, columnWidths: IntList, /) -> None: ...
    def __init__(self, columnWidths: IntList = ..., /) -> None:
        self.__columns: IntList
        self.__state: GridState = GridState(0)
        if columnWidths is ...:
            # Empty column list.
            self.__columns = IntList()
        else:
            self.__columns = columnWidths

    @property
    def columns(self) -> IntList:
        return self.__columns

    @columns.setter
    def columns(self, value: IntList) -> None:
        self.__columns = value

    def deep_clone_complex_attr(self) -> IComplexAttr:
        cloned_columns = IntList(self.columns.count)
        cloned_columns.add_range(self.columns)

        cloned_grid = TableGridAttr(cloned_columns)

        cloned_grid.state = self.state

        return cloned_grid

    def equals(self, obj: object) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if type(obj) is not TableGridAttr:
            return False

        other_grid: TableGridAttr = obj
        return self.columns.equals(other_grid.columns) and (self.state == other_grid.state)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        # It is not actually used. It is overridden because Equals() is overridden.
        # alexnosk: modified for C++ porting.
        hash_value = int(self.state)
        for i in range(self.__columns.count):
            hash_value ^= self.__columns[i]

        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()

    @staticmethod
    def is_applied(grid: TableGridAttr) -> bool:
        return (grid is not None) and (grid.state == GridState.Applied)

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    @property
    def state(self) -> GridState:
        return self.__state

    @state.setter
    def state(self, value: GridState) -> None:
        self.__state = value

    def to_lis_array(self) -> list[int]:
        columns: list[int] = [0] * self.columns.count
        for i in range(self.columns.count):
            twips = self.columns[i]
            columns[i] = convertutilcore.twip_to_li(twips)

        return columns