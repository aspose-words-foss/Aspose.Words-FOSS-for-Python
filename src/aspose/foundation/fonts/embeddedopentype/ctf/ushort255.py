from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter


class UShort255:
    __word_code: int = 253
    __one_more_byte_code_2: int = 254
    __one_more_byte_code_1: int = 255
    __lowest_u_code: int = 253

    def __init__(self) -> None:
        pass

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> int:
        code = reader.read_byte()
        if code == UShort255.__word_code:
            return reader.read_u_int_16()
        elif code == UShort255.__one_more_byte_code_1:
            return reader.read_byte() + UShort255.__lowest_u_code
        elif code == UShort255.__one_more_byte_code_2:
            return reader.read_byte() + UShort255.__lowest_u_code * 2
        else:
            return code

    @staticmethod
    def write(value: int, writer: BigEndianBinaryWriter) -> None:
        if value < UShort255.__lowest_u_code:
            writer.write_byte(value & 0xFF)
        elif value <= UShort255.__lowest_u_code + 255:
            writer.write_byte(UShort255.__one_more_byte_code_1 & 0xFF)
            writer.write_byte((value - UShort255.__lowest_u_code) & 0xFF)
        elif value <= UShort255.__lowest_u_code * 2 + 255:
            writer.write_byte(UShort255.__one_more_byte_code_2 & 0xFF)
            writer.write_byte((value - UShort255.__lowest_u_code * 2) & 0xFF)
        else:
            writer.write_byte(UShort255.__word_code & 0xFF)
            writer.write_u_int_16(value)