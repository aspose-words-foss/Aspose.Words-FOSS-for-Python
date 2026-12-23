from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi import bidichars
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.foundation.collections.auto.inttochardictionary import IntToCharDictionary
    from aspose.foundation.collections.auto.stringtochardictionary import StringToCharDictionary
else:
    bidichars = _lazy_import(globals(), 'bidichars', 'aspose.foundation.bidi', 'bidichars')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class UnicodeCharacterComposeMap_partial_part_1:
    def add_compose_map(self, key: str, value: str) -> None:
        if self.need_use_first_compose_map(key):
            self._UnicodeCharacterComposeMap__compose_map_1[self.get_int_32_key(key)] = value
        else:
            self._UnicodeCharacterComposeMap__compose_map_2[key] = value

    @overload
    @staticmethod
    def get_int_32_key(key: str, /) -> int: ...
    @overload
    @staticmethod
    def get_int_32_key(firstChar: str, secondChar: str, /) -> int: ...
    @staticmethod
    def get_int_32_key(key: str, secondChar: str = ..., /) -> int:
        if secondChar is ...:
            # the UTF-16 code units of key, which is what C# indexes
            units: list[str] = []
            for ch in key:
                code = ord(ch)
                if code > 0xFFFF:
                    code -= 0x10000
                    units.append(chr(0xD800 | (code >> 10)))
                    units.append(chr(0xDC00 | (code & 0x3FF)))
                else:
                    units.append(ch)
            if len(units) == 1:
                return UnicodeCharacterComposeMap_partial_part_1.get_int_32_key(bidichars.NotAChar, units[0])
            if len(units) == 2:
                first_char = units[0]
                return UnicodeCharacterComposeMap_partial_part_1.get_int_32_key(first_char, units[1])
            raise ArgumentOutOfRangeException("key")
        value = (ord(key) << 16) | ord(secondChar)
        return value - (1 << 32) if value >= (1 << 31) else value

    def get_map_1(self) -> IntToCharDictionary:
        return self._UnicodeCharacterComposeMap__compose_map_1

    def get_map_2(self) -> StringToCharDictionary:
        return self._UnicodeCharacterComposeMap__compose_map_2

    @staticmethod
    def need_use_first_compose_map(key: str) -> bool:
        return sum(2 if ord(ch) > 0xFFFF else 1 for ch in key) <= 2