from __future__ import annotations
from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder


def _array_item(items: list[str], index: int) -> str:
    # C# never counts a negative index from the end, as Python does.
    if not 0 <= index < len(items):
        raise IndexError("Index was outside the bounds of the array.")
    return items[index]


class SpanishTextualNumber(EuropeanTextualNumberProvider):
    __cardinal_first_19: list[str] = [
    'uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once',
    'doce', 'trece', 'catorce', 'quince', 'dieciséis', 'diecisiete', 'dieciocho', 'diecinueve',
]
    __ordinal_first_19: list[str] = [
    'primero', 'segundo', 'tercero', 'cuarto', 'quinto', 'sexto', 'séptimo', 'octavo', 'noveno',
    'décimo', 'undécimo', 'duodécimo', 'decimotercero', 'decimocuarto', 'decimoquinto',
    'decimosexto', 'decimoséptimo', 'decimoctavo', 'decimonoveno',
]
    __cardinal_tens: list[str] = [
        "veinte", "treinta", "cuarenta", "cincuenta", "sesenta", "setenta", "ochenta", "noventa",
    ]
    __cardinal_twenties: list[str] = [
    'veintiuno', 'veintidós', 'veintitrés', 'veinticuatro', 'veinticinco', 'veintiséis',
    'veintisiete', 'veintiocho', 'veintinueve',
]
    __ordinal_tens: list[str] = [
        "vigésimo", "trigésimo", "cuadragésimo", "quincuagésimo",
        "sexagésimo", "septuagésimo", "octogésimo", "nonagésimo",
    ]
    __cardinal_hundreds: list[str] = [
    'ciento', 'doscientos', 'trescientos', 'cuatrocientos', 'quinientos', 'seiscientos',
    'setecientos', 'ochocientos', 'novecientos',
]
    __ordinal_hundreds: list[str] = [
    'centésimo', 'ducentésimo', 'tricentésimo', 'cuadringentésimo', 'quingentésimo', 'sexcentésimo',
    'septingentésimo', 'octingésimo', 'noningentésimo',
]
    __big_numerals: list[str] = ["mil", "millón", "mil millones"]

    @property
    def and_(self) -> str:
        return "con"

    def append_hundred(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        if value < 20:
            # WORDSNET-4984 Index out of range when converting 100.
            if value > 0:
                self.append_word(builder, self.get_numeral_first_19(value, isCardinal), True)
        elif (value > 20) and (value < 30):
            last_digit = value - 20
            if isCardinal:
                self.append_word(builder, _array_item(self.__cardinal_twenties, last_digit - 1), True)
            else:
                self.append_word(builder, self.get_numeral_ten(2, False) + self.separator + self.get_numeral_first_19(last_digit, False), True)
        else:  # 20, 30-99
            tens = value // 10
            value -= 10 * tens
            if value == 0:
                # 20, 30, 40, ..., 90
                self.append_word(builder, self.get_numeral_ten(tens, isCardinal), True)
            else:
                self.append_word(builder, self.get_numeral_ten(tens, isCardinal) + (self.separator_tens_ones if isCardinal else self.separator) + self.get_numeral_first_19(value, isCardinal), True)

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        table = self.__cardinal_hundreds if isCardinal else self.__ordinal_hundreds
        self.append_word(builder, _array_item(table, hundreds - 1), True)

    @property
    def cardinal_first_19(self) -> list[str]:
        return self.__cardinal_first_19

    @property
    def cardinal_tens(self) -> list[str]:
        return self.__cardinal_tens

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        return _array_item(self.__big_numerals, thousandIndex - 1)

    @property
    def include_one_in_big_numbers(self) -> bool:
        return False

    def merge_ordinal_thousands(self, thousand: int) -> bool:
        return True

    @property
    def ordinal_first_19(self) -> list[str]:
        return self.__ordinal_first_19

    @property
    def ordinal_tens(self) -> list[str]:
        return self.__ordinal_tens

    @property
    def separator_tens_ones(self) -> str:
        return " y "

    @property
    def thousands_ordinal_suffix(self) -> str:
        return "ésimo"

    def zero(self, isCardinal: bool) -> str:
        return "cero"