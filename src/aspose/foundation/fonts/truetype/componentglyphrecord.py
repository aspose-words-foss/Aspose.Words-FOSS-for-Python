from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from aspose.foundation.base.fixedpoint2dot14 import FixedPoint2Dot14
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    FixedPoint2Dot14 = _lazy_import(globals(), 'FixedPoint2Dot14', 'aspose.foundation.base.fixedpoint2dot14', 'FixedPoint2Dot14')


class ComponentGlyphRecord:
    FlagsArg1And2AreWords: int = 0x0001
    FlagsArgsAreXyValues: int = 0x0002
    FlagsRoundXyToGrid: int = 0x0004
    FlagsWeHaveAScale: int = 0x0008
    FlagsMoreComponents: int = 0x0020
    FlagsWeHaveXAndYScale: int = 0x0040
    FlagsWeHaveATwoByTwo: int = 0x0080
    FlagsWeHaveInstructions: int = 0x0100
    FlagsUseMyMetrics: int = 0x0200
    FlagsOverlapCompound: int = 0x0400
    FlagsScaledComponentOffset: int = 0x0800
    FlagsUnscaledComponentOffset: int = 0x1000

    def __init__(self) -> None:
        self.__flags = 0
        self.__glyph_index = 0
        self.__arg_1 = 0
        self.__arg_2 = 0
        self.__x_scale = None
        self.__y_scale = None
        self.__scale_01 = None
        self.__scale_10 = None

    @property
    def actual_scaled_component_offset(self) -> bool:
        return not self.unscaled_component_offset and self.scaled_component_offset

    @property
    def arg_1(self) -> int:
        return self.__arg_1

    @arg_1.setter
    def arg_1(self, value: int) -> None:
        self.__arg_1 = value

    @property
    def arg_1_and_2_are_words(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.flags, ComponentGlyphRecord.FlagsArg1And2AreWords
        )

    @property
    def arg_2(self) -> int:
        return self.__arg_2

    @arg_2.setter
    def arg_2(self, value: int) -> None:
        self.__arg_2 = value

    @property
    def args_are_xy_values(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.flags, ComponentGlyphRecord.FlagsArgsAreXyValues
        )

    @property
    def flags(self) -> int:
        return self.__flags

    @flags.setter
    def flags(self, value: int) -> None:
        self.__flags = value

    @property
    def glyph_index(self) -> int:
        return self.__glyph_index

    @glyph_index.setter
    def glyph_index(self, value: int) -> None:
        self.__glyph_index = value

    @property
    def more_components(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.flags, ComponentGlyphRecord.FlagsMoreComponents
        )

    @property
    def overlap_compound(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.flags, ComponentGlyphRecord.FlagsOverlapCompound
        )

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> ComponentGlyphRecord:
        result = ComponentGlyphRecord()
        result.flags = reader.read_u_int_16()
        result.glyph_index = reader.read_u_int_16()
        result.read_args(reader)
        result.read_scale(reader)
        return result

    def read_args(self, reader: BigEndianBinaryReader) -> None:
        if self.arg_1_and_2_are_words and self.args_are_xy_values:
            self.arg_1 = reader.read_int_16()
            self.arg_2 = reader.read_int_16()
        elif self.arg_1_and_2_are_words and not self.args_are_xy_values:
            self.arg_1 = reader.read_u_int_16()
            self.arg_2 = reader.read_u_int_16()
        elif not self.arg_1_and_2_are_words and self.args_are_xy_values:
            self.arg_1 = reader.read_s_byte()
            self.arg_2 = reader.read_s_byte()
        elif not self.arg_1_and_2_are_words and not self.args_are_xy_values:
            self.arg_1 = reader.read_byte()
            self.arg_2 = reader.read_byte()

    def read_scale(self, reader: BigEndianBinaryReader) -> None:
        if self.we_have_a_scale:
            self.x_scale = FixedPoint2Dot14(reader.read_int_16())
        elif self.we_have_x_and_y_scale:
            self.x_scale = FixedPoint2Dot14(reader.read_int_16())
            self.y_scale = FixedPoint2Dot14(reader.read_int_16())
        elif self.we_have_a_two_by_two:
            self.x_scale = FixedPoint2Dot14(reader.read_int_16())
            self.scale_01 = FixedPoint2Dot14(reader.read_int_16())
            self.scale_10 = FixedPoint2Dot14(reader.read_int_16())
            self.y_scale = FixedPoint2Dot14(reader.read_int_16())

    @property
    def round_xy_to_grid(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.flags, ComponentGlyphRecord.FlagsRoundXyToGrid
        )

    @property
    def scale_01(self) -> FixedPoint2Dot14:
        return self.__scale_01

    @scale_01.setter
    def scale_01(self, value: FixedPoint2Dot14) -> None:
        self.__scale_01 = value

    @property
    def scale_10(self) -> FixedPoint2Dot14:
        return self.__scale_10

    @scale_10.setter
    def scale_10(self, value: FixedPoint2Dot14) -> None:
        self.__scale_10 = value

    @property
    def scaled_component_offset(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.flags, ComponentGlyphRecord.FlagsScaledComponentOffset
        )

    @property
    def unscaled_component_offset(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.flags, ComponentGlyphRecord.FlagsUnscaledComponentOffset
        )

    def update_xy_size_flag(self) -> None:
        # Update Arg1And2AreWords flag after updating args for the case of X/Y values.
        # For now only increase the size if it is required.
        if not self.arg_1_and_2_are_words and (
            ComponentGlyphRecord.value_exceeds_s_byte(self.arg_1)
            or ComponentGlyphRecord.value_exceeds_s_byte(self.arg_2)
        ):
            self.flags = (
                self.flags | ComponentGlyphRecord.FlagsArg1And2AreWords
            ) & 0xFFFF

    @property
    def use_my_metrics(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.flags, ComponentGlyphRecord.FlagsUseMyMetrics
        )

    @staticmethod
    def value_exceeds_s_byte(value: int) -> bool:
        return value > 127 or value < -128

    @property
    def we_have_a_scale(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.flags, ComponentGlyphRecord.FlagsWeHaveAScale
        )

    @property
    def we_have_a_two_by_two(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.flags, ComponentGlyphRecord.FlagsWeHaveATwoByTwo
        )

    @property
    def we_have_instructions(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.flags, ComponentGlyphRecord.FlagsWeHaveInstructions
        )

    @property
    def we_have_x_and_y_scale(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.flags, ComponentGlyphRecord.FlagsWeHaveXAndYScale
        )

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_u_int_16(self.flags)
        writer.write_u_int_16(self.glyph_index)
        self.write_args(writer)
        self.write_scale(writer)

    def write_args(self, writer: BigEndianBinaryWriter) -> None:
        if self.arg_1_and_2_are_words and self.args_are_xy_values:
            writer.write_int_16(self.arg_1)
            writer.write_int_16(self.arg_2)
        elif self.arg_1_and_2_are_words and not self.args_are_xy_values:
            writer.write_u_int_16(self.arg_1)
            writer.write_u_int_16(self.arg_2)
        elif not self.arg_1_and_2_are_words and self.args_are_xy_values:
            writer.write_s_byte(self.arg_1)
            writer.write_s_byte(self.arg_2)
        elif not self.arg_1_and_2_are_words and not self.args_are_xy_values:
            writer.write_byte(self.arg_1 & 0xFF)
            writer.write_byte(self.arg_2 & 0xFF)

    def write_scale(self, writer: BigEndianBinaryWriter) -> None:
        if self.we_have_a_scale:
            writer.write_int_16(self.x_scale.value)
        elif self.we_have_x_and_y_scale:
            writer.write_int_16(self.x_scale.value)
            writer.write_int_16(self.y_scale.value)
        elif self.we_have_a_two_by_two:
            writer.write_int_16(self.x_scale.value)
            writer.write_int_16(self.scale_01.value)
            writer.write_int_16(self.scale_10.value)
            writer.write_int_16(self.y_scale.value)

    @property
    def x_scale(self) -> FixedPoint2Dot14:
        return self.__x_scale

    @x_scale.setter
    def x_scale(self, value: FixedPoint2Dot14) -> None:
        self.__x_scale = value

    @property
    def y_scale(self) -> FixedPoint2Dot14:
        return self.__y_scale

    @y_scale.setter
    def y_scale(self, value: FixedPoint2Dot14) -> None:
        self.__y_scale = value