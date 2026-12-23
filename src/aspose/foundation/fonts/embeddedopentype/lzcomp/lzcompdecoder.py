import typing
from typing import overload

from aspose.foundation.base import arrayutil
from aspose.foundation.io import streamutil
from aspose.foundation.io.bitbinaryreader import BitBinaryReader
from dotnet.encoding import MemoryStream
from dotnet.exceptions import ArgumentNullException, InvalidOperationException
from aspose.foundation.fonts.embeddedopentype.lzcomp.lzcompdecodercontext import LzCompDecoderContext
from aspose.foundation.fonts.embeddedopentype.lzcomp.lzcompversion import LzCompVersion
from aspose.foundation.fonts.embeddedopentype.lzcomp.rlecoder import RleCoder


def decode_distance(context: LzCompDecoderContext, symbol: int) -> int:
    # C# integer division truncates toward zero: (symbol - 256) / 8.
    s = symbol - 256
    number_distance_ranges = (abs(s) // 8 if s >= 0 else -(abs(s) // 8)) + 1

    distance = 0
    for _ in range(number_distance_ranges):
        bits = context.distance_coder.read_symbol_and_update_tree()
        distance = distance << 3
        distance += bits
    distance += 1

    return distance


def decode_length(context: LzCompDecoderContext, symbol: int) -> int:
    stop_bit_mask = 0x4
    value_mask = 0x3

    # C# % takes the sign of the dividend: (symbol - 256) % 8.
    s = symbol - 256
    bits = abs(s) % 8
    if s < 0:
        bits = -bits

    length = 0
    while True:
        length = length << 2
        length += bits & value_mask
        if (bits & stop_bit_mask) == 0:
            break
        bits = context.length_coder.read_symbol_and_update_tree()
    length += 2

    return length


def decode_lz_comp(reader: BitBinaryReader, outputLength: int) -> list[int]:
    if outputLength == 0:
        return arrayutil.EmptyByteArray

    with MemoryStream(outputLength) as output_stream:
        context = LzCompDecoderContext(outputLength, reader)

        while output_stream.position < outputLength:
            symbol = context.symbol_coder.read_symbol_and_update_tree()

            if symbol < 256:
                # Literal item: (byte)symbol.
                output_stream.write_byte(symbol & 0xFF)
            elif symbol == context.dup_2_command_symbol:
                # One byte copy item.
                copy_byte = get_one_byte_copy_item(context, output_stream, 2)
                output_stream.write_byte(copy_byte)
            elif symbol == context.dup_4_command_symbol:
                # One byte copy item.
                copy_byte = get_one_byte_copy_item(context, output_stream, 4)
                output_stream.write_byte(copy_byte)
            elif symbol == context.dup_6_command_symbol:
                # One byte copy item.
                copy_byte = get_one_byte_copy_item(context, output_stream, 6)
                output_stream.write_byte(copy_byte)
            else:
                # Multi byte copy item.
                length = decode_length(context, symbol)
                distance = decode_distance(context, symbol)
                if distance >= 512:
                    length += 1
                copy_item = get_copy_item(context, output_stream, distance + length - 1, length)
                output_stream.write(copy_item, 0, len(copy_item))

        return output_stream.to_array()


def get_copy_item(context: LzCompDecoderContext, stream: typing.IO[bytes], offset: int, length: int) -> list[int]:
    # Copy item start position should not exceeds PreLoadData.
    if stream.tell() - offset < -LzCompDecoderContext.PreLoadDataSize:
        raise InvalidOperationException("Invalid copy item offset.")

    # Copy item start position should not be greater than offset.
    if length > offset:
        raise InvalidOperationException("Invalid copy item length.")

    copy_item = [0] * length

    start_position = stream.tell() - offset

    # If copy item position exceeds the stream, read bytes from the end of PreLoadData.
    if start_position < 0:
        start_position_in_pre_load_data = LzCompDecoderContext.PreLoadDataSize + start_position
        length_in_pre_load_data = min(LzCompDecoderContext.PreLoadDataSize - start_position_in_pre_load_data, length)
        for k in range(length_in_pre_load_data):
            copy_item[k] = context.pre_load_data[start_position_in_pre_load_data + k]

    if start_position + length > 0:
        start_position_in_stream = max(0, start_position)
        length_in_stream = start_position + length - start_position_in_stream
        data_in_stream = read_data_from_strem_and_keep_position(stream, start_position_in_stream, length_in_stream)
        destination = length - length_in_stream
        for k in range(length_in_stream):
            copy_item[destination + k] = data_in_stream[k]

    return copy_item


def get_one_byte_copy_item(context: LzCompDecoderContext, stream: typing.IO[bytes], offset: int) -> int:
    copy_item = get_copy_item(context, stream, offset, 1)
    return copy_item[0]


def read_data_from_strem_and_keep_position(stream: typing.IO[bytes], startPosition: int, length: int) -> list[int]:
    original_position = stream.tell()

    data = [0] * length
    stream.seek(startPosition)
    streamutil.read(stream, data, 0, length)

    stream.seek(original_position)

    return data


@overload
def unpack_data(data: list[int], /) -> list[int]: ...
@overload
def unpack_data(data: list[int], version: LzCompVersion, /) -> list[int]: ...
def unpack_data(data: list[int], version: LzCompVersion = ..., /) -> list[int]:
    if version is ...:
        # kvk: C code from http://code.google.com/p/ttf2eot/source/browse/trunk/ always uses Version0
        # for compression and decompression. I have no idea where this value should be taken from.
        version = LzCompVersion.Version0

    if data is None or len(data) == 0:
        raise ArgumentNullException("data")

    with MemoryStream(data) as stream:
        reader = BitBinaryReader(stream, True)

        rle_used = False
        if version == LzCompVersion.Version0:
            rle_used = reader.read_bit()

        output_length = reader.read_unsigned_value(24)

        decoded_lz_comp = decode_lz_comp(reader, output_length)

        if rle_used:
            return RleCoder.decode(decoded_lz_comp)
        else:
            return decoded_lz_comp