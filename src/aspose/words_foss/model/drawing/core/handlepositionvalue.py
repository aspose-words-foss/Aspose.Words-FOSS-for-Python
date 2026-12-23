from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.handlepositiontype import HandlePositionType
else:
    HandlePositionType = _lazy_import(globals(), 'HandlePositionType', 'aspose.words_foss.model.drawing.core.handlepositiontype', 'HandlePositionType')


class HandlePositionValue:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, type: HandlePositionType, value: int, /) -> None: ...
    @overload
    def __init__(self, packedValue: int, /) -> None: ...
    def __init__(self, type: HandlePositionType | int = ..., value: int = ..., /) -> None:
        if value is not ...:
            self.__type = type
            self.__value = value
            return
        if type is ...:
            self.__type = HandlePositionType.Unknown
            self.__value = 0
            return
        packed = type
        self.__type = HandlePositionType.Unknown
        self.__value = 0
        if packed == 0x00000000:
            self.__type = HandlePositionType.LeftTop
        elif packed == 0x00000001:
            self.__type = HandlePositionType.RightBottom
        elif packed == 0x00000002:
            self.__type = HandlePositionType.Center
        elif 0x00000003 <= packed <= 0x00000084:
            self.__type = HandlePositionType.Formula
            self.__value = packed - 0x00000003
        else:
            self.__type = HandlePositionType.Adjust
            self.__value = packed - 0x00000100

    @property
    def packed_value(self) -> int:
        t = self.__type
        if t == HandlePositionType.LeftTop:
            return 0x00000000
        if t == HandlePositionType.RightBottom:
            return 0x00000001
        if t == HandlePositionType.Center:
            return 0x00000002
        if t == HandlePositionType.Formula:
            return 0x00000003 + self.__value
        if t == HandlePositionType.Adjust:
            return 0x00000100 + self.__value
        return self.__value

    @property
    def type_(self) -> HandlePositionType:
        return self.__type

    @property
    def value(self) -> int:
        return self.__value