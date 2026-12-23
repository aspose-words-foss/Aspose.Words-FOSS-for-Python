from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import DateTimeFormatInfo
    from dotnet.globalization import NumberFormatInfo
    from dotnet.globalization import NumberParsing
    from dotnet.globalization import NumberStyles
    from aspose.foundation.common.formatterpal_partial_part_4 import get_current_date_time_format_info
    from aspose.foundation.base import stringutil
else:
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    DateTimeFormatInfo = _lazy_import(globals(), 'DateTimeFormatInfo', 'dotnet.globalization', 'DateTimeFormatInfo')
    NumberFormatInfo = _lazy_import(globals(), 'NumberFormatInfo', 'dotnet.globalization', 'NumberFormatInfo')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    NumberStyles = _lazy_import(globals(), 'NumberStyles', 'dotnet.globalization', 'NumberStyles')
    get_current_date_time_format_info = _lazy_import(globals(), 'get_current_date_time_format_info', 'aspose.foundation.common.formatterpal_partial_part_4', 'get_current_date_time_format_info')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')

# formatterpal_mod imports this module, so it is imported inside the functions that use it.


def ensure_current_date_time_format_info_clone() -> None:
    from aspose.foundation.common import formatterpal
    if getattr(formatterpal.__current_date_time_format_info_clone, "value", None) is None:
        formatterpal.__current_date_time_format_info_clone.value = DateTimeFormatInfo.current_info.clone()


def get_certain_date_time_format_info(culture: CultureInfo) -> DateTimeFormatInfo:
    return culture.date_time_format if culture is not None else get_current_date_time_format_info()


def get_currency_symbol_current() -> str:
    return NumberFormatInfo.current_info.currency_symbol


def get_current_native_long_time_pattern() -> str:
    return get_long_time_pattern_for_culture(None)


def get_current_native_short_date_pattern() -> str:
    return get_short_date_pattern_for_culture(None)


def get_current_time_separator() -> str:
    return get_time_separator_for_culture(None)


def get_decimal_separator_current() -> str:
    separator = NumberFormatInfo.current_info.number_decimal_separator
    return separator[0] if stringutil.has_chars(separator) else '.'


def get_list_separator_current() -> str:
    separator = CultureInfo.current_culture.text_info.list_separator
    return separator[0] if stringutil.has_chars(separator) else ','


def get_long_time_pattern_for_culture(culture: CultureInfo) -> str:
    date_time_format_info = get_certain_date_time_format_info(culture)
    return date_time_format_info.long_time_pattern


def get_number_group_separator_current() -> str:
    separator = NumberFormatInfo.current_info.number_group_separator
    return separator[0] if stringutil.has_chars(separator) else ','


def get_short_date_pattern_current() -> str:
    return get_current_date_time_format_info().short_date_pattern


def get_short_date_pattern_for_culture(culture: CultureInfo) -> str:
    date_time_format_info = get_certain_date_time_format_info(culture)
    return date_time_format_info.short_date_pattern


def get_short_time_pattern_current() -> str:
    don_net_short_time_pattern = get_current_date_time_format_info().short_time_pattern
    dot_net_ampm_pattern = "tt"
    word_ampm_pattern = "am/pm"
    return don_net_short_time_pattern.replace(dot_net_ampm_pattern, word_ampm_pattern)


def get_time_separator_for_culture(culture: CultureInfo) -> str:
    date_time_format_info = get_certain_date_time_format_info(culture)
    return date_time_format_info.time_separator


def is_integer(value: str) -> bool:
    # We need to provide this just because Double.TryParse needs this.
    ok, _result = NumberParsing.try_parse_double(value, NumberStyles.Integer, CultureInfo.invariant_culture)
    return ok


def set_currency_symbol_current(currencySymbol: str) -> None:
    NumberFormatInfo.current_info.currency_symbol = currencySymbol


def set_current_native_long_time_pattern(longTimePattern: str) -> None:
    from aspose.foundation.common import formatterpal
    ensure_current_date_time_format_info_clone()
    clone = getattr(formatterpal.__current_date_time_format_info_clone, "value", None)
    clone.long_time_pattern = longTimePattern


def set_current_native_short_date_pattern(shortDatePattern: str) -> None:
    from aspose.foundation.common import formatterpal
    ensure_current_date_time_format_info_clone()
    clone = getattr(formatterpal.__current_date_time_format_info_clone, "value", None)
    clone.short_date_pattern = shortDatePattern


def set_current_time_separator(timeSeparator: str) -> None:
    from aspose.foundation.common import formatterpal
    ensure_current_date_time_format_info_clone()
    clone = getattr(formatterpal.__current_date_time_format_info_clone, "value", None)
    clone.time_separator = timeSeparator


def set_initial_current_date_time_format_info() -> None:
    from aspose.foundation.common import formatterpal
    formatterpal.__current_date_time_format_info_clone.value = None