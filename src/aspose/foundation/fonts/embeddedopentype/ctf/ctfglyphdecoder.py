from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
from aspose.foundation.fonts.truetype.compositeglyftablerecord import CompositeGlyfTableRecord
from aspose.foundation.fonts.embeddedopentype.ctf.ctfglyphdecodercontext import CtfGlyphDecoderContext
from aspose.foundation.fonts.embeddedopentype.ctf.ctfglyphpoint import CtfGlyphPoint
from dotnet.encoding import MemoryStream
from dotnet.exceptions import IndexOutOfRangeException
from aspose.foundation.fonts.truetype.fontheader import FontHeader
from aspose.foundation.fonts.truetype.glyftablerecord import GlyfTableRecord
from aspose.foundation.collections.auto.intlist import IntList
from aspose.foundation.fonts.sfnt.sfntbuilder import SfntBuilder
from aspose.foundation.fonts.truetype.simpleglyfpoint import SimpleGlyfPoint
from aspose.foundation.fonts.truetype.simpleglyftablerecord import SimpleGlyfTableRecord
from aspose.foundation.fonts.truetype.ttlocatable import TTLocaTable
from aspose.foundation.fonts.embeddedopentype.ctf.ushort255 import UShort255
from aspose.foundation.fonts.truetype import opentypetabletag
from aspose.foundation.fonts.embeddedopentype.ctf import short255
from aspose.foundation.io import streamutil
from aspose.foundation.fonts.truetype import ttinstructionsutil

__hop_3_code: int = 251
__hop_4_code: int = 252


def decode_composite_glyph(context: CtfGlyphDecoderContext) -> GlyfTableRecord:
    num_contours = context.glyph_table_reader.read_int_16()
    glyf = CompositeGlyfTableRecord()
    glyf.num_contours = num_contours
    glyf.x_min = context.glyph_table_reader.read_int_16()
    glyf.y_min = context.glyph_table_reader.read_int_16()
    glyf.x_max = context.glyph_table_reader.read_int_16()
    glyf.y_max = context.glyph_table_reader.read_int_16()

    # Internal data of composite glyph is not encoded so we can read it as TrueType data.
    glyf.read_components(context.glyph_table_reader)

    if glyf.we_have_instructions:
        glyf.instructions = decode_instructions(context)

    return glyf


def decode_glyph(context: CtfGlyphDecoderContext) -> GlyfTableRecord:
    num_contours = context.glyph_table_reader.read_int_16()
    base_stream = context.glyph_table_reader.base_stream
    base_stream.seek(base_stream.tell() - 2)

    glyph = (decode_simple_glyph(context) if num_contours >= 0
             else decode_composite_glyph(context))

    return glyph


def decode_glyph_data(sfntBuilder: SfntBuilder, glyphTableData: list[int], glyphPushData: list[int], glyphInstructions: list[int], head: FontHeader) -> None:
    with MemoryStream(glyphTableData) as glyph_table_stream, \
            MemoryStream(glyphPushData) as push_data_stream, \
            MemoryStream(glyphInstructions) as instruction_stream:
        context = CtfGlyphDecoderContext(glyph_table_stream, push_data_stream, instruction_stream)

        with MemoryStream() as glyf_table:
            writer = BigEndianBinaryWriter(glyf_table)

            loca = TTLocaTable()

            while glyph_table_stream.position < glyph_table_stream.length:
                # Loca table contains start positions of each glyph relative to glyf table start.
                loca.glyph_locations.add(((glyf_table.position + 2**31) & 0xFFFFFFFF) - 2**31)

                glyph = decode_glyph(context)

                if not glyph.is_empty:
                    glyph.write(writer)

                # Specification says:
                # Local offsets should be long-aligned, i.e., multiples of 4.
                # Offsets which are not long-aligned may seriously degrade performance of some processors.
                streamutil.seek_to_next_page(glyf_table, 4)

            # Specification says:
            # In the particular case of the last glyph(s), loca[n] will be equal the length of the
            # glyph data ('glyf') table.
            loca.glyph_locations.add(((glyf_table.position + 2**31) & 0xFFFFFFFF) - 2**31)

            # If original font uses short loca we could exceed short values limit by producing more
            # glyph data. So it is better to define which loca version to use after writing glyph data.
            # Or we could optimize glyph writing.
            loca.choose_format()
            head.is_loca_short = loca.is_loca_short

            sfntBuilder.add_table(opentypetabletag.Glyf, glyf_table.to_array())
            sfntBuilder.add_table(opentypetabletag.Loca, loca.to_byte_array())


