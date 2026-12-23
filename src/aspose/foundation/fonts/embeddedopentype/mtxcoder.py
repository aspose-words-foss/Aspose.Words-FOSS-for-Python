from aspose.foundation.fonts.embeddedopentype.ctf import ctfdecoder
from aspose.foundation.fonts.embeddedopentype.ctf import ctfencodeddata
from aspose.foundation.fonts.embeddedopentype.ctf import ctfencoder
from aspose.foundation.fonts.embeddedopentype.lzcomp import lzcompdecoder
from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
from dotnet.encoding import MemoryStream
from dotnet.exceptions import InvalidOperationException
from aspose.foundation.fonts.embeddedopentype.lzcomp.lzcompencoder import LzCompEncoder


def decode(data: list[int]) -> list[int]:
    with MemoryStream(data) as stream:
        reader = BigEndianBinaryReader(stream)

        version = reader.read_byte()
        if version != 3:
            raise InvalidOperationException("Unsupported MTX version.")

        reader.read_u_int_24()
        push_data_offset = reader.read_u_int_24()
        instructions_offset = reader.read_u_int_24()

        if push_data_offset > instructions_offset or instructions_offset >= len(data):
            raise InvalidOperationException("The MTX data is not valid.")

        # (int)stream.Position: a position of this stream is below 2**31, so the cast keeps it.
        lzcomp_encoded_font_tables = reader.read_bytes(push_data_offset - stream.position)
        lzcomp_encoded_push_data = reader.read_bytes(instructions_offset - stream.position)
        lzcomp_encoded_instructions = reader.read_bytes(len(data) - stream.position)

        lzcomp_decoded_font_tables = lzcompdecoder.unpack_data(lzcomp_encoded_font_tables)
        lzcomp_decoded_push_data = lzcompdecoder.unpack_data(lzcomp_encoded_push_data)
        lzcomp_decoded_instructions = lzcompdecoder.unpack_data(lzcomp_encoded_instructions)

        return ctfdecoder.decode(lzcomp_decoded_font_tables, lzcomp_decoded_push_data, lzcomp_decoded_instructions)


def encode(openTypeFont: list[int]) -> list[int]:
    with MemoryStream() as out_stream:
        writer = BigEndianBinaryWriter(out_stream)
        # Write MTX version.
        writer.write_byte(3)
        # Copy limit. This value is not used for a moment.
        writer.write_u_int_24(0xFFFFFF)

        ctf_encoded_data = ctfencoder.encode(openTypeFont)
        if ctf_encoded_data is None:
            return None

        lzcomp_encoded_font_tables = LzCompEncoder.pack_data(ctf_encoded_data.font_table)
        lzcomp_encoded_push_data = LzCompEncoder.pack_data(ctf_encoded_data.push_data)
        lzcomp_encoded_instructions = LzCompEncoder.pack_data(ctf_encoded_data.instructions)

        # MTX header is 10 bytes length.
        mtx_header_length = 10
        push_data_offset = mtx_header_length + len(lzcomp_encoded_font_tables)
        instructions_offset = len(lzcomp_encoded_push_data) + push_data_offset

        writer.write_u_int_24(push_data_offset)
        writer.write_u_int_24(instructions_offset)

        writer.write_bytes(lzcomp_encoded_font_tables)
        writer.write_bytes(lzcomp_encoded_push_data)
        writer.write_bytes(lzcomp_encoded_instructions)

        return out_stream.to_array()