from __future__ import annotations
from aspose.foundation.fonts.truetype.tttable import TTTable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.foundation.fonts.truetype.verticalmetric import VerticalMetric
else:
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    VerticalMetric = _lazy_import(globals(), 'VerticalMetric', 'aspose.foundation.fonts.truetype.verticalmetric', 'VerticalMetric')


class VerticalMetrics(TTTable):
    def __init__(self, reader: BigEndianBinaryReader, vMetricCount: int, glyphCount: int) -> None:
        super().__init__()
        # WORDSNET-25754 Customer font has malformed vmtx table. Number of metrics is larger than glyph count.
        if vMetricCount > glyphCount:
            vMetricCount = glyphCount

        self.HeightPairs: list[VerticalMetric] = [VerticalMetric(reader) for _ in range(vMetricCount)]

        # Read array of top side bearings at the end of the table.
        bearings_count = glyphCount - vMetricCount
        self.TopSideBearings: list[int] = [reader.read_int_16() for _ in range(bearings_count)]

    def get_v_metric(self, glyphIndex: int) -> VerticalMetric:
        # There could be fewer glyph heights than glyphs,
        # in this case use the last glyph height according to the spec.
        height_count = len(self.HeightPairs)
        if glyphIndex < height_count:
            if not 0 <= glyphIndex < height_count:
                raise IndexOutOfRangeException()
            return self.HeightPairs[glyphIndex]
        else:
            last_index = height_count - 1
            if not 0 <= last_index < height_count:
                raise IndexOutOfRangeException()
            last_metric = self.HeightPairs[last_index]
            bearing_index = glyphIndex - height_count
            if not 0 <= bearing_index < len(self.TopSideBearings):
                raise IndexOutOfRangeException()
            top_side_bearing = self.TopSideBearings[bearing_index]
            return VerticalMetric(last_metric.AdvanceHeight, top_side_bearing)

    def write(self, writer: BigEndianBinaryWriter) -> None:
        for pair in self.HeightPairs:
            pair.write(writer)

        for side_bearing in self.TopSideBearings:
            writer.write_u_int_16(side_bearing)