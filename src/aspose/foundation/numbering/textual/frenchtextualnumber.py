from __future__ import annotations
from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import NotImplementedException
else:
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')


class FrenchTextualNumber(EuropeanTextualNumberProvider):
    __cardinal_first_16: list[str] = [
    'un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix', 'onze', 'douze',
    'treize', 'quatorze', 'quinze', 'seize',
]
    __ordinal_first_16: list[str] = [
    'unième', 'deuxième', 'troisième', 'quatrième', 'cinquième', 'sixième', 'septième', 'huitième',
    'neuvième', 'dixième', 'onzième', 'douzième', 'treizième', 'quatorzième', 'quinzième',
    'seizième',
]
    __cardinal_tens_first_6: list[str] = ["dix", "vingt", "trente", "quarante", "cinquante", "soixante"]
    __ordinal_tens_first_6: list[str] = ["dixième", "vingtième", "trentième", "quarantième", "cinquantième", "soixantième"]
    __big_numerals: list[str] = ["mille", "million", "milliard"]
    __ordinal_suffix: str = "ième"
    __cardinal_singular_hundred: str = "cent"
    __cardinal_plural_hundred: str = __cardinal_singular_hundred + "s"
    __ordinal_hundred: str = __cardinal_singular_hundred + __ordinal_suffix
    __cardinal_eighty: str = "quatre-vingts"
    __eighty: str = "quatre-vingt"
    __ordinal_eighty: str = "quatre-vingtième"
    __first: str = "premier"

    @property
    def and_(self) -> str:
        return "et"

    def append_hundred(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        if value == 0:
            return

        tens = abs(value) // 10
        if value < 0:
            tens = -tens
        ones = value - 10 * tens

        if value < 70:  # 1-69
            if value == 1 and not isCardinal and not hasHigherDigit and not hasLowerDigit:
                self.append_word(builder, self.__first, True)  # 1
            else:
                self.append_word(builder, self.convert_core(value, isCardinal), True)  # 2-69
        elif value < 80:  # 70-79
            self.append_word(builder, self.get_french_numeral_ten(6, True) + self.get_separator_tens_ones(7, ones) + self.convert_core(value - 60, isCardinal), True)
        elif value == 80:  # 80
            self.append_word(builder, self.__cardinal_eighty if isCardinalOriginal else (self.__eighty if hasLowerDigit else self.__ordinal_eighty), True)
        else:  # 81-99
            self.append_word(builder, self.__eighty + self.get_separator_tens_ones(tens, ones) + self.convert_core(value - 80, isCardinal), True)

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        cardinal = isCardinal or isNonZeroHundreds
        if hundreds != 1:
            self.append_word(builder, self.get_numeral_first_16(hundreds, True), True)
        self.append_word(builder, self.hundred(hundreds, cardinal, isNonZeroHundreds), True)

    def append_thousands_ordinal_suffix(self, builder: StringBuilder) -> None:
        # mille -> millième
        if builder[builder.length - 1] == 'e':
            builder.length -= 1
        super().append_thousands_ordinal_suffix(builder)

    @property
    def cardinal_first_19(self) -> list[str]:
        raise NotImplementedException("The CardinalFirst19 property not actual for FrenchTextualNumber")

    @property
    def cardinal_tens(self) -> list[str]:
        raise NotImplementedException("The CardinalTens property not actual for FrenchTextualNumber")

    @staticmethod
    def convert_core(value: int, isCardinal: bool) -> str:
        if value <= 0:
            return ""

        if value < 17:  # 1-16
            return FrenchTextualNumber.get_numeral_first_16(value, isCardinal)

        if value < 70:  # 17-69
            tens = value // 10
            value -= 10 * tens

            if value == 0:
                # 20, 30, 40, 50, 60
                return FrenchTextualNumber.get_french_numeral_ten(tens, isCardinal)

            return FrenchTextualNumber.get_french_numeral_ten(tens, True) + FrenchTextualNumber.get_separator_tens_ones(tens, value) + FrenchTextualNumber.get_numeral_first_16(value, isCardinal)

        return ""

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        index = thousandIndex - 1
        if not 0 <= index < len(self.__big_numerals):
            raise IndexOutOfRangeException()
        return self.__big_numerals[index]

    @staticmethod
    def get_french_numeral_ten(tens: int, isCardinal: bool) -> str:
        index = tens - 1
        values = FrenchTextualNumber.__cardinal_tens_first_6 if isCardinal else FrenchTextualNumber.__ordinal_tens_first_6
        if not 0 <= index < len(values):
            raise IndexOutOfRangeException()
        return values[index]

    @staticmethod
    def get_numeral_first_16(n: int, isCardinal: bool) -> str:
        index = n - 1
        values = FrenchTextualNumber.__cardinal_first_16 if isCardinal else FrenchTextualNumber.__ordinal_first_16
        if not 0 <= index < len(values):
            raise IndexOutOfRangeException()
        return values[index]

    @staticmethod
    def get_separator_tens_ones(tens: int, ones: int) -> str:
        if tens > 7 or ones != 1:
            return "-"
        return " et "

    @staticmethod
    def hundred(hundreds: int, isCardinal: bool, isNonZeroHundreds: bool) -> str:
        if isCardinal:
            if hundreds != 1 and not isNonZeroHundreds:
                return FrenchTextualNumber.__cardinal_plural_hundred
            return FrenchTextualNumber.__cardinal_singular_hundred
        return FrenchTextualNumber.__ordinal_hundred

    @property
    def include_one_in_big_numbers(self) -> bool:
        return False

    @property
    def ordinal_first_19(self) -> list[str]:
        raise NotImplementedException("The OrdinalFirst19 property not actual for FrenchTextualNumber")

    @property
    def ordinal_tens(self) -> list[str]:
        raise NotImplementedException("The OrdinalTens property not actual for FrenchTextualNumber")

    @property
    def thousands_ordinal_suffix(self) -> str:
        return self.__ordinal_suffix

    def zero(self, isCardinal: bool) -> str:
        return "zéro"