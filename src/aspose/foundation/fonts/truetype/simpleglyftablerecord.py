from __future__ import annotations

from aspose.foundation.fonts.truetype.glyftablerecord import GlyfTableRecord
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from aspose.foundation.base.bitutil import is_set_byte
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.foundation.fonts.truetype.simpleglyfpoint import SimpleGlyfPoint
else:
    is_set_byte = _lazy_import(globals(), 'is_set_byte', 'aspose.foundation.base.bitutil', 'is_set_byte')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    SimpleGlyfPoint = _lazy_import(globals(), 'SimpleGlyfPoint', 'aspose.foundation.fonts.truetype.simpleglyfpoint', 'SimpleGlyfPoint')


def _to_short(value: int) -> int:
    return ((value + 0x8000) & 0xFFFF) - 0x8000


def _abs_short(value: int) -> int:
    # Math.Abs(short) throws for the minimum value.
    if value == -0x8000:
        raise OverflowError("Negating the minimum value of a twos complement number is invalid.")
    return abs(value)


class SimpleGlyfTableRecord(GlyfTableRecord):
    __flag_on_curve: int = 0x01
    __flag_short_x: int = 0x02
    __flag_short_y: int = 0x04
    __flag_repeat: int = 0x08
    __flag_positive_short_or_same_x: int = 0x10
    __flag_positive_short_or_same_y: int = 0x20
    __flag_overlap_simple: int = 0x40

    __instructions: list[int] | None = None
    __points: list[SimpleGlyfPoint] | None = None

    @property
    def instructions(self) -> list[int]:
        return self.__instructions

    @instructions.setter
    def instructions(self, value: list[int]) -> None:
        self.__instructions = value

    @property
    def points(self) -> list[SimpleGlyfPoint]:
        return self.__points

    @points.setter
    def points(self, value: list[SimpleGlyfPoint]) -> None:
        self.__points = value

    def build_flags(self) -> list[int]:
        points = self.points
        flags = [0] * len(points)
        for i in range(len(points)):
            point = points[i]
            flag = 0
            if point.is_on_curve:
                flag += self.__flag_on_curve
            if point.is_overlap:
                flag += self.__flag_overlap_simple
            flag += SimpleGlyfTableRecord.select_coordinate_flag(
                point.DX, self.__flag_short_x, self.__flag_positive_short_or_same_x)
            flag += SimpleGlyfTableRecord.select_coordinate_flag(
                point.DY, self.__flag_short_y, self.__flag_positive_short_or_same_y)
            flags[i] = flag
        return flags

    def calculate_bounding_box(self) -> None:
        points = self.points
        if len(points) == 0:
            return

        cur_x = points[0].DX
        cur_y = points[0].DY
        self.x_min = cur_x
        self.x_max = cur_x
        self.y_min = cur_y
        self.y_max = cur_y

        for i in range(1, len(points)):
            cur_x = _to_short(cur_x + points[i].DX)
            cur_y = _to_short(cur_y + points[i].DY)

            self.x_min = min(self.x_min, cur_x)
            self.x_max = max(self.x_max, cur_x)
            self.y_min = min(self.y_min, cur_y)
            self.y_max = max(self.y_max, cur_y)

    @staticmethod
    def read_contour_end_points(reader: BigEndianBinaryReader, numContours: int) -> IntList:
        result = IntList(numContours)
        for _ in range(numContours):
            result.add(reader.read_u_int_16())
        result.sort()
        return result

    @staticmethod
    def read_points_count(reader: BigEndianBinaryReader, numContours: int) -> int:
        contour_end_points = SimpleGlyfTableRecord.read_contour_end_points(reader, numContours)
        return contour_end_points[contour_end_points.count - 1] + 1

    @staticmethod
    def read_simple_record(reader: BigEndianBinaryReader) -> SimpleGlyfTableRecord:
        record = SimpleGlyfTableRecord()
        record.read_header(reader)

        if record.is_empty:
            return record

        contour_end_points = SimpleGlyfTableRecord.read_contour_end_points(reader, record.num_contours)

        # Points count equals last contour end point + 1.
        points_count = 1 + contour_end_points[record.num_contours - 1]

        instructions_length = reader.read_u_int_16()
        record.instructions = reader.read_bytes(instructions_length)

        flags = [0] * points_count
        flag_index = 0
        while flag_index < points_count:
            flag = reader.read_byte()
            flags[flag_index] = flag
            flag_index += 1

            if is_set_byte(flag, SimpleGlyfTableRecord.__flag_repeat):
                # If FlagRepeat is set, the next byte specifies the number of additional
                # times this set of flags is to be repeated.
                count = reader.read_byte()
                for _ in range(count):
                    flags[flag_index] = flag
                    flag_index += 1

        x_coordinates = [0] * points_count
        for i in range(points_count):
            x_coordinates[i] = SimpleGlyfTableRecord.read_xy_value(
                reader,
                is_set_byte(flags[i], SimpleGlyfTableRecord.__flag_short_x),
                is_set_byte(flags[i], SimpleGlyfTableRecord.__flag_positive_short_or_same_x))

        y_coordinates = [0] * points_count
        for i in range(points_count):
            y_coordinates[i] = SimpleGlyfTableRecord.read_xy_value(
                reader,
                is_set_byte(flags[i], SimpleGlyfTableRecord.__flag_short_y),
                is_set_byte(flags[i], SimpleGlyfTableRecord.__flag_positive_short_or_same_y))

        # Build points array.
        points: list[SimpleGlyfPoint] = []
        for i in range(points_count):
            point = SimpleGlyfPoint(
                x_coordinates[i],
                y_coordinates[i],
                is_set_byte(flags[i], SimpleGlyfTableRecord.__flag_on_curve),
                contour_end_points.contains(i),
                is_set_byte(flags[i], SimpleGlyfTableRecord.__flag_overlap_simple))
            points.append(point)
        record.points = points
        return record

    @staticmethod
    def read_xy_value(reader: BigEndianBinaryReader, isShort: bool, isPositiveOrSame: bool) -> int:
        # isShort means value is written as 8-bit unsigned, 16-bit signed otherwise.
        # isPositiveOrSame for short values means actual value is positive, negative otherwise.
        # isPositiveOrSame for long values means that this value is 0.
        if isShort:
            return _to_short(reader.read_byte() * (1 if isPositiveOrSame else -1))
        return 0 if isPositiveOrSame else reader.read_int_16()

    @staticmethod
    def select_coordinate_flag(coord: int, shortFlag: int, sameOrPositiveFlag: int) -> int:
        result = 0
        if coord == 0:
            result += sameOrPositiveFlag
        elif _abs_short(coord) <= 255:
            result += shortFlag
            if coord >= 0:
                result += sameOrPositiveFlag
        return result

    def write(self, writer: BigEndianBinaryWriter) -> None:
        # Empty glyphs could be written as 0 bytes. So do it always.
        if self.is_empty:
            return

        self.write_num_contours_and_bounding_box(writer)
        self.write_contour_end_points(writer)
        self.write_instructions(writer)
        self.write_points(writer)

    def write_contour_end_points(self, writer: BigEndianBinaryWriter) -> None:
        points = self.points
        for i in range(len(points)):
            if points[i].is_end_of_contour:
                writer.write_u_int_16(i)

    @staticmethod
    def write_coordinate(writer: BigEndianBinaryWriter, value: int, isShort: bool, isPositiveOrSame: bool) -> None:
        if isShort:
            writer.write_byte(_abs_short(value) & 0xFF)
        elif not isPositiveOrSame:
            writer.write_int_16(value)

    @staticmethod
    def write_flags(writer: BigEndianBinaryWriter, flags: list[int]) -> None:
        i = 0
        while i < len(flags):
            flag = flags[i]
            i += 1

            repeat_count = 0
            while i + repeat_count < len(flags) and flags[i + repeat_count] == flag and repeat_count != 255:
                repeat_count += 1

            if repeat_count > 1:
                writer.write_byte((flag + SimpleGlyfTableRecord.__flag_repeat) & 0xFF)
                writer.write_byte(repeat_count)
                i += repeat_count
            else:
                writer.write_byte(flag)

    def write_instructions(self, writer: BigEndianBinaryWriter) -> None:
        instructions = self.instructions
        writer.write_u_int_16(len(instructions))
        writer.write_bytes(instructions, 0, len(instructions))

    def write_points(self, writer: BigEndianBinaryWriter) -> None:
        flags = self.build_flags()
        SimpleGlyfTableRecord.write_flags(writer, flags)
        self.write_x_coordinates(writer, flags)
        self.write_y_coordinates(writer, flags)

    def write_x_coordinates(self, writer: BigEndianBinaryWriter, flags: list[int]) -> None:
        points = self.points
        for i in range(len(points)):
            flag = flags[i]
            SimpleGlyfTableRecord.write_coordinate(
                writer,
                points[i].DX,
                is_set_byte(flag, SimpleGlyfTableRecord.__flag_short_x),
                is_set_byte(flag, SimpleGlyfTableRecord.__flag_positive_short_or_same_x))

    def write_y_coordinates(self, writer: BigEndianBinaryWriter, flags: list[int]) -> None:
        points = self.points
        for i in range(len(points)):
            flag = flags[i]
            SimpleGlyfTableRecord.write_coordinate(
                writer,
                points[i].DY,
                is_set_byte(flag, SimpleGlyfTableRecord.__flag_short_y),
                is_set_byte(flag, SimpleGlyfTableRecord.__flag_positive_short_or_same_y))