from aspose.foundation.fonts.embeddedopentype.ctf import short255
from aspose.foundation.fonts.truetype import opentypetabletag
from dotnet.encoding import MemoryStream
from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
from aspose.foundation.io.bitbinarywriter import BitBinaryWriter
from aspose.foundation.fonts.truetype.compositeglyftablerecord import CompositeGlyfTableRecord
from aspose.foundation.fonts.embeddedopentype.ctf.ctfencodeddata import CtfEncodedData
from aspose.foundation.fonts.embeddedopentype.ctf.ctfglyphencodercontext import CtfGlyphEncoderContext
from aspose.foundation.fonts.truetype.glyftablerecord import GlyfTableRecord
from aspose.foundation.collections.auto.intlist import IntList
from aspose.foundation.fonts.sfnt.sfntreader import SfntReader
from aspose.foundation.fonts.truetype.simpleglyftablerecord import SimpleGlyfTableRecord
from aspose.foundation.fonts.embeddedopentype.ctf.tripletencoding import TripletEncoding
from aspose.foundation.fonts.truetype.ttinstructionsutil import read_push_data
from aspose.foundation.fonts.truetype.ttlocatable import TTLocaTable
from aspose.foundation.fonts.embeddedopentype.ctf.ushort255 import UShort255

__hop_3_code: int = 251
__hop_4_code: int = 252


def encode_composite_glyph(glyph: CompositeGlyfTableRecord, context: CtfGlyphEncoderContext) -> None:
    glyph.write_num_contours_and_bounding_box(context.glyph_table_writer)
    for component in glyph.components:
        component.write(context.glyph_table_writer)

    if glyph.we_have_instructions:
        encode_instructions(glyph.instructions, context)


def encode_glyph(glyph: GlyfTableRecord, context: CtfGlyphEncoderContext) -> None:
    if glyph.num_contours >= 0:
        encode_simple_glyph(glyph, context)
    else:
        encode_composite_glyph(glyph, context)


def encode_glyph_data(fontReader: SfntReader, isLocaShort: bool) -> CtfEncodedData:
    fontReader.seek_to_table(opentypetabletag.Loca)
    loca = TTLocaTable.read(
        fontReader.binary_reader,
        fontReader.table_record_entries[opentypetabletag.Loca].Length,
        isLocaShort)

    encoded_data = CtfEncodedData()
    with MemoryStream() as encoded_glyph_table_stream, MemoryStream() as encoded_instructions_stream, MemoryStream() as encoded_push_data_stream:
        context = CtfGlyphEncoderContext(
            encoded_glyph_table_stream,
            encoded_push_data_stream,
            encoded_instructions_stream)

        fontReader.seek_to_table(opentypetabletag.Glyf)
        glyph_table_start_position = ((fontReader.base_stream.tell() + 0x80000000) & 0xFFFFFFFF) - 0x80000000
        reader = fontReader.binary_reader
        glyph_locations = loca.glyph_locations
        for i in range(glyph_locations.count - 1):
            # Write zero for duplicated glyphs.
            if ((i + 1) < glyph_locations.count) and (glyph_locations[i] == glyph_locations[i + 1]):
                context.glyph_table_writer.write_int_16(0x0)
                continue

            reader.base_stream.seek(glyph_table_start_position + loca.glyph_locations[i])
            glyph = GlyfTableRecord.read(reader)
            encode_glyph(glyph, context)

        encoded_data.font_table = encoded_glyph_table_stream.to_array()
        encoded_data.push_data = encoded_push_data_stream.to_array()
        encoded_data.instructions = encoded_instructions_stream.to_array()
        return encoded_data


