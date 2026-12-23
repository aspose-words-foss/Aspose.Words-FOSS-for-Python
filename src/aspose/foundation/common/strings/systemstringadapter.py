from __future__ import annotations

from typing import Iterator

from aspose.foundation.common.strings.istring import IString
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.strings.ichar import IChar
    from aspose.foundation.common.strings.systemcharadapter import SystemCharAdapter
else:
    SystemCharAdapter = _lazy_import(globals(), 'SystemCharAdapter', 'aspose.foundation.common.strings.systemcharadapter', 'SystemCharAdapter')


def _utf16(text: str) -> bytes:
    # The UTF-16 code units of text as bytes: C# counts and indexes a string by them.
    return text.encode("utf-16-le", "surrogatepass")


def _from_utf16(data: bytes) -> str:
    return data.decode("utf-16-le", "surrogatepass")


def _utf16_length(text: str) -> int:
    return len(_utf16(text)) // 2


def _unit_at(data: bytes, index: int) -> str:
    # One code unit as a str; half of a surrogate pair stays a lone surrogate.
    return _from_utf16(data[2 * index: 2 * index + 2])


def _map_case(text: str, upper: bool) -> str:
    # C# keeps the length of a string when it changes case, so a character whose
    # case mapping is longer than one character stays as it is.
    out: list[str] = []
    for ch in text:
        mapped = ch.upper() if upper else ch.lower()
        out.append(mapped if len(mapped) == 1 else ch)
    return "".join(out)


class SystemStringAdapter(IString):
    Empty: SystemStringAdapter

    def __init__(self, value: str) -> None:
        self.__value: str = value
        # One slot per UTF-16 code unit of the value, filled on first use.
        self.__chars: list[SystemCharAdapter] = [None] * _utf16_length(value)

    @staticmethod
    def create(value: str) -> SystemStringAdapter:
        if value == "":
            return SystemStringAdapter.Empty
        return SystemStringAdapter(value)

    def ensure_char(self, index: int) -> SystemCharAdapter:
        if not 0 <= index < len(self.__chars):
            raise IndexError("Index was outside the bounds of the array.")
        char = self.__chars[index]
        if char is None:
            char = SystemCharAdapter.create(_unit_at(_utf16(self.__value), index))
            self.__chars[index] = char
        return char

    def ensure_chars(self) -> list[IChar]:
        data = _utf16(self.__value)
        for index in range(len(self.__chars)):
            if self.__chars[index] is None:
                self.__chars[index] = SystemCharAdapter.create(_unit_at(data, index))
        return self.__chars

    def get_enumerator(self) -> Iterator[IChar]:
        return iter(self.ensure_chars())

    def get_internal(self, index: int) -> SystemCharAdapter:
        return self.ensure_char(index)

    def index_of(self, value: str) -> int:
        # Searched on the encoded text, so the position counts UTF-16 units as C# does.
        text = _utf16(self.__value)
        needle = _utf16(value)
        start = 0
        while True:
            found = text.find(needle, start)
            if found < 0:
                return -1
            if found % 2 == 0:
                return found // 2
            start = found + 1

    @property
    def length(self) -> int:
        return _utf16_length(self.__value)

    def remove(self, startIndex: int, count: int) -> IString:
        return self.remove_internal(startIndex, count)

    def remove_internal(self, startIndex: int, count: int) -> SystemStringAdapter:
        data = _utf16(self.__value)
        if startIndex < 0 or count < 0 or startIndex > len(data) // 2 - count:
            raise ValueError("Specified argument was out of the range of valid values.")
        return SystemStringAdapter.create(
            _from_utf16(data[: 2 * startIndex] + data[2 * (startIndex + count):]))

    def replace(self, oldValue: str, newValue: str) -> IString:
        return self.replace_internal(oldValue, newValue)

    def replace_internal(self, oldValue: str, newValue: str) -> SystemStringAdapter:
        if oldValue == "":
            raise ValueError("String cannot be of zero length.")
        if newValue is None:
            newValue = ""
        return SystemStringAdapter.create(self.__value.replace(oldValue, newValue))

    def to_lower(self) -> IString:
        return self.to_lower_internal()

    def to_lower_internal(self) -> SystemStringAdapter:
        return SystemStringAdapter.create(_map_case(self.__value, False))

    def to_system_string(self) -> str:
        return self.__value

    def to_upper(self) -> IString:
        return self.to_upper_internal()

    def to_upper_internal(self) -> SystemStringAdapter:
        return SystemStringAdapter.create(_map_case(self.__value, True))

    @property
    def value(self) -> str:
        return self.__value

    def __getitem__(self, index: int) -> IChar:
        return self.get_internal(index)

    def __iter__(self) -> Iterator[IChar]:
        return iter(self.get_enumerator())


SystemStringAdapter.Empty = SystemStringAdapter("")