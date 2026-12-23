from __future__ import annotations
import datetime
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import DateTimeFormatInfo
    from dotnet.globalization import NumberFormatInfo
    from dotnet.globalization import NumberFormatting
    from aspose.foundation.common.formatterpal_partial_part_3 import ensure_digit_placeholder_before_group_separator
    from aspose.foundation.common.formatterpal_partial_part_3 import remove_zero_sign
    from aspose.foundation.common.strings.istring import IString
    from aspose.foundation.common.strings.istringbehaviour import IStringBehaviour
    from aspose.foundation.base.numberformatter import NumberFormatter
    from aspose.foundation.base.numberformattingoptions import NumberFormattingOptions
    from aspose.foundation.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator.numberformattingoptionsutil import has_format_is_in_invariant_culture
    from aspose.foundation.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator.numberformattingoptionsutil import has_is_multiply_percent
    from aspose.foundation.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator.numberformattingoptionsutil import has_legacy_number_format
    from aspose.foundation.common.strings.systemstringadapter import SystemStringAdapter
    from aspose.foundation.common.strings.systemstringbehaviour import SystemStringBehaviour
else:
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    DateTimeFormatInfo = _lazy_import(globals(), 'DateTimeFormatInfo', 'dotnet.globalization', 'DateTimeFormatInfo')
    NumberFormatInfo = _lazy_import(globals(), 'NumberFormatInfo', 'dotnet.globalization', 'NumberFormatInfo')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    ensure_digit_placeholder_before_group_separator = _lazy_import(globals(), 'ensure_digit_placeholder_before_group_separator', 'aspose.foundation.common.formatterpal_partial_part_3', 'ensure_digit_placeholder_before_group_separator')
    remove_zero_sign = _lazy_import(globals(), 'remove_zero_sign', 'aspose.foundation.common.formatterpal_partial_part_3', 'remove_zero_sign')
    NumberFormatter = _lazy_import(globals(), 'NumberFormatter', 'aspose.foundation.base.numberformatter', 'NumberFormatter')
    has_format_is_in_invariant_culture = _lazy_import(globals(), 'has_format_is_in_invariant_culture', 'aspose.foundation.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator.numberformattingoptionsutil', 'has_format_is_in_invariant_culture')
    has_is_multiply_percent = _lazy_import(globals(), 'has_is_multiply_percent', 'aspose.foundation.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator.numberformattingoptionsutil', 'has_is_multiply_percent')
    has_legacy_number_format = _lazy_import(globals(), 'has_legacy_number_format', 'aspose.foundation.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator.numberformattingoptionsutil', 'has_legacy_number_format')
    SystemStringAdapter = _lazy_import(globals(), 'SystemStringAdapter', 'aspose.foundation.common.strings.systemstringadapter', 'SystemStringAdapter')
    SystemStringBehaviour = _lazy_import(globals(), 'SystemStringBehaviour', 'aspose.foundation.common.strings.systemstringbehaviour', 'SystemStringBehaviour')


def get_current_date_time_format_info() -> DateTimeFormatInfo:
    from aspose.foundation.common import formatterpal

    clone = getattr(formatterpal.__current_date_time_format_info_clone, "value", None)
    if clone is not None:
        return clone
    return DateTimeFormatInfo.current_info


def localized_format_to_invariant_format(format: IString, stringBehaviour: IStringBehaviour) -> IString:
    current_info = NumberFormatInfo.current_info
    builder = stringBehaviour.create_builder()
    i = 0

    while i < format.length:
        c = format[i]
        if region_matches(format, i, current_info.number_decimal_separator):
            builder.append('.', c)
            i += len(current_info.number_decimal_separator.encode("utf-16-le", "surrogatepass")) // 2
        elif region_matches(format, i, current_info.number_group_separator):
            builder.append(',', c)
            i += len(current_info.number_group_separator.encode("utf-16-le", "surrogatepass")) // 2
        elif region_matches(format, i, current_info.percent_symbol):
            builder.append('%', c)
            i += len(current_info.percent_symbol.encode("utf-16-le", "surrogatepass")) // 2
        elif region_matches(format, i, current_info.per_mille_symbol):
            builder.append('\u2030', c)
            i += len(current_info.per_mille_symbol.encode("utf-16-le", "surrogatepass")) // 2
        else:
            if c.to_system_char() in ('.', ',', '\\'):
                builder.append('\\', c)
            builder.append(c)
            i += 1

    # WORDSJAVA-488: a ' is a group separator only when the pattern has unmatched quotes.
    num_of_quotes = 0
    for j in range(builder.length):
        if builder[j].to_system_char() == "'" and (j == 0 or builder[j - 1].to_system_char() != '\\'):
            num_of_quotes += 1
    if num_of_quotes % 2 == 1:
        builder.replace("#'##", "#,##")

    return builder.to_i_string()


