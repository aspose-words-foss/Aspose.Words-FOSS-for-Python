from __future__ import annotations

from typing import overload

from aspose.foundation.collections.auto.bytetouintdictionary import ByteToUIntDictionary
from aspose.foundation.collections.auto.uinttobytedictionary import UIntToByteDictionary
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.bitutil import is_set_u_int_32
else:
    is_set_u_int_32 = _lazy_import(globals(), 'is_set_u_int_32', 'aspose.foundation.base.bitutil', 'is_set_u_int_32')


class FontCodepageRanges:
    __range_1_to_charset: UIntToByteDictionary = UIntToByteDictionary()
    __charset_to_range_1: ByteToUIntDictionary = ByteToUIntDictionary()
    Empty: FontCodepageRanges
    Range1Ansi: int = 0x00000001
    Range1Symbol: int = 0x80000000
    Range1Arabic: int = 0x00000040
    __range_1_cjk_metrics_mask: int = 0x001E0000

    @classmethod
    def _static_init(cls) -> None:
        # Charset values are taken from ECMA 376 spec.
        cls.add_charset_to_map(0x00000001, 0x00)  # Default ANSI.
        cls.add_charset_to_map(0x00000002, 0xEE)  # Eastern European
        cls.add_charset_to_map(0x00000004, 0xCC)  # Russian
        cls.add_charset_to_map(0x00000008, 0xA1)  # Greek
        cls.add_charset_to_map(0x00000010, 0xA2)  # Turkish
        cls.add_charset_to_map(0x00000020, 0xB1)  # Hebrew
        cls.add_charset_to_map(0x00000040, 0xB2)  # Arabic
        cls.add_charset_to_map(0x00000080, 0xBA)  # Baltic
        cls.add_charset_to_map(0x00000100, 0xA3)  # Vietnamese
        cls.add_charset_to_map(0x00010000, 0xDE)  # Thai
        cls.add_charset_to_map(0x00020000, 0x80)  # Shift JIS
        cls.add_charset_to_map(0x00040000, 0x86)  # GB2312
        cls.add_charset_to_map(0x00080000, 0x81)  # Hangul
        cls.add_charset_to_map(0x00100000, 0x88)  # Big5
        cls.add_charset_to_map(0x00200000, 0x82)  # Johab
        cls.add_charset_to_map(0x20000000, 0x4D)  # Mac Roman
        cls.add_charset_to_map(0x40000000, 0xFF)  # OEM
        cls.add_charset_to_map(0x80000000, 0x02)  # Symbol

    @overload
    def __init__(self, range1: int, range2: int, /) -> None: ...
    @overload
    def __init__(self, bytes: list[int], start: int, /) -> None: ...
    def __init__(self, range1: int | list[int], range2: int, /) -> None:
        if isinstance(range1, int):
            self.__range_1 = range1
            self.__range_2 = range2
        else:
            data = range1
            start = range2
            if start < 0:
                raise IndexError("Index was out of range. Must be non-negative.")
            self.__range_1 = int.from_bytes(bytes(data[start:start + 4]), "little")
            self.__range_2 = int.from_bytes(bytes(data[start + 4:start + 8]), "little")

    def add_charset(self, charset: int) -> FontCodepageRanges:
        if not FontCodepageRanges.__charset_to_range_1.contains_key(charset):
            return self
        charset_bit = FontCodepageRanges.__charset_to_range_1[charset]
        return FontCodepageRanges(self.__range_1 | charset_bit, self.__range_2)

    @staticmethod
    def add_charset_to_map(codepageBit: int, charset: int) -> None:
        FontCodepageRanges.__range_1_to_charset.add(codepageBit, charset)
        FontCodepageRanges.__charset_to_range_1.add(charset, codepageBit)

    @overload
    def equals(self, other: FontCodepageRanges, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, other: FontCodepageRanges | object, /) -> bool:
        if other is None:
            return False
        if other is self:
            return True
        if type(other) is not type(self):
            return False
        return self.__range_1 == other.__range_1 and self.__range_2 == other.__range_2

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_charset(self) -> int:
        if FontCodepageRanges.__range_1_to_charset.contains_key(self.__range_1):
            return FontCodepageRanges.__range_1_to_charset[self.__range_1]
        # Default charset.
        return 0x01

    def get_hash_code(self) -> int:
        first = ((self.__range_1 + 2**31) & 0xFFFFFFFF) - 2**31
        product = ((first * 397 + 2**31) & 0xFFFFFFFF) - 2**31
        second = ((self.__range_2 + 2**31) & 0xFFFFFFFF) - 2**31
        return product ^ second

    @property
    def is_ansi_codepage_used(self) -> bool:
        return is_set_u_int_32(self.__range_1, FontCodepageRanges.Range1Ansi)

    @property
    def is_arabic_codepage_used(self) -> bool:
        return is_set_u_int_32(self.__range_1, FontCodepageRanges.Range1Arabic)

    @property
    def is_cjk_metrics(self) -> bool:
        return is_set_u_int_32(self.__range_1, FontCodepageRanges.__range_1_cjk_metrics_mask)

    @property
    def is_symbol_charset_used(self) -> bool:
        return is_set_u_int_32(self.__range_1, FontCodepageRanges.Range1Symbol)

    @property
    def range_1(self) -> int:
        return self.__range_1

    @property
    def range_2(self) -> int:
        return self.__range_2


FontCodepageRanges.Empty = FontCodepageRanges(0, 0)
FontCodepageRanges._static_init()