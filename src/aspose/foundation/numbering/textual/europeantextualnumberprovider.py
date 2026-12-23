from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder


class EuropeanTextualNumberProvider:
    @property
    def and_(self) -> str:
        raise NotImplementedError

    def append_hundred(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        if value < 20:
            # WORDSNET-4984 Index out of range when converting 100.
            if value > 0:
                self.append_hundred_first_19(builder, value, hundreds, isCardinal, hasHigherDigit, hasLowerDigit, isCardinalOriginal, thousands, thousandIndex)
        else:  # 20-99
            tens = value // 10
            value -= 10 * tens

            if value == 0:  # 20, 30, 40, ..., 90
                self.append_hundred_ten(builder, tens, hundreds, isCardinal, hasHigherDigit, hasLowerDigit, isCardinalOriginal, thousands, thousandIndex)
            else:
                self.append_hundred_other(builder, tens, value, hundreds, isCardinal, hasHigherDigit, hasLowerDigit, isCardinalOriginal, thousands, thousandIndex)

    def append_hundred_first_19(self, builder: StringBuilder, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        require_special_separator = self.require_hundred_special_separator(isCardinal, hasHigherDigit)

        # German cardinal numerals have "eins" for one, but for any 1-containing number it is "ein", not "eins"
        if value == 1 and self.is_german and isCardinal and not hasLowerDigit:
            word = "eins"
        else:
            word = self.get_numeral_first_19(value, isCardinal)

        self.append_word(builder, word, True, self.separator_tens_ones if require_special_separator else self.separator)

    def append_hundred_other(self, builder: StringBuilder, tens: int, value: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        require_special_separator = self.require_hundred_special_separator(isCardinal, hasHigherDigit)

        # German ordinals have Separator between Tens and Ones too.
        separator = self.separator_tens_ones if (isCardinal or self.is_german) else self.separator
        if not self.is_german:
            word = self.get_numeral_ten(tens, isCardinal) + separator + self.get_numeral_first_19(value, isCardinal)
        else:
            word = self.get_numeral_first_19(value, True) + separator + self.get_numeral_ten(tens, isCardinal)

        self.append_word(builder, word, True, self.separator_hundreds_tens if require_special_separator else self.separator)

    def append_hundred_ten(self, builder: StringBuilder, tens: int, hundreds: int, isCardinal: bool, hasHigherDigit: bool, hasLowerDigit: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        self.append_word(builder, self.get_numeral_ten(tens, isCardinal), True)

    def append_hundreds(self, builder: StringBuilder, hundreds: int, isCardinal: bool, isNonZeroHundreds: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:
        raise NotImplementedError

    def append_thousands_ordinal_suffix(self, builder: StringBuilder) -> None:
        builder.append(self.thousands_ordinal_suffix)

    @overload
    def append_word(self, builder: StringBuilder, word: str, useSeparator: bool, /) -> None: ...
    @overload
    def append_word(builder: StringBuilder, word: str, useSeparator: bool, separator: str, /) -> None: ...
    def append_word(self, builder: StringBuilder, word: str, useSeparator: bool, separator: str = ..., /) -> None:
        if not isinstance(self, EuropeanTextualNumberProvider):
            # Static overload: the builder arrives as self, and the separator as useSeparator.
            builder, word, useSeparator, separator = self, builder, word, useSeparator
        elif separator is ...:
            separator = self.separator
        if useSeparator and builder.length != 0:
            builder.append(separator)
        builder.append(word)

    @property
    def cardinal_first_19(self) -> list[str]:
        raise NotImplementedError

    @property
    def cardinal_tens(self) -> list[str]:
        raise NotImplementedError

    def get_big_numeral(self, thousandIndex: int, isCardinal: bool, thousand: int, thousands: list[int]) -> str:
        raise NotImplementedError

    def get_number_prefix(self, value: int, isCardinal: bool) -> str:
        return ""

    def get_number_suffix(self, value: int, isCardinal: bool) -> str:
        return ""

    def get_numeral_first_19(self, n: int, isCardinal: bool) -> str:
        index = n - 1
        numerals = self.cardinal_first_19 if isCardinal else self.ordinal_first_19
        if not (0 <= index < len(numerals)):
            raise IndexError("Index was outside the bounds of the array.")
        return numerals[index]

    def get_numeral_ten(self, tens: int, isCardinal: bool) -> str:
        index = tens - 2
        numerals = self.cardinal_tens if isCardinal else self.ordinal_tens
        if not (0 <= index < len(numerals)):
            raise IndexError("Index was outside the bounds of the array.")
        return numerals[index]

    @property
    def include_one_in_big_numbers(self) -> bool:
        raise NotImplementedError

    def include_thousands_word(self, value: int) -> bool:
        return True

    @property
    def is_first_letter_always_uppercase(self) -> bool:
        return False

    @property
    def is_german(self) -> bool:
        return False

    @staticmethod
    def is_last_non_zero_thousand(thousands: list[int], thousandIndex: int) -> bool:
        for i in range(thousandIndex):
            if not (0 <= i < len(thousands)):
                raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')")
            if thousands[i] != 0:
                return False
        return True

    def merge_ordinal_thousands(self, thousand: int) -> bool:
        return False

    @property
    def ordinal_first_19(self) -> list[str]:
        raise NotImplementedError

    @property
    def ordinal_tens(self) -> list[str]:
        raise NotImplementedError

    def require_hundred_special_separator(self, isCardinal: bool, hasHigherDigit: bool) -> bool:
        # in German there are no separators between digits (exept in below 99)
        return hasHigherDigit and isCardinal and not self.is_german

    @property
    def separator(self) -> str:
        return " "

    @property
    def separator_hundreds_tens(self) -> str:
        return " "

    @property
    def separator_tens_ones(self) -> str:
        return "-"

    @property
    def thousands_ordinal_suffix(self) -> str:
        raise NotImplementedError

    def use_thousand_separator(self, isCardinal: bool, thousand: int, thousands: list[int], thousandIndex: int) -> bool:
        return isCardinal or not self.merge_ordinal_thousands(thousand)

    def zero(self, isCardinal: bool) -> str:
        raise NotImplementedError