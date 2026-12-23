from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from aspose.foundation.charset import codepage
    from aspose.foundation.fonts import fontutil
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    codepage = _lazy_import(globals(), 'codepage', 'aspose.foundation.charset', 'codepage')
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')


class FontSignature:
    CodePageBits: list[int] = [
    1252, 1250, 1251, 1253, 1254, 1255, 1256, 1257, 1258, 0, 0, 0, 0, 0, 0, 0, 874, 932, 936, 949,
    950, 1361, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 869,
    866, 865, 864, 863, 862, 861, 860, 857, 855, 852, 775, 737, 708, 850, 437,
]
    __sig_length: int = 24
    __symbol_code_page_bit: int = 31

    def __init__(self, data: list[int]) -> None:
        self.__data: list[int] = ([0] * self.__sig_length) if data is None else data

    def add_charset(self, charset: int) -> None:
        if charset == fontutil.UndefinedCharset:
            return

        # Seems there is no codepage for this charset.
        if charset == fontutil.DefaultCharset:
            return

        code_page_bit = FontSignature.get_code_page_bit(charset)

        if code_page_bit >= 0:
            self.set_bit(16, code_page_bit)

    @property
    def data(self) -> list[int]:
        return self.__data

    @staticmethod
    def get_code_page_bit(charset: int) -> int:
        # There is no such code page in .NET, so let's just return the corresponding bit.
        if charset == codepage.SymbolCharSet:
            return FontSignature.__symbol_code_page_bit

        code_page = codepage.char_set_to_code_page(charset, codepage.WindowsLatin1CodePage)

        # Array.IndexOf gives -1 when the value is not in the array.
        if code_page in FontSignature.CodePageBits:
            return FontSignature.CodePageBits.index(code_page)
        return -1

    def set_bit(self, offset: int, index: int) -> None:
        # C# integer division truncates toward zero; % takes the sign of the dividend.
        quotient = abs(index) // 8
        if index < 0:
            quotient = -quotient
        byte_no = quotient + offset
        bit_no = index - quotient * 8

        if not 0 <= byte_no < len(self.__data):
            raise IndexError("Index was outside the bounds of the array.")

        cur_byte = self.__data[byte_no]
        self.__data[byte_no] = bitutil.set_bit(cur_byte, (1 << (bit_no & 31)) & 0xFF, True) & 0xFF