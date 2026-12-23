from __future__ import annotations
from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class CroatianTextualNumber(EuropeanTextualNumberProvider):
    __cardinal_first_19: list[str] = [
    'jedan', 'dva', 'tri', 'četiri', 'pet', 'šest', 'sedam', 'osam', 'devet', 'deset', 'jedanaest',
    'dvanaest', 'trinaest', 'četrnaest', 'petnaest', 'šesnaest', 'sedamnaest', 'osamnaest',
    'devetnaest',
]
    __ordinal_first_19: list[str] = [
    'prvi', 'drugi', 'treći', 'četvrti', 'peti', 'šesti', 'sedmi', 'osmi', 'deveti', 'deseti',
    'jedanaesti', 'dvanaesti', 'trinaesti', 'četrnaesti', 'petnaesti', 'šesnaesti', 'sedamnaesti',
    'osamnaesti', 'devetnaesti',
]
    __cardinal_tens: list[str] = ["dvadeset", "trideset", "četrdeset", "pedeset", "šezdeset", "sedamdeset", "osamdeset", "devedeset"]
    __ordinal_tens: list[str] = ["dvadeseti", "trideseti", "četrdeseti", "pedeseti", "šezdeseti", "sedamdeseti", "osamdeseti", "devedeseti"]

    @property
    def and_(self) -> str:
        return "i"

    def append_hundred_first_19(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        word = self.get_numeral_first_19(value, isCardinal, thousandIndex)
        self.append_word(builder, word, True, self.separator)

    def append_hundred_other(self, builder: StringBuilder, tens: int, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        word = self.get_numeral_ten(tens, isCardinal, isCardinalOriginal) + self.separator + super().get_numeral_first_19(value, isCardinal)
        self.append_word(builder, word, True, self.separator)

    def append_hundred_ten(self, builder: StringBuilder, tens: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        self.append_word(builder, self.get_numeral_ten(tens, isCardinal, isCardinalOriginal), True)

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        if hundreds != 1:
            self.append_word(builder, self.get_hundreds_numeral(hundreds, isCardinal, isNonZeroHundreds), True)
        self.append_word(builder, self.hundred(isCardinal, isNonZeroHundreds), hundreds == 1)

    @property
    def cardinal_first_19(self) -> list[str]:
        return self.__cardinal_first_19

    @property
    def cardinal_tens(self) -> list[str]:
        return self.__cardinal_tens

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        # C# integer / and % truncate toward zero, and % takes the dividend's sign.
        if thousandIndex == 1:
            if not isCardinal and self.is_last_non_zero_thousand(thousands, thousandIndex):
                return "tisućiti"
            value = -1
            hundred = thousand % 100 if thousand >= 0 else -((-thousand) % 100)
            if hundred == 0:
                value = thousand // 100 if thousand >= 0 else -((-thousand) // 100)
            elif (hundred < 10) or (hundred >= 20):
                value = thousand % 10 if thousand >= 0 else -((-thousand) % 10)
            if value in (0, 1):
                return "tisuću"
            if value in (2, 3, 4):
                return "tisuće"
            return "tisuća"
        if thousandIndex == 2:
            return "milijun"
        if thousandIndex == 3:
            return "milijarda"
        raise ArgumentOutOfRangeException("thousandIndex")

    def get_hundreds_numeral(self, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool) -> str:
        if hundreds == 2:
            return "dvje"
        if hundreds == 6:
            if isCardinal or isNonZeroHundreds:
                return "še"
        return super().get_numeral_first_19(hundreds, True)

    def get_numeral_first_19(self, value: int, isCardinal: bool, thousandIndex: int) -> str:
        if isCardinal and (thousandIndex != 0):
            if value == 1:
                return "jedna"
            if value == 2:
                return "dvije"
        # The two-argument overload is the base's; this one shadows its name.
        return super().get_numeral_first_19(value, isCardinal)

    def get_numeral_ten(self, value: int, isCardinal: bool, isCardinalOriginal: bool) -> str:
        if isCardinal and not isCardinalOriginal and (value == 3):
            return "tridest"
        return super().get_numeral_ten(value, isCardinal)

    @staticmethod
    def hundred(isCardinal: bool, isNonZeroHundreds: bool) -> str:
        if not isCardinal and not isNonZeroHundreds:
            return "stoti"
        return "sto"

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

    def zero(self, isCardinal: bool) -> str:
        return "nula" if isCardinal else "nulti"