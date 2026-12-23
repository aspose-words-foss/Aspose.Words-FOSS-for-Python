from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
else:
    BigEndianBinaryReader = _lazy_import(globals(), 'BigEndianBinaryReader', 'aspose.foundation.io.bigendianbinaryreader', 'BigEndianBinaryReader')


class VerticalMetric:
    @overload
    def __init__(self, advanceHeight: int, topSideBearing: int, /) -> None: ...
    @overload
    def __init__(self, reader: BigEndianBinaryReader, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, advanceHeight: int | BigEndianBinaryReader = ..., topSideBearing: int = ..., /) -> None:
        if isinstance(advanceHeight, BigEndianBinaryReader):
            # VerticalMetric(BigEndianBinaryReader reader)
            reader = advanceHeight
            self.AdvanceHeight = reader.read_int_16()
            self.TopSideBearing = reader.read_int_16()
        elif advanceHeight is ... and topSideBearing is ...:
            # default(VerticalMetric): every field is zero
            self.AdvanceHeight = 0
            self.TopSideBearing = 0
        else:
            # VerticalMetric(short advanceHeight, short topSideBearing)
            self.AdvanceHeight = advanceHeight
            self.TopSideBearing = topSideBearing

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_int_16(self.AdvanceHeight)
        writer.write_int_16(self.TopSideBearing)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, VerticalMetric):
            return NotImplemented
        return self.AdvanceHeight == other.AdvanceHeight and self.TopSideBearing == other.TopSideBearing

    def __hash__(self) -> int:
        return hash((self.AdvanceHeight, self.TopSideBearing))