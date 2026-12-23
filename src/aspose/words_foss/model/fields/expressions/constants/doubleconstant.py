from __future__ import annotations

import math
import unicodedata
from typing import overload

from aspose.words_foss.model.fields.expressions.constants.constant import Constant
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator import numberformattingoptionsutil
    from aspose.words_foss.model.fields.expressions.constants.constantcollection import ConstantCollection
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.format.fieldformattingresult import FieldFormattingResult
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
    from aspose.words_foss.model.fields.fieldcode.strings.richstringbehaviour import RichStringBehaviour
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    numberformattingoptionsutil = _lazy_import(globals(), 'numberformattingoptionsutil', 'aspose.foundation.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator', 'numberformattingoptionsutil')
    ConstantCollection = _lazy_import(globals(), 'ConstantCollection', 'aspose.words_foss.model.fields.expressions.constants.constantcollection', 'ConstantCollection')
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')
    FieldFormattingResult = _lazy_import(globals(), 'FieldFormattingResult', 'aspose.words_foss.model.fields.format.fieldformattingresult', 'FieldFormattingResult')
    RichString = _lazy_import(globals(), 'RichString', 'aspose.words_foss.model.fields.fieldcode.strings.richstring', 'RichString')
    RichStringBehaviour = _lazy_import(globals(), 'RichStringBehaviour', 'aspose.words_foss.model.fields.fieldcode.strings.richstringbehaviour', 'RichStringBehaviour')


def _units(text: str) -> str:
    # One character per UTF-16 code unit, so len() and find() count as C# does.
    data = text.encode("utf-16-le", "surrogatepass")
    return "".join(chr(data[i] | (data[i + 1] << 8)) for i in range(0, len(data), 2))


def _length(text: str) -> int:
    return len(_units(text))


def _index_of(text: str, sub: str) -> int:
    return _units(text).find(_units(sub))


def _is_white_space(ch: str) -> bool:
    # .NET char.IsWhiteSpace: separators (Zs, Zl, Zp) and U+0009-U+000D, U+0085.
    if ch in ("\t", "\n", "\x0b", "\x0c", "\r", "\x85"):
        return True
    return unicodedata.category(ch) in ("Zs", "Zl", "Zp")


