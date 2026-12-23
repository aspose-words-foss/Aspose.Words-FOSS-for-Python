from __future__ import annotations

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter


class GlyfTableRecord:
    # The auto-properties keep their values in these fields; C# starts them at 0.
    __num_contours = 0
    __x_min = 0
    __y_min = 0
    __x_max = 0
    __y_max = 0
    __phantom_point_1_x = 0
    __phantom_point_2_x = 0

    def init_phantom_points(self, lsb: int, advance: int) -> None:
        self.phantom_point_1_x = self.x_min - lsb
        self.phantom_point_2_x = self.phantom_point_1_x + advance

    @property
    def is_composite(self) -> bool:
        return self.num_contours < 0

    @property
    def is_empty(self) -> bool:
        return self.num_contours == 0

    @property
    def num_contours(self) -> int:
        return self.__num_contours

    @num_contours.setter
    def num_contours(self, value: int) -> None:
        self.__num_contours = value

    @property
    def phantom_point_1_x(self) -> int:
        return self.__phantom_point_1_x

    @phantom_point_1_x.setter
    def phantom_point_1_x(self, value: int) -> None:
        self.__phantom_point_1_x = value

    @property
    def phantom_point_2_x(self) -> int:
        return self.__phantom_point_2_x

    @phantom_point_2_x.setter
    def phantom_point_2_x(self, value: int) -> None:
        self.__phantom_point_2_x = value

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> GlyfTableRecord:
        num_contours = reader.read_int_16()
        stream = reader.base_stream
        stream.seek(stream.tell() - 2)
        if num_contours < 0:
            from aspose.foundation.fonts.truetype.compositeglyftablerecord import CompositeGlyfTableRecord

            return CompositeGlyfTableRecord.read_composite_record(reader)
        from aspose.foundation.fonts.truetype.simpleglyftablerecord import SimpleGlyfTableRecord

        return SimpleGlyfTableRecord.read_simple_record(reader)

    def read_header(self, reader: BigEndianBinaryReader) -> None:
        self.num_contours = reader.read_int_16()
        self.x_min = reader.read_int_16()
        self.y_min = reader.read_int_16()
        self.x_max = reader.read_int_16()
        self.y_max = reader.read_int_16()

    def write(self, writer: BigEndianBinaryWriter) -> None:
        raise NotImplementedError

    def write_num_contours_and_bounding_box(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_int_16(self.num_contours)
        writer.write_int_16(self.x_min)
        writer.write_int_16(self.y_min)
        writer.write_int_16(self.x_max)
        writer.write_int_16(self.y_max)

    @property
    def x_max(self) -> int:
        return self.__x_max

    @x_max.setter
    def x_max(self, value: int) -> None:
        self.__x_max = value

    @property
    def x_min(self) -> int:
        return self.__x_min

    @x_min.setter
    def x_min(self, value: int) -> None:
        self.__x_min = value

    @property
    def y_max(self) -> int:
        return self.__y_max

    @y_max.setter
    def y_max(self, value: int) -> None:
        self.__y_max = value

    @property
    def y_min(self) -> int:
        return self.__y_min

    @y_min.setter
    def y_min(self, value: int) -> None:
        self.__y_min = value