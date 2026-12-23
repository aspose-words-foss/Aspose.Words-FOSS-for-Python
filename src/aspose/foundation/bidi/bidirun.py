from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
    from dotnet.encoding import StringBuilder
else:
    BidiCharacterType = _lazy_import(globals(), 'BidiCharacterType', 'aspose.foundation.bidi.bidicharactertype', 'BidiCharacterType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class BidiRun:
    @overload
    def __init__(self, text: str, level: int, /) -> None: ...
    @overload
    def __init__(self, text: str, level: int, sourceRunIndex: int, /) -> None: ...
    def __init__(self, text: str, level: int, sourceRunIndex: int = ..., /) -> None:
        if sourceRunIndex is ...:
            sourceRunIndex = 0
        self.__run_text: str = text
        self.__run_level: int = level
        self.__source_run_index: int = sourceRunIndex
        self.__is_number: bool = False
        self.__has_hebrew_number_separators: bool = False
        self.__bidi_character_type: BidiCharacterType = BidiCharacterType(0)

    @property
    def bidi_character_type(self) -> BidiCharacterType:
        return self.__bidi_character_type

    @bidi_character_type.setter
    def bidi_character_type(self, value: BidiCharacterType) -> None:
        self.__bidi_character_type = value

    @property
    def has_hebrew_number_separators(self) -> bool:
        return self.__has_hebrew_number_separators

    @has_hebrew_number_separators.setter
    def has_hebrew_number_separators(self, value: bool) -> None:
        self.__has_hebrew_number_separators = value

    @property
    def is_number(self) -> bool:
        return self.__is_number

    @is_number.setter
    def is_number(self, value: bool) -> None:
        self.__is_number = value

    @property
    def level(self) -> int:
        return self.__run_level

    @property
    def requires_hebrew_locale_bi(self) -> bool:
        return self.rtl and self.__is_number and self.__has_hebrew_number_separators

    @property
    def rtl(self) -> bool:
        # C# % takes the sign of the dividend, Python's % the divisor's;
        # the test against 0 gives the same answer under both.
        return (self.__run_level % 2) != 0

    @property
    def source_run_index(self) -> int:
        return self.__source_run_index

    @property
    def text(self) -> str:
        return self.__run_text

    def to_string(self) -> str:
        sb = StringBuilder()
        direction = "RTL" if self.rtl else "LTR"
        sb.append(direction)
        sb.append(": |")
        sb.append("" if self.__run_text is None else self.__run_text)
        sb.append("|")

        if self.requires_hebrew_locale_bi:
            sb.append(" - Hebrew")

        return sb.to_string()

    def __str__(self) -> str:
        return self.to_string()