def encode_instructions(instructions: list[int], context: CtfGlyphEncoderContext) -> None:
    with MemoryStream(instructions) as instructions_stream:
        instructions_reader = BigEndianBinaryReader(instructions_stream)
        push_data = read_push_data(instructions_reader)

        # Write push data length.
        UShort255.write(push_data.count & 0xFFFF, context.glyph_table_writer)
        # Write code length.
        code_size = (instructions_stream.length - instructions_stream.position) & 0xFFFF
        UShort255.write(code_size, context.glyph_table_writer)

        encode_push_data(push_data, context.push_data_writer)

        code = instructions_reader.read_bytes(code_size)
        context.instructions_writer.write_bytes(code, 0, len(code))


def encode_push_data(pushData: IntList, writer: BigEndianBinaryWriter) -> None:
    i = 0
    while i < pushData.count:
        a = pushData[i]
        # Check for Hop3 sequence: a hop-code with the same value 'a' was written
        # earlier, so look back for it.
        if (i - 2) >= 0 and (i + 2) < pushData.count and pushData[i - 2] == a and pushData[i + 2] == a:
            # Check for Hop4 sequence.
            hop_code = __hop_4_code if ((i + 4) < pushData.count and pushData[i + 4] == a) else __hop_3_code

            # Write values for Hop3 code.
            writer.write_byte(hop_code)
            short255.write(((pushData[i + 1] + 0x8000) & 0xFFFF) - 0x8000, writer)
            i += 3

            if hop_code == __hop_4_code:
                # Write values for Hop4 code.
                short255.write(((pushData[i] + 0x8000) & 0xFFFF) - 0x8000, writer)
                i += 2
        # Check for Hop3 sequence again, now looking forward.
        elif (i + 4) < pushData.count and pushData[i + 2] == a and pushData[i + 4] == a:
            # Sequence for Hop3 code found.
            short255.write(((a + 0x8000) & 0xFFFF) - 0x8000, writer)
            short255.write(((pushData[i + 1] + 0x8000) & 0xFFFF) - 0x8000, writer)

            # Check for Hop4 sequence.
            hop_code = __hop_4_code if ((i + 6) < pushData.count and pushData[i + 6] == a) else __hop_3_code

            # Write rest values for Hop3 code.
            writer.write_byte(hop_code)
            short255.write(((pushData[i + 3] + 0x8000) & 0xFFFF) - 0x8000, writer)
            i += 5

            if hop_code == __hop_4_code:
                # Write values for Hop4 code.
                short255.write(((pushData[i] + 0x8000) & 0xFFFF) - 0x8000, writer)
                i += 2
        else:
            short255.write(((pushData[i] + 0x8000) & 0xFFFF) - 0x8000, writer)
            i += 1


def encode_simple_glyph(glyph: SimpleGlyfTableRecord, context: CtfGlyphEncoderContext) -> None:
    # The bounding box is not written; the decoder reconstructs it.
    context.glyph_table_writer.write_int_16(glyph.num_contours)

    # If glyph is empty, there is nothing else to write.
    if glyph.is_empty:
        return

    # Write number of points in each contour.
    # The first value is the offset of the second end point.
    number_of_contour_points = -1
    for point in glyph.points:
        number_of_contour_points += 1
        if point.is_end_of_contour:
            UShort255.write(number_of_contour_points & 0xFFFF, context.glyph_table_writer)
            number_of_contour_points = 0

    # Write triple encoding flags for each point.
    flags = [0] * len(glyph.points)
    for i in range(len(flags)):
        point = glyph.points[i]
        flags[i] = TripletEncoding.get_triplet_encoding_index(point.DX, point.DY)
        if not point.is_on_curve:
            flags[i] |= 0x80

        context.glyph_table_writer.write_byte(flags[i])

    # Write coordinates for each point.
    bit_writer = BitBinaryWriter(context.glyph_table_writer.base_stream, True)
    for i in range(len(glyph.points)):
        TripletEncoding.write_triplet(bit_writer, flags[i], glyph.points[i])
    bit_writer.flush()

    # Write glyph instructions.
    encode_instructions(glyph.instructions, context)