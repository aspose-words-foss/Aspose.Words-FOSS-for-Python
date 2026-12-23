from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi import unicodeutil
    from dotnet.exceptions import InvalidOperationException
else:
    unicodeutil = _lazy_import(globals(), 'unicodeutil', 'aspose.foundation.bidi', 'unicodeutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


def _utf16_units(text: str | None) -> str:
    # A C# string is a run of UTF-16 code units, and its Length and indices
    # count those. Here each character is one unit, or a surrogate pair when
    # it lies outside the BMP, so len() and indexing agree with mText.Length
    # and mText[i].
    if text is None:
        return ''
    if not text or max(text) <= '\uffff':
        return text
    units: list[str] = []
    for ch in text:
        code = ord(ch)
        if code > 0xFFFF:
            code -= 0x10000
            units.append(chr(0xD800 + (code >> 10)))
            units.append(chr(0xDC00 + (code & 0x3FF)))
        else:
            units.append(ch)
    return ''.join(units)


class StringUtf32Enumerator:
    def __init__(self, text: str) -> None:
        self.__next_char_position: int = 0
        self.__current_offset: int = 0
        self.__text: str = _utf16_units(text)
        self.__current_char: int = 0

    @property
    def current(self) -> int | object:
        if self.__next_char_position == 0:
            raise InvalidOperationException("Enumerator has not been started.")
        return self.__current_char

    def dispose(self) -> None:
        # Nothing to free. But you should call this Dispose if some code will be added here.
        pass

    def get_enumerator(self) -> Iterator[int]:
        return self

    @staticmethod
    def get_string_length(text: str) -> int:
        length = 0
        enumerator = StringUtf32Enumerator(text)
        while enumerator.move_next():
            length += 1
        return length

    def move_next(self) -> bool:
        if self.__next_char_position >= len(self.__text):
            return False

        current_char = self.__text[self.__next_char_position]
        self.__current_offset = self.__next_char_position
        self.__next_char_position += 1

        if (
            unicodeutil.is_lead_surrogate(current_char)
            and self.__next_char_position < len(self.__text)
            and unicodeutil.is_tail_surrogate(self.__text[self.__next_char_position])
        ):
            self.__current_char = unicodeutil.convert_to_utf_32(
                current_char, self.__text[self.__next_char_position]
            )
            self.__next_char_position += 1
        else:
            self.__current_char = ord(current_char)

        return True

    @property
    def offset(self) -> int:
        return self.__current_offset

    def reset(self) -> None:
        self.__next_char_position = 0
        self.__current_offset = 0

    def set_text(self, text: str) -> None:
        self.__text = _utf16_units(text)
        self.reset()

    def __iter__(self) -> Iterator[int]:
        # get_enumerator() is this object, so iter() is this object too.
        return self

    def __next__(self) -> int:
        if self.move_next():
            return self.current
        raise StopIteration

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
