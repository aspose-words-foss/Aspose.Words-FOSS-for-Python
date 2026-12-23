from __future__ import annotations

import math

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryWriter
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import IndexOutOfRangeException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


class RleToken:
    def __init__(self, bytes: list[int], length: int) -> None:
        self.__bytes: list[int] = bytes
        self.__length: int = length

    @property
    def bytes(self) -> list[int]:
        return self.__bytes

    @staticmethod
    def copy_token(difference: int, bestCandidate: int, bestLength: int) -> RleToken:
        # [MS-OVBA] 2.4.1.3.19.1 CopyToken Help
        bit_count = RleToken.get_bit_count(difference)

        # SET MaximumLength TO (0xFFFF RIGHT SHIFT BY BitCount) PLUS 3
        maximum_length = ((0xFFFF >> bit_count) + 3) & 0xFFFF

        # [MS-OVBA] 2.4.1.3.19.3 Pack CopyToken

        # SET Length TO the MINIMUM of BestLength and MaximumLength
        length = min(bestLength, maximum_length)

        # SET Offset TO DecompressedCurrent MINUS BestCandidate
        offset = (difference - bestCandidate) & 0xFFFF

        # SET temp1 TO Offset MINUS 1
        temp1 = (offset - 1) & 0xFFFF

        # SET temp2 TO 16 MINUS BitCount
        temp2 = (16 - bit_count) & 0xFFFF

        # SET temp3 TO Length MINUS 3
        temp3 = (length - 3) & 0xFFFF

        # SET Token TO (temp1 LEFT SHIFT BY temp2) BITWISE OR temp3
        packed_token = ((temp1 << temp2) | temp3) & 0xFFFF

        # BitConverter.GetBytes(ushort): two bytes, little-endian
        token_bytes = [packed_token & 0xFF, (packed_token >> 8) & 0xFF]

        return RleToken(token_bytes, length)

    @staticmethod
    def get_bit_count(difference: int) -> int:
        # SET BitCount TO the smallest integer that is GREATER THAN OR EQUAL TO LOGARITHM base 2
        # of difference. C# Math.Log(a, 2) is Log(a) / Log(2). For a value of zero or below,
        # Log gives -Infinity or NaN, which the cast to int turns into a value that the
        # Math.Max below raises to 4.
        if difference > 0:
            bit_count = math.ceil(math.log(difference) / math.log(2))
        else:
            bit_count = 0

        # The number of bits used to encode Length MUST be greater than or equal to four. The
        # number of bits used to encode Length MUST be less than or equal to 12
        # SET BitCount TO the maximum of BitCount and 4
        bit_count = max(bit_count, 4)

        if bit_count > 12:
            raise ArgumentException()

        return bit_count

    @property
    def is_literal(self) -> bool:
        return len(self.__bytes) == 1

    @property
    def length(self) -> int:
        return self.__length

    @staticmethod
    def literal_token(b: int) -> RleToken:
        return RleToken([b], 1)

    @staticmethod
    def write_decompressed_token(copyToken: int, difference: int, writer: BinaryWriter) -> None:
        bit_count = RleToken.get_bit_count(difference)

        length_mask = (0xFFFF >> bit_count) & 0xFFFF
        offset_mask = (~length_mask) & 0xFFFF

        length = (copyToken & length_mask) + 3
        temp1 = copyToken & offset_mask
        temp2 = 16 - bit_count
        offset = (temp1 >> temp2) + 1

        start = writer.base_stream.tell() - offset
        for j in range(length):
            buffer = writer.base_stream.get_buffer()
            index = start + j
            if not 0 <= index < len(buffer):
                raise IndexOutOfRangeException()
            b = buffer[index]
            writer.write_byte(b)