@overload
def number_to_str_ms_word(value: float, format: str, options: NumberFormattingOptions, /) -> str: ...
@overload
def number_to_str_ms_word(value: float, format: IString, options: NumberFormattingOptions, stringBehaviour: IStringBehaviour, /) -> IString: ...
def number_to_str_ms_word(value: float, format: str | IString, options: NumberFormattingOptions, stringBehaviour: IStringBehaviour = ..., /) -> str | IString:
    if stringBehaviour is ...:
        result = number_to_str_ms_word(value, SystemStringAdapter.create(format), options, SystemStringBehaviour.Instance)
        return result.to_system_string()
    if has_format_is_in_invariant_culture(options):
        invariant_format = format.replace("\\", "\\\\")
    else:
        invariant_format = localized_format_to_invariant_format(format, stringBehaviour)
    return number_to_str_ms_word_core(value, invariant_format, options, stringBehaviour)


def number_to_str_ms_word_core(value: float, format: IString, options: NumberFormattingOptions, stringBehaviour: IStringBehaviour) -> IString:
    # In .NET a % multiplies the number by 100. Word does so for form fields only, so % is written '%'
    # unless the options ask for the multiplication.
    if not has_is_multiply_percent(options):
        is_percent_format = format.index_of("%") >= 0 and format.index_of("'%'") < 0
        if is_percent_format:
            format = format.replace("%", "'%'")

    if has_legacy_number_format(options):
        legacy_format = ensure_digit_placeholder_before_group_separator(value, format.to_system_string())
        legacy_result = remove_zero_sign(NumberFormatting.double(value, legacy_format, CultureInfo.current_culture))
        return stringBehaviour.create_builder().append(legacy_result, None).to_i_string()

    return NumberFormatter.number_to_string(format, value, CultureInfo.current_culture, options, stringBehaviour)


def region_matches(a: IString, indexA: int, b: str) -> bool:
    # string.CompareOrdinal over UTF-16 units: true when b occurs in a at indexA.
    text = a.to_system_string().encode("utf-16-le", "surrogatepass")
    part = b.encode("utf-16-le", "surrogatepass")
    return text[2 * indexA:2 * indexA + len(part)] == part


@overload
def try_parse_date_time_current(s: str, /) -> datetime.datetime: ...
@overload
def try_parse_date_time_current(s: str, isRoundtripKind: bool, /) -> datetime.datetime: ...
def try_parse_date_time_current(s: str, isRoundtripKind: bool = ..., /) -> datetime.datetime:
    from aspose.foundation.common import formatterpal

    if isRoundtripKind is ...:
        isRoundtripKind = False
    return formatterpal.try_parse_date_time(s, get_current_date_time_format_info(), isRoundtripKind)


@overload
def try_parse_date_time_invariant(s: str, /) -> datetime.datetime: ...
@overload
def try_parse_date_time_invariant(s: str, isRoundtripKind: bool, /) -> datetime.datetime: ...
@overload
def try_parse_date_time_invariant(s: str, isRoundtripKind: bool, useMsWordTwoDigitYearMax: bool, /) -> datetime.datetime: ...
def try_parse_date_time_invariant(s: str, isRoundtripKind: bool = ..., useMsWordTwoDigitYearMax: bool = ..., /) -> datetime.datetime:
    from aspose.foundation.common import formatterpal

    if isRoundtripKind is ...:
        isRoundtripKind = False
        useMsWordTwoDigitYearMax = True
    elif useMsWordTwoDigitYearMax is ...:
        useMsWordTwoDigitYearMax = False

    current_date_time_format = get_current_date_time_format_info()
    if useMsWordTwoDigitYearMax:
        formats = [
            formatterpal.apply_ms_word_two_digit_year_max(current_date_time_format),
            formatterpal.__en_us_date_time_format_ms_word_two_digit_year_max,
            formatterpal.__en_nz_date_time_format_ms_word_two_digit_year_max,
        ]
    else:
        formats = [
            current_date_time_format,
            formatterpal.__en_us_date_time_format,
            formatterpal.__en_nz_date_time_format,
        ]
    # WORDSNET-4632: MS Word parses a date with various formats, not only the current culture's.
    for date_time_format in formats:
        result = formatterpal.try_parse_date_time(s, date_time_format, isRoundtripKind)
        if result != datetime.datetime.min:
            return result
    return datetime.datetime.min