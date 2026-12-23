from __future__ import annotations
from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intlist import IntList
    from dotnet.exceptions import ArgumentNullException
else:
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')


class TableGridColumnsAttr(IComplexAttr):
    def __init__(self, columnWidths: IntList) -> None:
        if columnWidths is None:
            raise ArgumentNullException("columnWidths")

        self.GridColumns: IntList = columnWidths

    def deep_clone_complex_attr(self) -> IComplexAttr:
        cloned_list = IntList(self.GridColumns.count)
        cloned_list.add_range(self.GridColumns)
        return TableGridColumnsAttr(cloned_list)

    def equals(self, obj: object) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if type(obj) is not TableGridColumnsAttr:
            return False

        return self.GridColumns.equals(obj.GridColumns)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        return self.GridColumns.get_hash_code()

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False