from __future__ import annotations
from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.foundation.common import formatterpal
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')


class DutchTextualNumber(EuropeanTextualNumberProvider):
    __cardinal_first_19: list[str] = [
    'één', 'twee', 'drie', 'vier', 'vijf', 'zes', 'zeven', 'acht', 'negen', 'tien', 'elf', 'twaalf',
    'dertien', 'veertien', 'vijftien', 'zestien', 'zeventien', 'achttien', 'negentien',
]
    __ordinal_first_19: list[str] = [
    'eerste', 'tweede', 'derde', 'vierde', 'vijfde', 'zesde', 'zevende', 'achtse', 'negende',
    'tiende', 'elfde', 'twaalfde', 'dertiende', 'veertiende', 'vijftiende', 'zestiende',
    'zeventiende', 'achttiende', 'negentiende',
]
    __cardinal_tens: list[str] = ["twintig", "dertig", "veertig", "vijftig", "zestig", "zeventig", "tachtig", "negentig"]
    __big_numerals: list[str] = ["duizend", "miljoen", "miljard"]

    @property
    def and_(self) -> str:
        return "en"

    def append_hundred_first_19(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        word = self.get_numeral_first_19(value, isCardinal)
        self.append_word(builder, word, False, "")

    def append_hundred_other(self, builder: StringBuilder, tens: int, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        numeral_first_19 = self.get_numeral_first_19(value, isCardinal)
        # The dots on the ë (called trema) are used in Dutch to separate clashing vowels.
        last = len(numeral_first_19) - 1
        if not (0 <= last < len(numeral_first_19)):
            raise IndexError("Index was outside the bounds of the array.")
        word = (numeral_first_19
                + ("ën" if numeral_first_19[last] == "e" else "en")
                + self.get_numeral_ten(tens, isCardinal)
                + ("" if isCardinal else "ste"))
        self.append_word(builder, word, False, "")

    def append_hundred_ten(self, builder: StringBuilder, tens: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        self.append_word(builder, self.get_numeral_ten(tens, isCardinal), False)

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        self.append_word(builder, self.get_numeral_first_19(hundreds, True), False)
        self.append_word(builder, self.hundred(), False)

    @property
    def cardinal_first_19(self) -> list[str]:
        return self.__cardinal_first_19

    @property
    def cardinal_tens(self) -> list[str]:
        return self.__cardinal_tens

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        index = thousandIndex - 1
        if not (0 <= index < len(self.__big_numerals)):
            raise IndexError("Index was outside the bounds of the array.")
        return self.__big_numerals[index]

    @staticmethod
    def hundred() -> str:
        return "honderd"

    @property
    def include_one_in_big_numbers(self) -> bool:
        return True

    def include_thousands_word(self, value: int) -> bool:
        return value != 1000

    @property
    def ordinal_first_19(self) -> list[str]:
        return self.__ordinal_first_19

    @property
    def ordinal_tens(self) -> list[str]:
        return self.__cardinal_tens

    @property
    def separator(self) -> str:
        return " "

    @property
    def separator_tens_ones(self) -> str:
        return ""

    @property
    def thousands_ordinal_suffix(self) -> str:
        return "ste"

    def use_thousand_separator(self, isCardinal: bool, thousand: int, thousands: list[int], thousandIndex: int) -> bool:
        if (1 <= thousand <= 19) or (100 <= thousand <= 119):
            return False
        if thousand >= 200:
            text = formatterpal.int_to_str(thousand)
            index = 1
            if not (0 <= index < len(text)):
                raise IndexError("Index was outside the bounds of the array.")
            second_digit = text[index]
            if second_digit == "0" or second_digit == "1":
                return False
        return isCardinal

    def zero(self, isCardinal: bool) -> str:
        return "nul"