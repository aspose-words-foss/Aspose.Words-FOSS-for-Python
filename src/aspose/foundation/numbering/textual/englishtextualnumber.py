from __future__ import annotations
from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import IndexOutOfRangeException
else:
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


class EnglishTextualNumber(EuropeanTextualNumberProvider):
    __cardinal_first_19: list[str] = [
    'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven',
    'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen',
]
    __ordinal_first_19: list[str] = [
    'first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth',
    'eleventh', 'twelfth', 'thirteenth', 'fourteenth', 'fifteenth', 'sixteenth', 'seventeenth',
    'eighteenth', 'nineteenth',
]
    __cardinal_tens: list[str] = ["twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    __ordinal_tens: list[str] = ["twentieth", "thirtieth", "fortieth", "fiftieth", "sixtieth", "seventieth", "eightieth", "ninetieth"]
    __big_numerals: list[str] = ["thousand", "million", "billion"]

    @property
    def and_(self) -> str:
        return "and"

    def append_hundred_first_19(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        self.append_word(builder, self.get_numeral_first_19(value, isCardinal), True)

    def append_hundred_other(self, builder: StringBuilder, tens: int, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        require_special_separator = hasHigherDigit and isCardinal
        self.append_word(builder, self.get_numeral_ten(tens, True) + self.separator_tens_ones + self.get_numeral_first_19(value, isCardinal), True, self.separator_hundreds_tens if require_special_separator else self.separator)

    def append_hundred_ten(self, builder: StringBuilder, tens: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        self.append_word(builder, self.get_numeral_ten(tens, isCardinal), True)

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        cardinal = isCardinal or isNonZeroHundreds
        self.append_word(builder, self.get_numeral_first_19(hundreds, True), True)
        self.append_word(builder, self.hundred(cardinal), True)

    @property
    def cardinal_first_19(self) -> list[str]:
        return EnglishTextualNumber.__cardinal_first_19

    @property
    def cardinal_tens(self) -> list[str]:
        return EnglishTextualNumber.__cardinal_tens

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        index = thousandIndex - 1
        if not 0 <= index < len(EnglishTextualNumber.__big_numerals):
            raise IndexOutOfRangeException()
        return EnglishTextualNumber.__big_numerals[index]

    @staticmethod
    def hundred(isCardinal: bool) -> str:
        return "hundred" if isCardinal else "hundredth"

    @property
    def include_one_in_big_numbers(self) -> bool:
        return True

    @property
    def ordinal_first_19(self) -> list[str]:
        return EnglishTextualNumber.__ordinal_first_19

    @property
    def ordinal_tens(self) -> list[str]:
        return EnglishTextualNumber.__ordinal_tens

    @property
    def thousands_ordinal_suffix(self) -> str:
        return "th"

    def zero(self, isCardinal: bool) -> str:
        return "zero"