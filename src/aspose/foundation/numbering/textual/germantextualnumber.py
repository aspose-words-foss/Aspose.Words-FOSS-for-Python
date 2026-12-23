from __future__ import annotations
from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder


class GermanTextualNumber(EuropeanTextualNumberProvider):
    __cardinal_first_19: list[str] = [
    'ein', 'zwei', 'drei', 'vier', 'fünf', 'sechs', 'sieben', 'acht', 'neun', 'zehn', 'elf',
    'zwölf', 'dreizehn', 'vierzehn', 'fünfzehn', 'sechzehn', 'siebzehn', 'achtzehn', 'neunzehn',
]
    __cardinal_tens: list[str] = [
        "zwanzig", "dreißig", "vierzig", "fünfzig",
        "sechzig", "siebzig", "achtzig", "neunzig",
    ]
    __ordinal_first_19: list[str] = [
    'erste', 'zweite', 'dritte', 'vierte', 'fünfte', 'sechste', 'siebente', 'achte', 'neunte',
    'zehnte', 'elfte', 'zwölfte', 'dreizehnte', 'vierzehnte', 'fünfzehnte', 'sechzehnte',
    'siebzehnte', 'achtzehnte', 'neunzehnte',
]
    __ordinal_tens: list[str] = [
        "zwanzigste", "dreißigste", "vierzigste", "fünfzigste",
        "sechzigste", "siebzigste", "achtzigste", "neunzigste",
    ]
    __big_numerals: list[str] = ["tausend", "million", "millarde"]

    @property
    def and_(self) -> str:
        return "und"

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:

        if hundreds != 1 or hasHigherDigits:
            index = hundreds - 1
            if not 0 <= index < len(self.__cardinal_first_19):
                raise IndexError("Index was outside the bounds of the array.")
            self.append_word(builder, self.__cardinal_first_19[index], False)
        self.append_word(builder, "hundert", False)

        if not (isCardinal or isNonZeroHundreds):
            self.append_word(builder, "ste", False)

    @property
    def cardinal_first_19(self) -> list[str]:
        return self.__cardinal_first_19

    @property
    def cardinal_tens(self) -> list[str]:
        return self.__cardinal_tens

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        index = thousandIndex - 1
        if not 0 <= index < len(self.__big_numerals):
            raise IndexError("Index was outside the bounds of the array.")
        return self.__big_numerals[index]

    @property
    def include_one_in_big_numbers(self) -> bool:
        return True

    @property
    def is_first_letter_always_uppercase(self) -> bool:
        return True

    @property
    def is_german(self) -> bool:
        return True

    def merge_ordinal_thousands(self, thousand: int) -> bool:
        return True

    @property
    def ordinal_first_19(self) -> list[str]:
        return self.__ordinal_first_19

    @property
    def ordinal_tens(self) -> list[str]:
        return self.__ordinal_tens

    @property
    def separator(self) -> str:
        return ""

    @property
    def separator_hundreds_tens(self) -> str:
        return ""

    @property
    def separator_tens_ones(self) -> str:
        return "und"

    @property
    def thousands_ordinal_suffix(self) -> str:
        return "ste"

    def zero(self, isCardinal: bool) -> str:
        return "null" if isCardinal else "nullte"