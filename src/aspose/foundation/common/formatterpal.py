from aspose.foundation.common.formatterpal_partial_part_1 import get_number_group_size_current, is_positive_integer_or_zero, long_to_xml, parse_double, parse_double_float_precision, parse_hex, parse_hex_64, parse_int, parse_int_64, parse_nullable_int, try_parse_currency_current, try_parse_date_time_offset, try_parse_double_current, try_parse_double_invariant, try_parse_float_invariant, try_parse_hex, try_parse_int, try_parse_int_portion, try_parse_long, u_int_to_xml, xml_to_int, xml_to_int_as_unsigned, xml_to_long, xml_to_short_int, xml_to_u_int
from aspose.foundation.common.formatterpal_partial_part_2 import bool_to_true_false_lower, double_to_str, double_to_str_11_hashes_e_zero, double_to_str_current_culture, double_to_str_roundtrip, int_64_to_str_x, int_64_to_str_x_8, int_to_str, int_to_str_current_culture, int_to_str_d_10, int_to_str_d_2, int_to_str_d_3, int_to_str_d_4, int_to_str_d_5, int_to_str_no_zero, int_to_str_x, int_to_str_x_2, int_to_str_x_2_lower, int_to_str_x_4, int_to_str_x_6, int_to_str_x_8, int_to_str_x_lower, int_to_xml, is_bool_true_false, parse_bool_true_false
from aspose.foundation.common.formatterpal_partial_part_3 import double_to_exponential, double_to_str_2_decimals, double_to_str_9_decimals, double_to_str_n_decimals, ensure_digit_placeholder_before_group_separator, float_as_double_to_str_8_decimals, float_as_double_to_str_9_decimals, float_as_double_to_str_n_decimals, float_to_str, float_to_str_8_decimals, float_to_str_9_decimals, float_to_str_n_decimals, number_to_str_ms_word_with_no_format, remove_zero_sign, try_parse_u_int
from aspose.foundation.common.formatterpal_partial_part_4 import get_current_date_time_format_info, localized_format_to_invariant_format, number_to_str_ms_word, number_to_str_ms_word_core, region_matches, try_parse_date_time_current, try_parse_date_time_invariant
from aspose.foundation.common.formatterpal_partial_part_5 import ensure_current_date_time_format_info_clone, get_certain_date_time_format_info, get_currency_symbol_current, get_current_native_long_time_pattern, get_current_native_short_date_pattern, get_current_time_separator, get_decimal_separator_current, get_list_separator_current, get_long_time_pattern_for_culture, get_number_group_separator_current, get_short_date_pattern_current, get_short_date_pattern_for_culture, get_short_time_pattern_current, get_time_separator_for_culture, is_integer, set_currency_symbol_current, set_current_native_long_time_pattern, set_current_native_short_date_pattern, set_current_time_separator, set_initial_current_date_time_format_info
import datetime
import re
import threading
from typing import overload

from aspose.foundation.common import formatterpal_partial_part_1
from aspose.foundation.common import formatterpal_partial_part_2
from aspose.foundation.common import formatterpal_partial_part_3
from aspose.foundation.common import formatterpal_partial_part_4
from aspose.foundation.common import formatterpal_partial_part_5
from aspose.foundation.common import systempal
from dotnet.globalization import (
    CultureInfo,
    DateTimeFormatInfo,
    DateTimeFormatting,
    DateTimeParse,
    DateTimeStyles,
    IFormatProvider,
)

__date_time_rfc_2822_format = "ddd, d MMM yyyy HH':'mm':'ss zzzz"
__current_date_time_format_info_clone = threading.local()
__french_swiss_culture = "fr-CH"
__fr_ch_currency = "CHF"
__old_main_fr_ch_currency = "SFr."
__old_optional_fr_ch_currency = "fr."
__xml_date_time_formats = [
    'yyyy-MM-ddTHH:mm:ss.FFFFFFFzzz', 'yyyy-MM-ddTHH:mm:ss.FFFFFFFK', 'yyyy-MM-ddTHH:mm:ss.FFFFFFF',
    'yyyy-MM-ddTHH:mm:ss', 'yyyy-MM-ddTHH:mm:ss%K', 'yyyy-MM-dd',
]
__xml_date_time_exact = re.compile(r"\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2}:\d{2}(?:\.\d{1,7})?(?:Z|[+-]\d{2}:\d{2})?)?\Z")
__formats = [
    '0.', '0.#', '0.##', '0.###', '0.####', '0.#####', '0.######', '0.#######', '0.########',
    '0.#########',
]
__ms_word_two_digit_year_max = 2029


