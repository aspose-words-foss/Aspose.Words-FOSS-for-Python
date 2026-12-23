from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
else:
    BigEndianBinaryReader = _lazy_import(globals(), 'BigEndianBinaryReader', 'aspose.foundation.io.bigendianbinaryreader', 'BigEndianBinaryReader')


class HorizontalMetric:
    @overload
    def __init__(self, advanceWidth: int, leftSideBearing: int, /) -> None: ...
    @overload
    def __init__(self, reader: BigEndianBinaryReader, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, advanceWidth: int | BigEndianBinaryReader = ..., leftSideBearing: int = ..., /) -> None:
        if advanceWidth is ...:
            # the parameterless constructor C# gives every struct: every field is zero
            self.__advance_width = 0
            self.__left_side_bearing = 0
        elif isinstance(advanceWidth, BigEndianBinaryReader):
            reader = advanceWidth
            # kvk: Specification says that AdvanceWidth is USHORT but MS Word and FontLab Studio reads this value as SHORT.
            self.__advance_width = reader.read_int_16()
            self.__left_side_bearing = reader.read_int_16()
        else:
            self.__advance_width = advanceWidth
            self.__left_side_bearing = leftSideBearing

    @property
    def advance_width(self) -> int:
        return self.__advance_width

    @property
    def left_side_bearing(self) -> int:
        return self.__left_side_bearing

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_int_16(self.__advance_width)
        writer.write_int_16(self.__left_side_bearing)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, HorizontalMetric):
            return NotImplemented
        return (self.__advance_width == other.__advance_width
                and self.__left_side_bearing == other.__left_side_bearing)

    def __hash__(self) -> int:
        return hash((self.__advance_width, self.__left_side_bearing))