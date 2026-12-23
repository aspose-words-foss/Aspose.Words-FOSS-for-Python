from __future__ import annotations
from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.encoding import StringBuilder
else:
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class BasqueTextualNumber(EuropeanTextualNumberProvider):
    __cardinal_first_19: list[str] = [
    'bat', 'bi', 'hiru', 'lau', 'bost', 'sei', 'zazpi', 'zortzi', 'bederatzi', 'hamar', 'hamaika',
    'hamabi', 'hamairu', 'hamalau', 'hamabost', 'hamasei', 'hamazazpi', 'hemezortzi', 'hemeretzi',
]
    __cardinal_twenties: list[str] = ["hogei", "berrogei", "hirurogei", "laurogei"]
    __cardinal_hundreds: list[str] = ["ehun", "berrehun", "hirurehun", "laurehun", "bostehun", "seiehun", "zazpiehun", "zortziehun", "bederatziehun"]
    __big_cardinals: list[str] = ["mila", "milioi", "miliar"]
    __ordinal_suffix: str = "garren"
    __ordinal_first: str = "lehenengo"

    @property
    def and_(self) -> str:
        return "koma"

    def append_hundred(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        if value == 0:
            return

        # There is a very special word for 1, not the same as in 21, 41, 101 and so on.
        if not isCardinal and value == 1 and hundreds == 0 and len(thousands) == 1:
            self.append_word(builder, self.__ordinal_first, False)
            return

        # In values from the 1000 to the 1999 the word 'mila' (thousand) should be without word 'bat' (one).
        # But from the 2000 there should be the appropriate word for the number of thousands, 2000 -> 'bi' (two) 'mila'.
        if len(thousands) == 2 and thousands[1] == 1 and thousandIndex == 1:
            return

        use_separator = (hundreds > 0) or (len(thousands) > 0)

        if value < 20:
            self.append_word(builder, self.get_numeral_first_19(value, True), use_separator, self.separator_hundreds_tens)
        else:
            # value is at least 20 here, so floor division equals C#'s truncating division
            twenty = value // 20
            value -= 20 * twenty

            index = twenty - 1
            if not (0 <= index < len(self.__cardinal_twenties)):
                raise IndexOutOfRangeException()
            self.append_word(builder, self.__cardinal_twenties[index], use_separator, self.separator_hundreds_tens)

            if value != 0:
                self.append_word(builder, self.get_numeral_first_19(value, True), True, self.separator_tens_ones)

        if not isCardinal:
            self.append_word(builder, self.__ordinal_suffix, False)

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        index = hundreds - 1
        if not (0 <= index < len(self.__cardinal_hundreds)):
            raise IndexOutOfRangeException()
        self.append_word(builder, self.__cardinal_hundreds[index], hasHigherDigits)

        if not isCardinal and not isNonZeroHundreds:
            self.append_word(builder, self.__ordinal_suffix, False)

    @property
    def cardinal_first_19(self) -> list[str]:
        return self.__cardinal_first_19

    @property
    def cardinal_tens(self) -> list[str]:
        raise InvalidOperationException()

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        index = thousandIndex - 1
        if not (0 <= index < len(self.__big_cardinals)):
            raise IndexOutOfRangeException()
        return self.__big_cardinals[index]

    @property
    def include_one_in_big_numbers(self) -> bool:
        return True

    def include_thousands_word(self, value: int) -> bool:
        return value != 1000

    @property
    def ordinal_first_19(self) -> list[str]:
        raise InvalidOperationException()

    @property
    def ordinal_tens(self) -> list[str]:
        raise InvalidOperationException()

    @property
    def separator(self) -> str:
        return " "

    @property
    def separator_hundreds_tens(self) -> str:
        return " eta "

    @property
    def separator_tens_ones(self) -> str:
        return "ta "

    @property
    def thousands_ordinal_suffix(self) -> str:
        return "garren"

    def use_thousand_separator(self, isCardinal: bool, thousand: int, thousands: list[int], thousandIndex: int) -> bool:
        return True

    def zero(self, isCardinal: bool) -> str:
        return "zero" if isCardinal else "nulua"