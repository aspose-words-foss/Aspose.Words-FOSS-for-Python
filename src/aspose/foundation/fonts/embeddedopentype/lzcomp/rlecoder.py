from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.fonts.embeddedopentype.lzcomp import rledecoderstate
    from dotnet.encoding import MemoryStream
    from aspose.foundation.fonts.embeddedopentype.lzcomp.rledecoderstate import RleDecoderState
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    rledecoderstate = _lazy_import(globals(), 'rledecoderstate', 'aspose.foundation.fonts.embeddedopentype.lzcomp', 'rledecoderstate')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')


class RleCoder:
    def __init__(self) -> None:
        self.__state: RleDecoderState = rledecoderstate.RleDecoderState.Initial
        self.__escape_value: int = 0
        self.__count: int = 0

    @staticmethod
    def decode(data: list[int]) -> list[int]:
        with MemoryStream() as output_stream:
            coder = RleCoder()
            for i in range(len(data)):
                decoded_data = coder.decode_byte(data[i])
                if len(decoded_data) > 0:
                    output_stream.write(decoded_data, 0, len(decoded_data))
            return output_stream.to_array()

    def decode_byte(self, value: int) -> list[int]:
        if self.__state == rledecoderstate.RleDecoderState.Initial:
            self.__escape_value = value
            self.__state = rledecoderstate.RleDecoderState.Normal
            return arrayutil.EmptyByteArray
        elif self.__state == rledecoderstate.RleDecoderState.Normal:
            if value == self.__escape_value:
                self.__state = rledecoderstate.RleDecoderState.SeenEscape
                return arrayutil.EmptyByteArray
            else:
                return RleCoder.get_byte_array(value, 1)
        elif self.__state == rledecoderstate.RleDecoderState.SeenEscape:
            if value == 0:
                self.__state = rledecoderstate.RleDecoderState.Normal
                return RleCoder.get_byte_array(self.__escape_value, 1)
            else:
                self.__count = value
                self.__state = rledecoderstate.RleDecoderState.NeedBytes
                return arrayutil.EmptyByteArray
        elif self.__state == rledecoderstate.RleDecoderState.NeedBytes:
            self.__state = rledecoderstate.RleDecoderState.Normal
            return RleCoder.get_byte_array(value, self.__count)
        else:
            return arrayutil.EmptyByteArray

    @staticmethod
    def encode(data: list[int]) -> list[int]:
        counters = [0] * 256

        # Initialize counters.
        for i in range(len(data)):
            counters[data[i]] += 1

        # Find the least frequently used byte to use as the 'escape' symbol.
        escape = RleCoder.get_index_of_min_element(counters) & 0xFF

        with MemoryStream() as stream:
            # First write 'escape' symbol.
            stream.write_byte(escape)

            i = 0
            while i < len(data):
                run_length = 1
                # Find chains of same symbols (runs).
                while (
                    (i + run_length) < len(data)
                    and data[i + run_length] == data[i]
                    and run_length < 255
                ):
                    run_length += 1

                if run_length > 3:
                    # Write: escape, runLength and byte symbol
                    stream.write_byte(escape)
                    stream.write_byte(run_length)
                    stream.write_byte(data[i])
                else:
                    run_length = 1
                    # Just write out the byte symbol
                    stream.write_byte(data[i])

                    # If current symbol is 'escape' symbol,
                    # we should write 0 after 'escape'.
                    if data[i] == escape:
                        stream.write_byte(0)

                i += run_length

            return stream.to_array()

    @staticmethod
    def get_byte_array(value: int, length: int) -> list[int]:
        result = [0] * length
        for i in range(length):
            result[i] = value
        return result

    @staticmethod
    def get_index_of_min_element(data: list[int]) -> int:
        min_index = 0
        min_value = data[0]

        for i in range(1, len(data)):
            # Despite array has 'int' type, its elements cannot be negative,
            # as it has a special purpose of symbols frequencies in RLE.
            if min_value == 0:
                return min_index

            if data[i] >= min_value:
                continue

            min_index = i
            min_value = data[i]

        return min_index