from __future__ import annotations
from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import IndexOutOfRangeException
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


class CatalanTextualNumber(EuropeanTextualNumberProvider):
    __separator_other: str = "-"
    __big_hundreds: list[str] = ["", "dos", "tres", "cuatro", "cinc", "seis", "sete", "ocho", "nove"]
    __cardinal_first_19: list[str] = [
    'u', 'dos', 'tres', 'quatre', 'cinc', 'sis', 'set', 'vuit', 'nou', 'deu', 'onze', 'dotze',
    'tretze', 'catorze', 'quinze', 'setze', 'disset', 'divuit', 'dinou',
]
    __ordinal_first_19: list[str] = [
    'primer', 'segon', 'tercer', 'quart', 'cinquè', 'sisè', 'setè', 'vuitè', 'novè', 'desè', 'onzè',
    'dozè', 'tretzè', 'catorzè', 'quinzè', 'setzè', 'dissetè', 'divuitè', 'dinovè',
]
    __cardinal_tens: list[str] = ['vint', 'trenta', 'quaranta', 'cinquanta', 'seixanta', 'setanta', 'vuitanta', 'noranta']
    __ordinal_tens: list[str] = __cardinal_tens
    __big_numerals: list[str] = ["mil", "milió", "miliard"]
    __big_20: str = "vine"
    __ordinal_suffix: str = "é"
    __cardinal_hundred: str = "cent"
    __ordinal_hundred: str = "cené"

    @property
    def and_(self) -> str:
        return "coma"

    def append_hundred(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        if value < 1:
            return
        if value < 20:
            self.append_word(builder, self.get_first_19(value, isCardinal, hasHigherDigit, hasLowerDigit), True)
            return
        tens = value // 10
        ones = value - 10 * tens
        # 20, 30, 40, ..., 90; 'vine' is written for round cardinal '20' in big numbers.
        is_big_round_20 = hasLowerDigit and (ones == 0) and (tens == 2)
        word = self.__big_20 if (is_big_round_20 and isCardinalOriginal) else self.get_numeral_ten(tens, isCardinal)
        self.append_word(builder, word, True)
        if ones == 0:
            return
        # Resolve separator between tens and ones.
        if not hasLowerDigit:
            # Very first thousand.
            self.append_word(builder, self.separator_tens_ones, False)
        elif isCardinalOriginal:
            # Cardinals.
            if tens != 2:
                self.append_word(builder, self.separator_hundreds_tens, False)
        else:
            # Ordinals.
            self.append_word(builder, self.separator_tens_ones if tens == 2 else self.__separator_other, False)
        # Before 'mil' (1000) digit '1' should not be written.
        if isCardinalOriginal and hasLowerDigit and ones == 1:
            return
        one = self.get_first_19(ones, isCardinal, True, hasLowerDigit)
        self.append_word(builder, one, False)

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        # Hundreds equal to '1' are not written.
        if hundreds > 1:
            if hasLowerDigits:
                index = hundreds - 1
                if not (0 <= index < len(self.__big_hundreds)):
                    raise IndexOutOfRangeException()
                hundred = self.__big_hundreds[index]
            else:
                hundred = self.get_numeral_first_19(hundreds, True)
            self.append_word(builder, hundred + self.__separator_other, hasHigherDigits)
        # When not a round hundred, like 100, 200,...900, the cardinal hundred has to be written.
        if isNonZeroHundreds:
            self.append_word(builder, self.__cardinal_hundred, hundreds == 1)
        else:
            self.append_word(builder, self.__cardinal_hundred if isCardinal else self.__ordinal_hundred, hasHigherDigits and hundreds == 1)
        # Add 's' for plural cardinal.
        if isCardinal and hundreds > 1:
            self.append_word(builder, "s", False)

    def append_thousands_ordinal_suffix(self, builder: StringBuilder) -> None:
        # Add suffix only for mils.
        if not stringutil.is_ends_with(builder, self.__big_numerals[0]):
            return
        super().append_thousands_ordinal_suffix(builder)

    @property
    def cardinal_first_19(self) -> list[str]:
        return self.__cardinal_first_19

    @property
    def cardinal_tens(self) -> list[str]:
        return self.__cardinal_tens

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        index = thousandIndex - 1
        if not (0 <= index < len(self.__big_numerals)):
            raise IndexOutOfRangeException()
        return self.__big_numerals[index]

    def get_first_19(self, value: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool) -> str:
        if value < 1:
            return ""
        # Catalan ordinal digits 1-3 are ordinal only when they stand on their own.
        use_cardinal = (value <= 3) and (hasLowerDigit or hasHigherDigit)
        s = self.get_numeral_first_19(value, use_cardinal or isCardinal)
        long_form_suffix = "n"
        if (value == 1) and ((not isCardinal and hasHigherDigit) or hasLowerDigit):
            s = s + long_form_suffix
        long_ordinal_suffix = "è"
        if use_cardinal and not isCardinal:
            s = s + ("" if hasLowerDigit else long_ordinal_suffix)
        return s

    @property
    def include_one_in_big_numbers(self) -> bool:
        return True

    def include_thousands_word(self, value: int) -> bool:
        return value >= 2000

    @property
    def ordinal_first_19(self) -> list[str]:
        return self.__ordinal_first_19

    @property
    def ordinal_tens(self) -> list[str]:
        return self.__ordinal_tens

    @property
    def separator_hundreds_tens(self) -> str:
        return " y "

    @property
    def separator_tens_ones(self) -> str:
        return "-i-"

    @property
    def thousands_ordinal_suffix(self) -> str:
        return self.__ordinal_suffix

    def use_thousand_separator(self, isCardinal: bool, thousand: int, thousands: list[int], thousandIndex: int) -> bool:
        has_lower_digit = thousandIndex > 0 and not self.is_last_non_zero_thousand(thousands, thousandIndex)
        # C# % and / truncate toward zero, unlike Python's floored results.
        ones = thousand % 10 if thousand >= 0 else -((-thousand) % 10)
        quotient = (thousand - ones) // 10
        tens = quotient % 10 if quotient >= 0 else -((-quotient) % 10)
        if isCardinal and (ones == 1) and has_lower_digit and (tens > 2):
            return False
        return super().use_thousand_separator(isCardinal, thousand, thousands, thousandIndex)

    def zero(self, isCardinal: bool) -> str:
        return "zero" if isCardinal else ""