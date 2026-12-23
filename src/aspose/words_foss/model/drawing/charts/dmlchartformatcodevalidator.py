from __future__ import annotations
import re

from aspose.foundation.base.language import Language
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import localeclassifier
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import systempal
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import NumberParsing
    from dotnet.globalization import NumberStyles
else:
    localeclassifier = _lazy_import(globals(), 'localeclassifier', 'aspose.foundation.base', 'localeclassifier')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    NumberStyles = _lazy_import(globals(), 'NumberStyles', 'dotnet.globalization', 'NumberStyles')

__date_format_regex: re.Pattern[str] = re.compile("K|[ghHmst]{1,2}|z{1,3}|[dM]{1,4}|y{1,5}|[fF]{1,7}")
__percente_format_regex: re.Pattern[str] = re.compile("%")
__right_m: re.Pattern[str] = re.compile(r"(h{1,2}([-\$\+\(:\^'\{<=/\)!&~}>\s]|(\".*\")|(\\\S))*)(M{1,2})")
__left_m: re.Pattern[str] = re.compile(r"(M{1,2})(([-\$\+\(:\^'\{<=/\)!&~}>\s]|(\".*\")|(\\\S))*s{1,2})")
__quoted_text_regex: re.Pattern[str] = re.compile(r'(".*")|(\\\S)')
__language_code_regex: re.Pattern[str] = re.compile(r"\[\$-\w*\]")
__square_bracket_regex: re.Pattern[str] = re.compile(r"\[\W*\w*\]")
__sys_date_code_regex: re.Pattern[str] = re.compile(r"\[\$-F800]")
__sys_time_code_regex: re.Pattern[str] = re.compile(r"\[\$-F400]")
GeneralFormat: str = "general"
__right_m_group: int = 5
__left_m_group: int = 1


def correct_date_format_code(originalFormat: str) -> str:
    result = originalFormat.replace("m", "M")
    result = resolve_minutes_vs_months(result, True)
    result = resolve_minutes_vs_months(result, False)
    result = result.replace("AM/PM", "tt")
    if __sys_date_code_regex.search(result) is not None:
        return "D"
    if __sys_time_code_regex.search(result) is not None:
        return "T"
    result = result.replace("g", "")
    if "tt" not in result:
        result = result.replace("h", "H")
    result = remove_additional_conditions(result)
    return result


def correct_default_date_format(formatCode: str) -> str:
    if stringutil.equals_ignore_case(formatCode, "m/d/yyyy"):
        return systempal.get_current_culture().date_time_format.short_date_pattern
    return formatCode


def get_culture_info(originalFormat: str) -> CultureInfo:
    culture = CultureInfo.current_culture
    match = __language_code_regex.search(originalFormat)
    if match is not None and len(match.group(0)) != 0:
        result = re.sub(r"\[\$(\w*)-", "0x", match.group(0))
        result = result.replace("]", "")
        language_value = NumberParsing.parse_int32(result[2:], NumberStyles.AllowHexSpecifier, None)
        language = Language(language_value)
        if localeclassifier.is_defined(language):
            culture = CultureInfo.get_culture_info(language_value)
    return culture


def get_format_code(axisFormatCode: str, isSourceLinked: bool, valueFormatCode: str, seriesFormatCode: str) -> str:
    if is_general_format_code(axisFormatCode) or isSourceLinked:
        return seriesFormatCode if valueFormatCode is None else valueFormatCode
    return axisFormatCode


def get_format_code_parts(format: str) -> list[str]:
    if is_general_format_code(format):
        return []
    format = validate_format_code(format)
    match = re.search(re.escape(GeneralFormat), format, re.IGNORECASE)
    if match is None:
        return []
    index_of_general = match.start()
    first_part = remove_quotes_and_slashes(format[:index_of_general])
    index_of_general_end = index_of_general + len(GeneralFormat)
    second_part = remove_quotes_and_slashes(format[index_of_general_end:])
    return [first_part, second_part]


def is_date_format(formatCode: str) -> bool:
    if is_general_format_code(formatCode):
        return False
    test_string = __quoted_text_regex.sub("", formatCode)
    return __date_format_regex.search(test_string) is not None


def is_general_format_code(formatCode: str) -> bool:
    return (not stringutil.has_chars(formatCode)) or stringutil.equals_ignore_case(formatCode, GeneralFormat)


def is_percent_format(formatCode: str) -> bool:
    if is_general_format_code(formatCode):
        return False
    test_string = __quoted_text_regex.sub("", formatCode)
    return __percente_format_regex.search(test_string) is not None


def is_time_format(formatCode: str) -> bool:
    if not is_date_format(formatCode):
        return False
    if "d" in formatCode or "y" in formatCode:
        return False
    return "h" in formatCode or "H" in formatCode or "s" in formatCode or "S" in formatCode


def remove_additional_conditions(originalFormat: str) -> str:
    result = __language_code_regex.sub("", originalFormat)
    result = result.replace("[$]", "")
    result = __square_bracket_regex.sub("", result)
    result = result.replace(";@", "")
    return result


def remove_quotes_and_slashes(input: str) -> str:
    if not input:
        return ""
    last = len(input) - 1
    slash = "\\"
    quote = '"'
    sb = StringBuilder()
    i = 0
    while i < len(input):
        c = input[i]
        is_next_slash = (i < last) and (input[i + 1] == slash)
        is_quotes_with_slash = (c == quote) and is_next_slash
        is_triple_slash = (c == slash) and is_next_slash and (i < (last - 1)) and (input[i + 2] == slash)
        if (c != quote) and (c != slash):
            sb.append(c)
        elif is_quotes_with_slash or is_triple_slash:
            sb.append(slash)
            i += (1 if is_quotes_with_slash else 2)
        i += 1
    return sb.to_string()


def resolve_minutes_vs_months(input: str, afterHours: bool) -> str:
    regex = __right_m if afterHours else __left_m
    mm_index = __right_m_group if afterHours else __left_m_group
    match = regex.search(input)
    match_value = "" if match is None else match.group(0)
    if stringutil.has_chars(match_value):
        mm = match.group(mm_index)
        return input.replace(
            match_value,
            match_value.replace(mm, CultureInfo.current_culture.text_info.to_lower(mm)))
    return input


def validate_format_code(formatCode: str) -> str:
    if not stringutil.has_chars(formatCode):
        return formatCode
    if (stringutil.equals_ignore_case(formatCode, GeneralFormat)
            or stringutil.equals_ignore_case(formatCode, "standard")
            or stringutil.equals_ignore_case(formatCode, "estandar")
            or stringutil.equals_ignore_case(formatCode, "standaard")):
        return GeneralFormat
    formatCode = re.sub(
        r"\[([Bb]lack|[Ww]hite|[Rr]ed|[Gg]reen|[Bb]lue|[Yy]ellow|[Mm]agenta|[Cc]yan)\]", "", formatCode)
    formatCode = re.sub(r"\[([Cc]olor\s*\d+)\]", "", formatCode)
    formatCode = re.sub(r"\[(\#\d+)\]", "", formatCode)
    formatCode = re.sub(r"\[\$(\S{1})-\d+\]", r"\1", formatCode)
    formatCode = formatCode.replace("?", "#")
    formatCode = re.sub(r'("[^"]*")|\*.', r"\1", formatCode)
    if formatCode == "@":
        formatCode = ""
    return re.sub(r"_.", " ", formatCode)