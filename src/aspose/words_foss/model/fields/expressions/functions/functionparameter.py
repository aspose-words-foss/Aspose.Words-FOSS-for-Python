from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.expressions.functions.parameterpeculiarities import ParameterPeculiarities
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ParameterPeculiarities = _lazy_import(globals(), 'ParameterPeculiarities', 'aspose.words_foss.model.fields.expressions.functions.parameterpeculiarities', 'ParameterPeculiarities')


def _utf16_units(text: str) -> str:
    """Return text with one str character per UTF-16 code unit, as C# indexes it."""
    data = text.encode("utf-16-le", "surrogatepass")
    return "".join(chr(data[i] | (data[i + 1] << 8)) for i in range(0, len(data), 2))


def _trim(text: str) -> str:
    """C# String.Trim(): drop the white space at both ends."""
    start = 0
    end = len(text)
    while start < end and stringutil.is_white_space(ord(text[start])):
        start += 1
    while end > start and stringutil.is_white_space(ord(text[end - 1])):
        end -= 1
    return text[start:end]


class FunctionParameter:
    __operators: list[str] = ['+', '-', '*', '/', '%', '^', '=', '>', '<']

    def __init__(self, parameterValue: str) -> None:
        self.initialize(parameterValue)

    @property
    def contains_operator(self) -> bool:
        return (self.__peculiarities & ParameterPeculiarities.ContainsOperator) == ParameterPeculiarities.ContainsOperator

    def initialize(self, value: str) -> None:
        self.__peculiarities = ParameterPeculiarities.None_
        self.__length_of_integer_part = 0
        self.__number_of_digits_at_start = 0

        if not stringutil.has_chars(value):
            self.__parameter_value = ""
            return

        value_units = _utf16_units(value)
        if stringutil.is_white_space(ord(value_units[0])):
            self.__peculiarities |= ParameterPeculiarities.SpaceBefore

        if stringutil.is_white_space(ord(value_units[-1])):
            self.__peculiarities |= ParameterPeculiarities.SpaceAfter

        trimmed = _trim(value)
        self.__parameter_value = trimmed
        units = _utf16_units(trimmed)
        if len(units) < 1:
            self.__peculiarities = ParameterPeculiarities.None_
            return

        position = 0
        if units[position] == "-":
            if len(units) < 2:
                self.__peculiarities = ParameterPeculiarities.None_
                return

            self.__peculiarities |= ParameterPeculiarities.Negative
            position += 1

        currency = formatterpal.get_currency_symbol_current()
        currency_units = _utf16_units(currency)
        currency_length = len(currency_units)
        if (
            position + currency_length <= len(units)
            and units[position:position + currency_length] == currency_units
        ):
            position += currency_length
            if position == len(units):
                self.__peculiarities = ParameterPeculiarities.None_
                return

            self.__peculiarities |= ParameterPeculiarities.CurrencyAtStart

        decimal_separator = formatterpal.get_decimal_separator_current()
        first_digit_position = position

        for ch in units:
            if not ch.isdecimal():
                break

            self.__number_of_digits_at_start += 1

        if any(ch in self.__operators for ch in units[position:]):
            self.__peculiarities |= ParameterPeculiarities.ContainsOperator
            return

        while position < len(units):
            if not units[position].isdecimal():
                if not self.is_fractional and units[position] == decimal_separator:
                    self.__peculiarities |= ParameterPeculiarities.Fractional
                    self.__length_of_integer_part = position - first_digit_position
                    # check for cases: "$.", ".€" - when parameter contains no digit.
                    if self.__length_of_integer_part == 0 and (
                        position == len(units) - 1 or not units[position + 1].isdecimal()
                    ):
                        self.__peculiarities = ParameterPeculiarities.None_
                        return
                else:
                    break

            position += 1

        if not self.is_fractional:
            self.__length_of_integer_part = position - first_digit_position

        if position < len(units):
            if (
                not self.is_currency_at_start
                and len(units) - position == currency_length
                and units[position:] == currency_units
            ):
                self.__peculiarities |= ParameterPeculiarities.CurrencyAtEnd
            else:
                self.__peculiarities = ParameterPeculiarities.None_
                self.__length_of_integer_part = 0
                return

        self.__peculiarities |= ParameterPeculiarities.Number

    @property
    def is_currency_at_end(self) -> bool:
        return (self.__peculiarities & ParameterPeculiarities.CurrencyAtEnd) == ParameterPeculiarities.CurrencyAtEnd

    @property
    def is_currency_at_start(self) -> bool:
        return (self.__peculiarities & ParameterPeculiarities.CurrencyAtStart) == ParameterPeculiarities.CurrencyAtStart

    @property
    def is_fractional(self) -> bool:
        return (self.__peculiarities & ParameterPeculiarities.Fractional) == ParameterPeculiarities.Fractional

    @property
    def is_negative(self) -> bool:
        return (self.__peculiarities & ParameterPeculiarities.Negative) == ParameterPeculiarities.Negative

    @property
    def is_number(self) -> bool:
        return (self.__peculiarities & ParameterPeculiarities.Number) == ParameterPeculiarities.Number

    @property
    def is_space_after(self) -> bool:
        return (self.__peculiarities & ParameterPeculiarities.SpaceAfter) == ParameterPeculiarities.SpaceAfter

    @property
    def is_space_before(self) -> bool:
        return (self.__peculiarities & ParameterPeculiarities.SpaceBefore) == ParameterPeculiarities.SpaceBefore

    @property
    def length_of_integer_part(self) -> int:
        return self.__length_of_integer_part

    @length_of_integer_part.setter
    def length_of_integer_part(self, value: int) -> None:
        self.__length_of_integer_part = value

    @property
    def number_of_digits_at_start(self) -> int:
        return self.__number_of_digits_at_start

    @number_of_digits_at_start.setter
    def number_of_digits_at_start(self, value: int) -> None:
        self.__number_of_digits_at_start = value

    @property
    def parameter_value(self) -> str:
        return self.__parameter_value

    @parameter_value.setter
    def parameter_value(self, value: str) -> None:
        self.__parameter_value = value

    @property
    def peculiarities(self) -> ParameterPeculiarities:
        return self.__peculiarities

    @peculiarities.setter
    def peculiarities(self, value: ParameterPeculiarities) -> None:
        self.__peculiarities = value