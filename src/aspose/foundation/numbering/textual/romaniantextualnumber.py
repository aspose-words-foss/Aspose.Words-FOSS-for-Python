from __future__ import annotations
from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class RomanianTextualNumber(EuropeanTextualNumberProvider):
    __first_19: list[str] = [
    'unu', 'doi', 'trei', 'patru', 'cinci', 'șase', 'șapte', 'opt', 'nouă', 'zece', 'unsprezece',
    'doisprezece', 'treisprezece', 'paisprezece', 'cincisprezece', 'șaisprezece', 'șaptesprezece',
    'optsprezece', 'nouăsprezece',
]
    __tens: list[str] = [
        "douăzeci", "treizeci", "patruzeci", "cincizeci",
        "șaizeci", "șaptezeci", "optzeci", "nouăzeci",
    ]

    @property
    def and_(self) -> str:
        return "şi"

    def append_hundred_first_19(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        word = self.get_numeral_first_19(value, isCardinal, isCardinalOriginal, thousandIndex, hasHigherDigit)
        self.append_word(builder, word, True, self.separator)

    def append_hundred_other(self, builder: StringBuilder, tens: int, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        word = self.get_numeral_ten(tens, isCardinal) + " și " + self.get_numeral_first_19(value, isCardinal, isCardinalOriginal, 0, True)
        self.append_word(builder, word, True, self.separator)

    def append_hundred_ten(self, builder: StringBuilder, tens: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        self.append_word(builder, self.get_numeral_ten(tens, isCardinal), True)

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        self.append_word(builder, self.get_big_numeral_first_19(hundreds, True, 0), True)
        self.append_word(builder, self.hundred(hundreds), True)

    @property
    def cardinal_first_19(self) -> list[str]:
        return self.__first_19

    @property
    def cardinal_tens(self) -> list[str]:
        return self.__tens

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        if thousandIndex == 1:
            hundred = thousand % 100 if thousand >= 0 else -((-thousand) % 100)
            if hundred == 1 or hundred == 2:
                return "mie"
            if hundred == 0 or hundred >= 20:
                return "de mii"
            return "mii"
        if thousandIndex == 2:
            return "milion"
        if thousandIndex == 3:
            return "miliard"
        raise ArgumentOutOfRangeException("thousandIndex")

    def get_big_numeral_first_19(self, value: int, isCardinal: bool, thousandIndex: int) -> str:
        if value == 1:
            return "o" if thousandIndex < 2 else "un"
        if value == 2:
            return "două"
        return super().get_numeral_first_19(value, isCardinal)

    def get_number_prefix(self, value: int, isCardinal: bool) -> str:
        if self.use_prefix_and_suffix(value, isCardinal):
            return "al "
        return super().get_number_prefix(value, isCardinal)

    def get_number_suffix(self, value: int, isCardinal: bool) -> str:
        if self.use_prefix_and_suffix(value, isCardinal):
            return "lea" if value < 1000000 else "ulea"
        return super().get_number_suffix(value, isCardinal)

    # Same name as the base's two-argument get_numeral_first_19; that one is called through super().
    def get_numeral_first_19(self, value: int, isCardinal: bool, isCardinalOriginal: bool, thousandIndex: int, hasHigherDigit: bool) -> str:
        if thousandIndex > 0:
            return self.get_big_numeral_first_19(value, isCardinal, thousandIndex)
        if not isCardinalOriginal:
            if value == 1 and not hasHigherDigit:
                return "întâi"
            if value == 8:
                return "optu"
        return super().get_numeral_first_19(value, isCardinal)

    @staticmethod
    def hundred(hundreds: int) -> str:
        return "sută" if hundreds == 1 else "sute"

    @property
    def include_one_in_big_numbers(self) -> bool:
        return True

    @property
    def ordinal_first_19(self) -> list[str]:
        return self.__first_19

    @property
    def ordinal_tens(self) -> list[str]:
        return self.__tens

    @property
    def separator_tens_ones(self) -> str:
        return " "

    @property
    def thousands_ordinal_suffix(self) -> str:
        return ""

    @staticmethod
    def use_prefix_and_suffix(value: int, isCardinal: bool) -> bool:
        return not isCardinal and value > 1

    def zero(self, isCardinal: bool) -> str:
        return "zero"