class DoubleConstant(Constant):
    __currencies: list[str] = ["$", "€", "¥", "£", "CHF", "C$", "kr", "HK$", "р", "₽"]

    @overload
    def __init__(self, value: float, /) -> None: ...
    @overload
    def __init__(self, value: float, isCurrency: bool, isUseGroupSeparator: bool, numberOfDigitsAfterDecimalPoint: int, hasEndNonDigits: bool, /) -> None: ...
    def __init__(self, value: float, isCurrency: bool = ..., isUseGroupSeparator: bool = ..., numberOfDigitsAfterDecimalPoint: int = ..., hasEndNonDigits: bool = ..., /) -> None:
        super().__init__()
        self.__value: float = value
        self.__is_currency: bool = False
        self.__is_uses_group_separator: bool = False
        self.__is_uses_negative_parentheses: bool = False
        self.__has_end_non_digits: bool = False
        self.__number_of_digits_after_decimal_point: int = 0
        if isCurrency is ...:
            units = _units(formatterpal.double_to_str(value))
            index = units.find(".")
            self.__number_of_digits_after_decimal_point = len(units) - index - 1 if index != -1 else 0
        else:
            self.__is_currency = isCurrency
            self.__is_uses_group_separator = isUseGroupSeparator
            self.__number_of_digits_after_decimal_point = numberOfDigitsAfterDecimalPoint
            self.__has_end_non_digits = hasEndNonDigits

    @staticmethod
    def check_has_end_non_digits(input: str) -> bool:
        for ch in reversed(_units(input)):
            if ch.isdecimal():
                return False
            if not _is_white_space(ch) and ch != "%":
                return True
        return False

    @property
    def constant_type(self) -> ConstantType:
        return ConstantType.Double

    @overload
    @staticmethod
    def create_from(source: Constant, value: float, /) -> DoubleConstant: ...
    @overload
    @staticmethod
    def create_from(source: Constant, value: float, numberOfDigitsAfterDecimalPoint: int, /) -> DoubleConstant: ...
    @overload
    @staticmethod
    def create_from(source1: Constant, source2: Constant, value: float, /) -> DoubleConstant: ...
    @overload
    @staticmethod
    def create_from(source1: Constant, source2: Constant, value: float, numberOfDigitsAfterDecimalPoint: int, /) -> DoubleConstant: ...
    @overload
    @staticmethod
    def create_from(sources: ConstantCollection, value: float, /) -> DoubleConstant: ...
    @overload
    @staticmethod
    def create_from(sources: ConstantCollection, value: float, numberOfDigitsAfterDecimalPoint: int, /) -> DoubleConstant: ...
    @staticmethod
    def create_from(source: Constant | ConstantCollection, value: float | Constant, numberOfDigitsAfterDecimalPoint: int | float = ..., numberOfDigitsAfterDecimalPoint_4: int = ..., /) -> DoubleConstant:
        if isinstance(source, ConstantCollection):
            sources = source
            number_value = value
            digits = numberOfDigitsAfterDecimalPoint
        else:
            sources = ConstantCollection()
            sources.add(source)
            if isinstance(value, Constant):
                sources.add(value)
                number_value = numberOfDigitsAfterDecimalPoint
                digits = numberOfDigitsAfterDecimalPoint_4
            else:
                number_value = value
                digits = numberOfDigitsAfterDecimalPoint
        if digits is ...:
            return DoubleConstant.create_from_internal(sources, number_value)
        return DoubleConstant.create_from_internal(sources, number_value, digits)

    @overload
    @staticmethod
    def create_from_internal(sources: ConstantCollection, value: float, /) -> DoubleConstant: ...
    @overload
    @staticmethod
    def create_from_internal(sources: ConstantCollection, value: float, numberOfDigitsAfterDecimalPoint: int, /) -> DoubleConstant: ...
    @staticmethod
    def create_from_internal(sources: ConstantCollection, value: float, numberOfDigitsAfterDecimalPoint: int = ..., /) -> DoubleConstant:
        digits = -1 if numberOfDigitsAfterDecimalPoint is ... else numberOfDigitsAfterDecimalPoint
        constant = DoubleConstant(value)
        if digits > -1:
            constant.number_of_digits_after_decimal_point = digits
        for source in sources:
            constant.try_copy_style_from(source)
        return constant

    @staticmethod
    def get_number_of_digits_after_decimal_point(s: str) -> int:
        units = _units(s)
        decimal_point_position = units.find(_units(formatterpal.get_decimal_separator_current()))
        if decimal_point_position == -1:
            return 0
        return len(units) - decimal_point_position - 1

    @property
    def has_end_non_digits(self) -> bool:
        return self.__has_end_non_digits

    @property
    def is_currency(self) -> bool:
        return self.__is_currency

    @is_currency.setter
    def is_currency(self, value: bool) -> None:
        self.__is_currency = value

    @property
    def is_uses_group_separator(self) -> bool:
        return self.__is_uses_group_separator

    @is_uses_group_separator.setter
    def is_uses_group_separator(self, value: bool) -> None:
        self.__is_uses_group_separator = value

    @property
    def is_uses_negative_parentheses(self) -> bool:
        return self.__is_uses_negative_parentheses

    @is_uses_negative_parentheses.setter
    def is_uses_negative_parentheses(self, value: bool) -> None:
        self.__is_uses_negative_parentheses = value

    @staticmethod
    def is_valid_group_separators(value: str) -> bool:
        group_size = formatterpal.get_number_group_size_current()
        if group_size == 0:
            return True

        group_separator = _units(formatterpal.get_number_group_separator_current())
        decimal_separator = _units(formatterpal.get_decimal_separator_current())

        units = _units(value)
        last_group_separator_index = units.find(group_separator)
        if last_group_separator_index == -1:
            return True

        while True:
            current_group_separator_index = units.find(group_separator, last_group_separator_index + 1)
            if current_group_separator_index == -1:
                break
            if current_group_separator_index - last_group_separator_index != group_size + 1:
                return False
            last_group_separator_index = current_group_separator_index

        decimal_separator_index = units.find(decimal_separator)
        if decimal_separator_index == -1:
            return True

        if decimal_separator_index < last_group_separator_index:
            return False

        if decimal_separator_index - last_group_separator_index != group_size + 1:
            return False

        return True

    @property
    def number_of_digits_after_decimal_point(self) -> int:
        return self.__number_of_digits_after_decimal_point

    @number_of_digits_after_decimal_point.setter
    def number_of_digits_after_decimal_point(self, value: int) -> None:
        self.__number_of_digits_after_decimal_point = value

    @staticmethod
    def remove_currency_symbol(s: str) -> tuple[str, bool]:
        # WORDSNET-3679 For "fr-CH" culture might be set either of the two currency symbols - "SFr." or (optional) "fr.".
        # WORDSNET-17864 For "fr-CH" culture the currency symbol is "CHF" in .NET 4.0 and above.
        s = formatterpal.normalize_currency_symbols(s)

        # Remove currency symbol of current culture
        current_currency_symbol = formatterpal.get_currency_symbol_current()
        after_replace = stringutil.remove_substring(s, current_currency_symbol)
        if after_replace != s:
            return after_replace, True

        # Remove currency symbols of known cultures
        for currency in DoubleConstant.__currencies:
            after_replace = stringutil.remove_substring(s, currency)
            if after_replace != s:
                return after_replace, False

        return s, False

    def try_convert_to_double(self) -> tuple[bool, float]:
        return True, self.__value

    def try_copy_style_from(self, source: Constant) -> None:
        if source.constant_type != ConstantType.Double:
            return

        source_constant = source

        if source_constant.is_currency:
            self.is_currency = True

        if source_constant.is_uses_group_separator:
            self.is_uses_group_separator = True

        if source_constant.is_uses_negative_parentheses:
            self.is_uses_negative_parentheses = True

    @overload
    @staticmethod
    def try_format_number(value: float, format: RichString, field: Field, /) -> FieldFormattingResult: ...
    @overload
    @staticmethod
    def try_format_number(self, format: RichString, field: Field, /) -> FieldFormattingResult: ...
    # One def serves both C# overloads, so it is not a staticmethod: called on an
    # instance, `value` is the instance and `format`, `field` follow it; called as
    # DoubleConstant.try_format_number(number, format, field), `value` is the number.
    def try_format_number(value: float | RichString, format: RichString | Field, field: Field = ..., /) -> FieldFormattingResult:
        if isinstance(value, DoubleConstant):
            return DoubleConstant.try_format_number(value.__value, format, field)


        field_options = field.fetch_document().field_options
        options = field_options.get_number_formatting_options()
        result_formatter = field_options.result_formatter

        if result_formatter is not None:
            plain_text_result = result_formatter.format_numeric(value, format.to_system_string())
            if plain_text_result is not None:
                return FieldFormattingResult(RichString.create_from_string(plain_text_result), False)

        rich_result = formatterpal.number_to_str_ms_word(value, format, options, RichStringBehaviour.Instance)

        legacy_number_format = numberformattingoptionsutil.has_legacy_number_format(options)
        return FieldFormattingResult(rich_result, not legacy_number_format)

    @staticmethod
    def try_parse(s: str) -> DoubleConstant:
        if not stringutil.has_chars(s):
            return None

        is_sign_presence = False
        if _length(s) > 1 and s[0] == "-":
            s = s[1:]
            is_sign_presence = True

        has_number_group_separator = _index_of(s, formatterpal.get_number_group_separator_current()) != -1

        s, is_currency = DoubleConstant.remove_currency_symbol(s)

        percent_position = _index_of(s, "%")
        is_percentage = percent_position != -1
        multiplier = 0.01 if is_percentage else 1.0

        has_end_non_digits = DoubleConstant.check_has_end_non_digits(s)
        s = stringutil.trim_end_non_digits(s)

        if is_percentage and _length(s) != percent_position:
            return None

        number_of_digits_after_decimal_point = DoubleConstant.get_number_of_digits_after_decimal_point(s)
        if is_percentage:
            number_of_digits_after_decimal_point += 2

        if not DoubleConstant.is_valid_group_separators(s):
            return None

        value = formatterpal.try_parse_currency_current(s)

        # WORDSNET-5321 The numeric string can be in exponential notation. Need to check this out.
        if math.isnan(value):
            value = formatterpal.try_parse_double_current(s)

        is_negative = is_sign_presence
        if not math.isnan(value):
            return DoubleConstant(
                multiplier * (-value if is_negative else value),
                is_currency,
                has_number_group_separator,
                number_of_digits_after_decimal_point,
                has_end_non_digits,
            )

        return None

    @property
    def value_boolean(self) -> bool:
        return self.__value != 0.0

    @property
    def value_double(self) -> float:
        return self.__value

    @property
    def value_string(self) -> str:
        return formatterpal.number_to_str_ms_word_with_no_format(
            self.__value,
            self.__is_currency,
            self.__is_uses_group_separator,
            self.__number_of_digits_after_decimal_point,
            self.__is_uses_negative_parentheses,
        )