def apply_ms_word_two_digit_year_max(dateTimeFormatInfo: DateTimeFormatInfo) -> DateTimeFormatInfo:
    result = dateTimeFormatInfo.clone()
    result.calendar.two_digit_year_max = __ms_word_two_digit_year_max
    return result


__en_us_date_time_format = systempal.get_culture("en-US").date_time_format
__en_nz_date_time_format = systempal.get_culture("en-NZ").date_time_format
__en_us_date_time_format_ms_word_two_digit_year_max = apply_ms_word_two_digit_year_max(
    __en_us_date_time_format
)
__en_nz_date_time_format_ms_word_two_digit_year_max = apply_ms_word_two_digit_year_max(
    __en_nz_date_time_format
)


def date_time_to_str_pdf_explicit_timezone(value: datetime.datetime) -> str:
    result = DateTimeFormatting.format(value, "yyyyMMddHHmmss", CultureInfo.invariant_culture)

    # PDF uses special format for timezone designator.
    # For example +03'30'
    tzd = DateTimeFormatting.format(value, "zzz", CultureInfo.invariant_culture).replace(":", "'") + "'"

    return result + tzd


def date_time_to_str_rfc_2822(value: datetime.datetime) -> str:
    date_time = DateTimeFormatting.format(value, __date_time_rfc_2822_format, DateTimeFormatInfo.invariant_info)
    # "Sun, 13 Feb 2011 14:03:04 +13:00" removes ":" in the timezone offset.
    index = date_time.rfind(":")
    date_time = date_time[:index] + date_time[index + 1:]
    return date_time


def date_time_to_str_yyyy_m_mdd_h_hmmss_z(value: datetime.datetime) -> str:
    return DateTimeFormatting.format(value, "yyyyMMddHHmmssZ", CultureInfo.invariant_culture)


def date_time_to_xml_explicit_timezone(value: datetime.datetime) -> str:
    return DateTimeFormatting.format(value, "yyyy-MM-ddTHH:mm:sszzz", CultureInfo.invariant_culture)


def date_time_to_xml_no_timezone(value: datetime.datetime) -> str:
    return DateTimeFormatting.format(value, "yyyy-MM-ddTHH:mm:ss", CultureInfo.invariant_culture)


def date_time_to_xml_utc(value: datetime.datetime) -> str:
    return DateTimeFormatting.format(value, "yyyy-MM-ddTHH:mm:ssZ", CultureInfo.invariant_culture)


@overload
def normalize_currency_symbols(money: str, /) -> str: ...
@overload
def normalize_currency_symbols(money: str, oldCurrencySymbol: str, /) -> str: ...
def normalize_currency_symbols(money: str, oldCurrencySymbol: str = ..., /) -> str:
    if oldCurrencySymbol is ...:
        current_culture = systempal.get_current_culture_name()

        if __french_swiss_culture == current_culture:
            money = normalize_currency_symbols(money, __old_main_fr_ch_currency)
            money = normalize_currency_symbols(money, __old_optional_fr_ch_currency)

            # Looks like this group separator is also not supported by .NET 4.0.
            money = money.replace("'", "")

        return money

    if oldCurrencySymbol in money:
        money = money.replace(oldCurrencySymbol, "")
        money = "{} {}".format(money, __fr_ch_currency)

    return money


def parse_date_time_rfc_2822(value: str) -> datetime.datetime:
    # RK I have to specify exact format string because otherwise .NET 1.1 cannot recognize date time.
    return DateTimeParse.parse(value, DateTimeFormatInfo.invariant_info, DateTimeStyles.None_)


def try_parse_date_time(s: str, provider: IFormatProvider, isRoundtripKind: bool) -> datetime.datetime:
    styles = DateTimeStyles.RoundtripKind if isRoundtripKind else DateTimeStyles.AdjustToUniversal
    ok, result = DateTimeParse.try_parse(s, provider, styles)
    return result if ok else datetime.datetime.min


def xml_to_date_time(value: str) -> datetime.datetime:
    return try_parse_date_time(value, CultureInfo.invariant_culture, False)


def xml_to_date_time_exact(value: str) -> datetime.datetime:
    # Returns DateTime.MinValue if can't parse
    if value is None or not __xml_date_time_exact.match(value):
        return datetime.datetime.min
    styles = DateTimeStyles.AdjustToUniversal | DateTimeStyles.AssumeLocal
    ok, result = DateTimeParse.try_parse(value, CultureInfo.invariant_culture, styles)
    return result if ok else datetime.datetime.min


def xml_to_date_time_ignore_time_zone(value: str) -> datetime.datetime:
    ok, dt_offset = DateTimeParse.try_parse_offset(value, CultureInfo.invariant_culture, DateTimeStyles.None_)
    if not ok:
        return datetime.datetime.min
    return dt_offset.replace(tzinfo=None)