def decode_instructions(context: CtfGlyphDecoderContext) -> list[int]:
    push_count = UShort255.read(context.glyph_table_reader)
    code_size = UShort255.read(context.glyph_table_reader)

    with MemoryStream() as stream:
        writer = BigEndianBinaryWriter(stream)

        push_values = decode_push_data(context.push_data_reader, push_count)
        ttinstructionsutil.write_push_data(writer, push_values)

        code = context.instructions_reader.read_bytes(code_size)

        writer.write_bytes(code, 0, len(code))

        return stream.to_array()


def decode_push_data(reader: BigEndianBinaryReader, pushCount: int) -> list[int]:
    values = [0] * pushCount

    def load(index: int) -> int:
        # C# checks an array index on every access; a negative one fails too.
        if not 0 <= index < len(values):
            raise IndexOutOfRangeException()
        return values[index]

    def store(index: int, value: int) -> None:
        if not 0 <= index < len(values):
            raise IndexOutOfRangeException()
        values[index] = value

    i = 0
    while i < pushCount:
        # kvk: Read255Short should not be used here because it can return
        # hop3Code or hop4Code in two situations:
        # 1. First byte value is a hop code.
        # 2. Value is encoded by 2 bytes and result equals a hop code.
        # In 2nd situation we should not treat the value as hop code.
        code = reader.read_byte()

        if code == __hop_3_code:
            a = load(i - 2)
            store(i, a)
            i += 1
            store(i, short255.read(reader))
            i += 1
            store(i, a)
            i += 1
        elif code == __hop_4_code:
            a = load(i - 2)
            store(i, a)
            i += 1
            store(i, short255.read(reader))
            i += 1
            store(i, a)
            i += 1
            store(i, short255.read(reader))
            i += 1
            store(i, a)
            i += 1
        else:
            base_stream = reader.base_stream
            base_stream.seek(base_stream.tell() - 1)
            store(i, short255.read(reader))
            i += 1

    return values


def decode_simple_glyph(context: CtfGlyphDecoderContext) -> GlyfTableRecord:
    num_contours = context.glyph_table_reader.read_int_16()

    glyph = SimpleGlyfTableRecord()

    # When numContours = 0x7FFF actual number of contours and bounding box are written further.
    # Otherwise bounding box should be calculated from points coordinates.
    is_bounding_box_present = (num_contours == 0x7FFF)
    if is_bounding_box_present:
        glyph.num_contours = context.glyph_table_reader.read_int_16()
        glyph.x_min = context.glyph_table_reader.read_int_16()
        glyph.y_min = context.glyph_table_reader.read_int_16()
        glyph.x_max = context.glyph_table_reader.read_int_16()
        glyph.y_max = context.glyph_table_reader.read_int_16()
    else:
        glyph.num_contours = num_contours

    # For empty glyph nothing is written further.
    if not glyph.is_empty:
        # Spec says:
        # End point of first contour, number of points in each subsequent contour, cumulative sum should
        # be calculated to define total number of points.
        contour_end_points = IntList(glyph.num_contours)
        current_point_index = 0
        for _ in range(glyph.num_contours):
            current_point_index += UShort255.read(context.glyph_table_reader)
            contour_end_points.add(current_point_index)
        num_points = current_point_index + 1

        # Read points.
        flags = context.glyph_table_reader.read_bytes(num_points)
        glyph.points = [None] * num_points
        for i in range(num_points):
            if not 0 <= i < len(flags):
                raise IndexOutOfRangeException()
            point = CtfGlyphPoint.read(context.glyph_table_reader, flags[i])
            tt_point = SimpleGlyfPoint(point.X, point.Y, point.IsOnCurve,
                                       contour_end_points.contains(i))
            glyph.points[i] = tt_point

        # Now we can calculate bounding box.
        if not is_bounding_box_present:
            glyph.calculate_bounding_box()

        glyph.instructions = decode_instructions(context)

    return glyph