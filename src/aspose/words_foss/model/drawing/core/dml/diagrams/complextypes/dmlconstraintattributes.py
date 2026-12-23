from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlconstraintrelationship import DmlConstraintRelationship
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlconstrainttype import DmlConstraintType
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlelementtype import DmlElementType
else:
    DmlConstraintRelationship = _lazy_import(globals(), 'DmlConstraintRelationship', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlconstraintrelationship', 'DmlConstraintRelationship')
    DmlConstraintType = _lazy_import(globals(), 'DmlConstraintType', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlconstrainttype', 'DmlConstraintType')
    DmlElementType = _lazy_import(globals(), 'DmlElementType', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlelementtype', 'DmlElementType')


def _to_int32(value: int) -> int:
    return ((value + 2**31) & 0xFFFFFFFF) - 2**31


class DmlConstraintAttributes:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, type: DmlConstraintType, /) -> None: ...
    @overload
    def __init__(self, type: DmlConstraintType, forAxis: DmlConstraintRelationship, forName: str, /) -> None: ...
    @overload
    def __init__(self, type: DmlConstraintType, forAxis: DmlConstraintRelationship, forName: str, pointType: DmlElementType, /) -> None: ...
    def __init__(self, type: DmlConstraintType = ..., forAxis: DmlConstraintRelationship = ..., forName: str = ..., pointType: DmlElementType = ..., /) -> None:
        if type is ...:
            type = DmlConstraintType.None_
        if forAxis is ...:
            forAxis = DmlConstraintRelationship.Self
        if forName is ...:
            forName = ""
        if pointType is ...:
            pointType = DmlElementType.All
        self.__type = type
        self.__for = forAxis
        self.__for_name = forName
        self.__point_type = pointType

    @overload
    def equals(self, other: DmlConstraintAttributes, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, other: DmlConstraintAttributes | object, /) -> bool:
        if other is None:
            return False
        if other is self:
            return True
        if type(other) is not type(self):
            return False
        return (
            self.__type == other.__type
            and self.__for == other.__for
            and self.__for_name == other.__for_name
            and self.__point_type == other.__point_type
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def for_(self) -> DmlConstraintRelationship:
        return self.__for

    @property
    def for_name(self) -> str:
        return self.__for_name

    def get_hash_code(self) -> int:
        hash_code = int(self.__type)
        hash_code = _to_int32((hash_code * 397) ^ int(self.__for))
        name_hash = 0 if self.__for_name is None else hash(self.__for_name)
        hash_code = _to_int32((hash_code * 397) ^ name_hash)
        hash_code = _to_int32((hash_code * 397) ^ int(self.__point_type))
        return hash_code

    @property
    def point_type(self) -> DmlElementType:
        return self.__point_type

    @property
    def type_(self) -> DmlConstraintType:
        return self.__type