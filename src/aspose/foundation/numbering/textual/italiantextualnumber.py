from __future__ import annotations
from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class ItalianTextualNumber(EuropeanTextualNumberProvider):
    __cardinal_first_19: list[str] = [
    'uno', 'due', 'tre', 'quattro', 'cinque', 'sei', 'sette', 'otto', 'nove', 'dieci', 'undici',
    'dodici', 'tredici', 'quattordici', 'quindici', 'sedici', 'diciassette', 'diciotto',
    'diciannove',
]
    __cardinal_tens: list[str] = ["venti", "trenta", "quaranta", "cinquanta", "sessanta", "settanta", "ottanta", "novanta"]
    __ordinal_first_9: list[str] = ["primo", "secondo", "terzo", "quarto", "quinto", "sesto", "settimo", "ottavo", "nono"]
    __vowels: list[str] = ["a", "o", "i", "e"]
    __three_with_acute_accent: str = "tr\u00e9"

    @property
    def and_(self) -> str:
        return "e"

    def append_hundred(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        if not isCardinal and self.try_append_ordinal_hundred(builder, value, hundreds, thousands):
            return
        super().append_hundred(builder, value, hundreds, True, hasHigherDigit, hasLowerDigit, isCardinalOriginal, thousands, thousandIndex)
        if isCardinal:
            return
        self.trim_trailing_vowel(builder)
        self.remove_trailing_acute_accent(builder)

    def append_hundred_first_19(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        if not hasLowerDigit and value == 3 and (hundreds != 0 or hasHigherDigit):
            self.append_word(builder, self.__three_with_acute_accent, False)
            return
        super().append_hundred_first_19(builder, value, hundreds, True, hasHigherDigit, hasLowerDigit, isCardinalOriginal, thousands, thousandIndex)

    def append_hundred_other(self, builder: StringBuilder, tens: int, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        if value == 1 or value == 8:
            word = self.get_numeral_ten(tens, True).rstrip("".join(self.__vowels)) + self.get_numeral_first_19(value, True)
            self.append_word(builder, word, False)
            return
        if not hasLowerDigit and value == 3:
            word = self.get_numeral_ten(tens, True) + self.__three_with_acute_accent
            self.append_word(builder, word, False)
            return
        super().append_hundred_other(builder, tens, value, hundreds, True, hasHigherDigit, hasLowerDigit, isCardinalOriginal, thousands, thousandIndex)

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        if hundreds != 1:
            self.append_word(builder, self.get_numeral_first_19(hundreds, True), False)
        self.append_word(builder, self.hundred(thousands, thousandIndex, isCardinal), False)

    @property
    def cardinal_first_19(self) -> list[str]:
        return self.__cardinal_first_19

    @property
    def cardinal_tens(self) -> list[str]:
        return self.__cardinal_tens

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        if thousandIndex == 1:
            if not isCardinal:
                if len(thousands) == 0:
                    raise ArgumentOutOfRangeException("index", "Index was out of range. Must be non-negative and less than the size of the collection.")
                if thousands[0] == 0:
                    return "mill"
            return "mille" if thousand == 1 else "mila"
        if thousandIndex == 2:
            return "milione" if isCardinal else "milion"
        if thousandIndex == 3:
            return "miliardo" if isCardinal else "miliard"
        raise ArgumentOutOfRangeException("thousandIndex")

    def get_number_suffix(self, value: int, isCardinal: bool) -> str:
        if isCardinal:
            return ""
        if value <= 10 or value % 100 == 10:
            return ""
        return "esimo"

    @staticmethod
    def hundred(thousands: list[int], thousandIndex: int, isCardinal: bool) -> str:
        if not 0 <= thousandIndex < len(thousands):
            raise ArgumentOutOfRangeException("index", "Index was out of range. Must be non-negative and less than the size of the collection.")
        thousand = thousands[thousandIndex]
        hundred = thousand % 100 if thousand >= 0 else -((-thousand) % 100)
        tens = hundred // 10 if hundred >= 0 else -((-hundred) // 10)
        if isCardinal:
            return "cento"
        if tens == 8 or hundred <= 1 or hundred == 8:
            return "cent"
        return "cento"

    @property
    def include_one_in_big_numbers(self) -> bool:
        return False

    @staticmethod
    def is_vowel(c: str) -> bool:
        return c in ItalianTextualNumber.__vowels

    @property
    def ordinal_first_19(self) -> list[str]:
        raise InvalidOperationException()

    @property
    def ordinal_tens(self) -> list[str]:
        raise InvalidOperationException()

    @staticmethod
    def remove_trailing_acute_accent(builder: StringBuilder) -> None:
        if builder[builder.length - 1] == "\u00e9":
            builder[builder.length - 1] = "e"

    @property
    def separator(self) -> str:
        return ""

    @property
    def separator_hundreds_tens(self) -> str:
        return ""

    @property
    def separator_tens_ones(self) -> str:
        return ""

    @property
    def thousands_ordinal_suffix(self) -> str:
        return ""

    @staticmethod
    def trim_trailing_vowel(builder: StringBuilder) -> None:
        if not ItalianTextualNumber.is_vowel(builder[builder.length - 1]):
            return
        if ItalianTextualNumber.is_vowel(builder[builder.length - 2]):
            return
        builder.length -= 1

    def try_append_ordinal_hundred(self, builder: StringBuilder, value: int, hundreds: int, thousands: list[int]) -> bool:
        if len(thousands) == 1 and hundreds == 0 and value < 10:
            index = value - 1
            if not 0 <= index < len(self.__ordinal_first_9):
                raise IndexOutOfRangeException()
            self.append_word(builder, self.__ordinal_first_9[index], False)
            return True
        if value == 10:
            self.append_word(builder, "decimo", False)
            return True
        return False

    def zero(self, isCardinal: bool) -> str:
        return "zero"