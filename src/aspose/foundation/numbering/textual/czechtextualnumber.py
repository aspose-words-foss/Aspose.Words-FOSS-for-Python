from __future__ import annotations
import math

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


class CzechTextualNumber(EuropeanTextualNumberProvider):
    __cardinal_first_19: list[str] = [
    'jedna', 'dva', 'tři', 'čtyři', 'pět', 'šest', 'sedm', 'osm', 'devět', 'deset', 'jedenáct',
    'dvanáct', 'třináct', 'čtrnáct', 'patnáct', 'šestnáct', 'sedmnáct', 'osmnáct', 'devatenáct',
]
    __ordinal_first_19: list[str] = [
    'první', 'druhý', 'třetí', 'čtvrtý', 'pátý', 'šestý', 'sedmý', 'osmý', 'devátý', 'desátý',
    'jedenáctý', 'dvanáctý', 'třináctý', 'čtrnáctý', 'patnáctý', 'šestnáctý', 'sedmnáctý',
    'osmnáctý', 'devatenáctý',
]
    __ordinal_hundreds: list[str] = ["", "dvou", "tří", "čtyř", "pěti", "šesti", "sedmi", "osmi", "devíti"]
    __cardinal_tens: list[str] = ["dvacet", "třicet", "čtyřicet", "padesát", "šedesát", "sedmdesát", "osmdesát", "devadesát"]
    __ordinal_tens: list[str] = ["dvacátý", "třicátý", "čtyřicátý", "padesátý", "šedesátý", "sedmdesátý", "osmdesátý", "devadesátý"]

    @property
    def and_(self) -> str:
        return "a"

    def append_hundred_first_19(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        use_separator = self.use_hundred_separator(isCardinalOriginal, hundreds, hasLowerDigit)
        word = self.get_numeral_first_19(value, isCardinalOriginal)
        self.append_word(builder, word, True, self.separator if use_separator else "")

    def append_hundred_other(self, builder: StringBuilder, tens: int, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        use_separator = self.use_hundred_separator(isCardinalOriginal, hundreds, hasLowerDigit)
        if isCardinalOriginal or (not hasLowerDigit) or ((tens != 7) and (tens != 8)):
            tens_separator = self.separator
        else:
            tens_separator = ""
        word = self.get_numeral_ten(tens, isCardinalOriginal) + tens_separator + self.get_numeral_first_19(value, isCardinalOriginal)
        self.append_word(builder, word, True, self.separator if use_separator else "")

    def append_hundred_ten(self, builder: StringBuilder, tens: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        use_separator = self.use_hundred_separator(isCardinalOriginal, hundreds, hasLowerDigit)
        self.append_word(builder, self.get_numeral_ten(tens, isCardinalOriginal), use_separator)

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        if (hundreds != 1) or (isCardinalOriginal and hasLowerDigits):
            self.append_word(builder, self.get_hundreds_numeral(hundreds, isCardinalOriginal, hasLowerDigits), True)
        if isCardinalOriginal:
            use_separator = not hasLowerDigits
        else:
            use_separator = hundreds == 1
        self.append_word(builder, self.hundred(hundreds, isCardinalOriginal, hasLowerDigits), use_separator)

    @property
    def cardinal_first_19(self) -> list[str]:
        return self.__cardinal_first_19

    @property
    def cardinal_tens(self) -> list[str]:
        return self.__cardinal_tens

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        # C# % keeps the sign of the dividend; math.fmod does the same.
        if thousandIndex == 1:
            if not isCardinal:
                return "tisící"
            if thousand in (200, 300, 400):
                return "tisíce"
            hundred = int(math.fmod(thousand, 100))
            if int(math.fmod(thousand, 10)) in (2, 3, 4):
                if (hundred < 10) or (hundred > 20):
                    return "tisíce"
            return "tisíc"
        if thousandIndex == 2:
            return "miliónů"
        if thousandIndex == 3:
            return "miliarda"
        raise ArgumentOutOfRangeException("thousandIndex")

    def get_hundreds_numeral(self, hundreds: int, isCardinal: bool, hasLowerDigits: bool) -> str:
        if not isCardinal:
            index = hundreds - 1
            if not (0 <= index < len(self.__ordinal_hundreds)):
                raise IndexOutOfRangeException()
            return self.__ordinal_hundreds[index]
        if (not hasLowerDigits) and (hundreds == 2):
            return "dvě"
        return self.get_numeral_first_19(hundreds, True)

    @staticmethod
    def hundred(hundreds: int, isCardinal: bool, hasLowerDigits: bool) -> str:
        if isCardinal:
            if hasLowerDigits:
                return "sto"
            if hundreds == 1:
                return "sto"
            if hundreds == 2:
                return "stě"
            if hundreds in (3, 4):
                return "sta"
            return "set"
        return "stý"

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
    def use_hundred_separator(isCardinalOriginal: bool, hundreds: int, hasLowerDigit: bool) -> bool:
        return (not isCardinalOriginal) or (hundreds == 0) or (not hasLowerDigit)

    def use_thousand_separator(self, isCardinal: bool, thousand: int, thousands: list[int], thousandIndex: int) -> bool:
        if not super().use_thousand_separator(isCardinal, thousand, thousands, thousandIndex):
            return False
        if isCardinal:
            return int(math.fmod(thousand, 100)) != 0
        return int(math.fmod(thousand, 100)) not in (10, 70, 80)

    def zero(self, isCardinal: bool) -> str:
        return "nula" if isCardinal else "nultý"