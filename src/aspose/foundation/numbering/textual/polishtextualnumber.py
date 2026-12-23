from __future__ import annotations
from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


def _remainder(dividend: int, divisor: int) -> int:
    # C# % takes the sign of the dividend; Python % takes the divisor's.
    magnitude = abs(dividend) % abs(divisor)
    return -magnitude if dividend < 0 else magnitude


def _list_item(items: list[int], index: int) -> int:
    # A C# List<int> indexer: a negative index is out of range too.
    if not 0 <= index < len(items):
        raise ArgumentOutOfRangeException("index")
    return items[index]


def _array_item(items: list[str], index: int) -> str:
    # A C# array indexer: a negative index is out of range too.
    if not 0 <= index < len(items):
        raise IndexOutOfRangeException()
    return items[index]


class PolishTextualNumber(EuropeanTextualNumberProvider):
    __cardinal_first_19: list[str] = [
    'jeden', 'dwa', 'trzy', 'cztery', 'pięć', 'sześć', 'siedem', 'osiem', 'dziewięć', 'dziesięć',
    'jedenaście', 'dwanaście', 'trzynaście', 'czternaście', 'piętnaście', 'szesnaście',
    'siedemnaście', 'osiemnaście', 'dziewiętnaście',
]
    __ordinal_first_19: list[str] = [
    'pierwszy', 'drugi', 'trzeci', 'czwarty', 'piąty', 'szósty', 'siódmy', 'ósmy', 'dziewiąty',
    'dziesiąty', 'jedenasty', 'dwunasty', 'trzynasty', 'czternasty', 'piętnasty', 'szesnasty',
    'siedemnasty', 'osiemnasty', 'dziewiętnasty',
]
    __cardinal_tens: list[str] = [
    'dwadzieścia', 'trzydzieści', 'czterdzieści', 'pięćdziesiąt', 'sześćdziesiąt', 'siedemdziesiąt',
    'osiemdziesiąt', 'dziewięćdziesiąt',
]
    __ordinal_tens: list[str] = [
    'dwudziesty', 'trzydziesty', 'czterdziesty', 'pięćdziesiąty', 'sześćdziesiąty',
    'siedemdziesiąty', 'osiemdziesiąty', 'dziewięćdziesiąty',
]
    __ordinal_big_tens: list[str] = [
    'dziesiącio', 'dwudziesto', 'trzydziesto', 'czterdziesto', 'pięćdziesiącio', 'sześćdziesiącio',
    'siedemdziesiącio', 'osiemdziesiącio', 'dziewięćdziesiącio',
]
    __ordinal_bigs: list[str] = [
    'jedno', 'dwu', 'trzy', 'cztero', 'piącio', 'szeącio', 'siedmio', 'óąmio', 'dziewiącio',
    'dziesiącio', 'jedenasto', 'dwunasto', 'trzynasto', 'czternasto', 'piętnasto', 'szesnasto',
    'siedemnasto', 'osiemnasto', 'dziewiętnasto',
]

    @property
    def and_(self) -> str:
        return "i"

    def append_hundred_first_19(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        use_separator = self.use_hundred_separator(hundreds, isCardinal, hasHigherDigit, isCardinalOriginal, thousands, thousandIndex)
        word = self.get_numeral_first_19(value, isCardinalOriginal, thousands, thousandIndex)
        self.append_word(builder, word, True, self.separator if use_separator else "")

    def append_hundred_other(self, builder: StringBuilder, tens: int, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        use_separator = self.use_hundred_separator(hundreds, isCardinal, hasHigherDigit, isCardinalOriginal, thousands, thousandIndex)
        tens_separator = self.separator if ((isCardinal or not hasLowerDigit) and (isCardinalOriginal or thousandIndex == 0 or not self.is_last_non_zero_thousand(thousands, thousandIndex))) else ""
        word = self.get_numeral_ten(tens, isCardinalOriginal, thousands, thousandIndex) + tens_separator + self.get_numeral_first_19(value, isCardinalOriginal, thousands, thousandIndex)
        self.append_word(builder, word, True, self.separator if use_separator else "")

    def append_hundred_ten(self, builder: StringBuilder, tens: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        use_separator = self.use_hundred_separator(hundreds, isCardinal, hasHigherDigit, isCardinalOriginal, thousands, thousandIndex)
        self.append_word(builder, self.get_numeral_ten(tens, isCardinalOriginal, thousands, thousandIndex), use_separator)

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        use_separator = self.use_separator(isCardinal, hasHigherDigits, thousands, thousandIndex)
        if hundreds != 1:
            self.append_word(builder, self.get_hundreds_numeral(hundreds, isCardinalOriginal, isNonZeroHundreds, thousands, thousandIndex), use_separator)
        self.append_word(builder, self.hundred(hundreds, isCardinalOriginal, isNonZeroHundreds, thousands, thousandIndex), hundreds == 1 and use_separator)

    @property
    def cardinal_first_19(self) -> list[str]:
        return self.__cardinal_first_19

    @property
    def cardinal_tens(self) -> list[str]:
        return self.__cardinal_tens

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        if thousandIndex == 1:
            if thousand == 1:
                if not isCardinal and _list_item(thousands, 0) == 0:
                    return "tysiączny"
                return "tysiąc"
            if not isCardinal and _list_item(thousands, 0) == 0:
                return "tysięczny"
            if _remainder(thousand, 10) in (2, 3, 4):
                hundred = _remainder(thousand, 100)
                if hundred < 10 or hundred > 20:
                    return "tysiące"
            return "tysięcy"
        if thousandIndex == 2:
            return "milion" if isCardinal else "milionowy"
        if thousandIndex == 3:
            return "miliard" if isCardinal else "miliardowy"
        raise ArgumentOutOfRangeException("thousandIndex")

    def get_hundreds_numeral(self, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, thousands: list[int], thousandIndex: int) -> str:
        if isCardinal:
            if hundreds == 2:
                return "dwie"
        elif thousandIndex == 0:
            if hundreds == 2:
                return "dwie" if isNonZeroHundreds else "dwu"
        elif self.is_last_non_zero_thousand(thousands, thousandIndex):
            if hundreds == 2:
                return "dwu"
            if hundreds == 6:
                return "szeuść"
        elif hundreds == 2:
            return "dwie"
        # The two-argument overload is the base class's; this class's own one takes four.
        return EuropeanTextualNumberProvider.get_numeral_first_19(self, hundreds, True)

    def get_numeral_first_19(self, value: int, isCardinal: bool, thousands: list[int], thousandIndex: int) -> str:
        if isCardinal:
            return EuropeanTextualNumberProvider.get_numeral_first_19(self, value, True)
        if thousandIndex == 0:
            return EuropeanTextualNumberProvider.get_numeral_first_19(self, value, False)
        if not self.is_last_non_zero_thousand(thousands, thousandIndex):
            return EuropeanTextualNumberProvider.get_numeral_first_19(self, value, True)
        return _array_item(self.__ordinal_bigs, value - 1)

    def get_numeral_ten(self, value: int, isCardinal: bool, thousands: list[int], thousandIndex: int) -> str:
        if isCardinal:
            return EuropeanTextualNumberProvider.get_numeral_ten(self, value, True)
        if thousandIndex == 0:
            return EuropeanTextualNumberProvider.get_numeral_ten(self, value, False)
        if not self.is_last_non_zero_thousand(thousands, thousandIndex):
            return EuropeanTextualNumberProvider.get_numeral_ten(self, value, True)
        return _array_item(self.__ordinal_big_tens, value - 1)

    @staticmethod
    def hundred(hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, thousands: list[int], thousandIndex: int) -> str:
        if isCardinal or (thousandIndex == 0 and isNonZeroHundreds) or (thousandIndex != 0 and not EuropeanTextualNumberProvider.is_last_non_zero_thousand(thousands, thousandIndex)):
            if hundreds == 1:
                return "sto"
            if hundreds == 2:
                return "ście"
            if hundreds == 3 or hundreds == 4:
                return "sta"
            return "set"
        if thousandIndex == 0:
            return "setny"
        return "stu" if hundreds < 5 else "set"

    @property
    def include_one_in_big_numbers(self) -> bool:
        return False

    @property
    def ordinal_first_19(self) -> list[str]:
        return self.__ordinal_first_19

    @property
    def ordinal_tens(self) -> list[str]:
        return self.__ordinal_tens

    @property
    def separator_tens_ones(self) -> str:
        return " "

    @property
    def thousands_ordinal_suffix(self) -> str:
        return ""

    @staticmethod
    def use_hundred_separator(hundreds: int, isCardinal: bool, hasHigherDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> bool:
        return (hundreds != 0 or PolishTextualNumber.use_separator(isCardinal, hasHigherDigit, thousands, thousandIndex)) and (isCardinalOriginal or thousandIndex == 0 or not EuropeanTextualNumberProvider.is_last_non_zero_thousand(thousands, thousandIndex))

    @staticmethod
    def use_separator(isCardinal: bool, hasHigherDigit: bool, thousands: list[int], thousandIndex: int) -> bool:
        if isCardinal or not hasHigherDigit:
            return True
        next_thousand = _list_item(thousands, thousandIndex + 1)
        return _remainder(next_thousand, 100) < 20 or _remainder(next_thousand, 10) != 0

    def use_thousand_separator(self, isCardinal: bool, thousand: int, thousands: list[int], thousandIndex: int) -> bool:
        if not EuropeanTextualNumberProvider.use_thousand_separator(self, isCardinal, thousand, thousands, thousandIndex):
            return False
        if isCardinal:
            return True
        return not self.is_last_non_zero_thousand(thousands, thousandIndex)

    def zero(self, isCardinal: bool) -> str:
        return "zero" if isCardinal else "zerowy"