from __future__ import annotations
from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder


class PortugueseTextualNumber(EuropeanTextualNumberProvider):
    __cardinal_first_19: list[str] = [
    'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze',
    'treze', 'catorze', 'quinze', 'dezasseis', 'dezassete', 'dezoito', 'dezanove',
]
    __ordinal_first_19: list[str] = [
    'primeiro', 'segundo', 'terceiro', 'quarto', 'quinto', 'sexto', 'sétimo', 'oitavo', 'nono',
    'décimo', 'décimo primeiro', 'décimo segundo', 'décimo terceiro', 'décimo quarto',
    'décimo quinto', 'décimo sexto', 'décimo sétimo', 'décimo oitavo', 'décimo nono',
]
    __cardinal_tens: list[str] = [
        "vinte", "trinta", "quarenta", "cinquenta",
        "sessenta", "setenta", "oitenta", "noventa",
    ]
    __ordinal_tens: list[str] = [
        "vigésimo", "trigésimo", "quadragésimo", "quinquagésimo",
        "sexagésimo", "septuagésimo", "octagésimo", "nonagésimo",
    ]
    __cardinal_hundreds: list[str] = [
        "cento", "duzentos", "trezentos", "quatrocentos", "quinhentos",
        "seiscentos", "setecentos", "oitocentos", "novecentos",
    ]
    __ordinal_hundreds: list[str] = [
    'centésimo', 'ducentésimo', 'tricentésimo', 'quadrigentésimo', 'quingentésimo', 'seiscentésimo',
    'septigentésimo', 'octigentésimo', 'nongentésimo',
]
    __big_numerals: list[str] = ["mil", "milhão", "bilião"]

    @property
    def and_(self) -> str:
        return "e"

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        if (hundreds == 1) and not isNonZeroHundreds and isCardinal:
            self.append_word(builder, "cem", True)
        else:
            index = hundreds - 1
            if not 0 <= index < len(self.__cardinal_hundreds):
                raise IndexError("Index was outside the bounds of the array.")
            cardinal_number = self.__cardinal_hundreds[index]
            if not isCardinal and not 0 <= index < len(self.__ordinal_hundreds):
                raise IndexError("Index was outside the bounds of the array.")
            self.append_word(builder, cardinal_number if isCardinal else self.__ordinal_hundreds[index], isCardinal)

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
        return False

    @property
    def ordinal_first_19(self) -> list[str]:
        return self.__ordinal_first_19

    @property
    def ordinal_tens(self) -> list[str]:
        return self.__ordinal_tens

    @property
    def separator_hundreds_tens(self) -> str:
        return " e "

    @property
    def separator_tens_ones(self) -> str:
        return " e "

    @property
    def thousands_ordinal_suffix(self) -> str:
        return "ésimo"

    def zero(self, isCardinal: bool) -> str:
        return "zero"