from __future__ import annotations

from aspose.foundation.fonts.truetype.tttable import TTTable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.foundation.fonts.truetype.horizontalmetric import HorizontalMetric
else:
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    HorizontalMetric = _lazy_import(globals(), 'HorizontalMetric', 'aspose.foundation.fonts.truetype.horizontalmetric', 'HorizontalMetric')


class HorizontalMetrics(TTTable):
    def __init__(self, widthPairs: list[HorizontalMetric], leftSideBearings: list[int]) -> None:
        super().__init__()
        self.__width_pairs = widthPairs
        self.__left_side_bearings = leftSideBearings

    def clone(self) -> HorizontalMetrics:
        return HorizontalMetrics(self.__width_pairs, self.__left_side_bearings)

    def get_h_metric(self, glyphIndex: int) -> HorizontalMetric:
        # There could be fewer glyph widths than glyphs,
        # in this case use the last glyph width according to the spec.
        width_count = len(self.__width_pairs)
        if glyphIndex < width_count:
            if glyphIndex < 0:
                raise IndexOutOfRangeException()
            return self.__width_pairs[glyphIndex]

        if width_count == 0:
            raise IndexOutOfRangeException()
        last_metric = self.__width_pairs[width_count - 1]
        bearing_index = glyphIndex - width_count
        if not 0 <= bearing_index < len(self.__left_side_bearings):
            raise IndexOutOfRangeException()
        left_side_bearing = self.__left_side_bearings[bearing_index]
        return HorizontalMetric(last_metric.advance_width, left_side_bearing)

    @property
    def left_side_bearings(self) -> list[int]:
        return self.__left_side_bearings

    @left_side_bearings.setter
    def left_side_bearings(self, value: list[int]) -> None:
        self.__left_side_bearings = value

    @staticmethod
    def read(reader: BigEndianBinaryReader, hMetricCount: int, glyphCount: int) -> HorizontalMetrics:
        width_pairs: list[HorizontalMetric] = []
        for _ in range(hMetricCount):
            width_pairs.append(HorizontalMetric(reader))

        # Read array of left side bearings at the end of the table.
        bearings_count = glyphCount - hMetricCount
        left_side_bearings: list[int] = []
        for _ in range(bearings_count):
            left_side_bearings.append(reader.read_int_16())
        return HorizontalMetrics(width_pairs, left_side_bearings)

    def update_left_side_bearing(self, glyphIndex: int, leftSideBearing: int) -> None:
        width_count = len(self.__width_pairs)
        if glyphIndex < width_count:
            if glyphIndex < 0:
                raise IndexOutOfRangeException()
            self.__width_pairs[glyphIndex] = HorizontalMetric(
                self.__width_pairs[glyphIndex].advance_width, leftSideBearing)
        elif glyphIndex < width_count + len(self.__left_side_bearings):
            self.__left_side_bearings[glyphIndex - width_count] = leftSideBearing
        else:
            pass

    def update_metrics(self, metrics: list[HorizontalMetric]) -> None:
        self.__width_pairs = metrics
        self.__left_side_bearings = []

    @property
    def width_pairs(self) -> list[HorizontalMetric]:
        return self.__width_pairs

    @width_pairs.setter
    def width_pairs(self, value: list[HorizontalMetric]) -> None:
        self.__width_pairs = value

    def write(self, writer: BigEndianBinaryWriter) -> None:
        for width_pair in self.__width_pairs:
            width_pair.write(writer)

        for left_side_bearing in self.__left_side_bearings:
            # a short goes out as its 16-bit pattern
            writer.write_u_int_16(left_side_bearing & 0xFFFF)