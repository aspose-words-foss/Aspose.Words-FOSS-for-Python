from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import create_tx, get_stacked_maximums
import datetime
import math
import re

from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import add_tx_paragraph
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import calculate_depth
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import create_tx_core
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import floor_twips_to_emus
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import get_bar_count
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import get_line_point
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import get_tick_index_increment
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import get_trimmed_string
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import is_chart_filled
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import is_orthogonal
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import is_wrong_log_scaled_value
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import replace_utf_16_chars
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil_partial_part_1 import split_to_segments
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.charts.axistimeunit import AxisTimeUnit
    from aspose.words_foss.model.drawing.charts import dmlchartformatcodevalidator
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import DateTimeFormatInfo
    from dotnet.globalization import DateTimeFormatting
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    AxisTimeUnit = _lazy_import(globals(), 'AxisTimeUnit', 'aspose.words_foss.model.drawing.charts.axistimeunit', 'AxisTimeUnit')
    dmlchartformatcodevalidator = _lazy_import(globals(), 'dmlchartformatcodevalidator', 'aspose.words_foss.model.drawing.charts', 'dmlchartformatcodevalidator')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlColor = _lazy_import(globals(), 'DmlColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolor', 'DmlColor')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DateTimeFormatInfo = _lazy_import(globals(), 'DateTimeFormatInfo', 'dotnet.globalization', 'DateTimeFormatInfo')
    DateTimeFormatting = _lazy_import(globals(), 'DateTimeFormatting', 'dotnet.globalization', 'DateTimeFormatting')

SpaceRegex: re.Pattern[str] = re.compile(r"\s")
SectionSeparator: str = ";"
__thousands_separator: str = ","
__utf_16_code_regex: re.Pattern[str] = re.compile(r"_x\w{4}_")
__thousands_regex: re.Pattern[str] = re.compile(r"0,+")
__hyphen_regex: re.Pattern[str] = re.compile(r"[\-]")
__month_first_letter_format: re.Pattern[str] = re.compile("MMMMM")


def add_space_after_hyphen(value: str) -> str:
    return __hyphen_regex.sub("- ", value)


def apply_thousands_separator(value: float, format: str, ci: CultureInfo) -> str:
    match = __thousands_regex.search(format)
    match_value = match.group(0) if match is not None else ""

    if stringutil.has_chars(match_value):
        comma_splitted = match_value.split(__thousands_separator)
        comma_count = len(comma_splitted) - 1
        divider = math.pow(1000, comma_count)
        value /= divider

    format = __thousands_regex.sub("0", format)

    # WORDSNET-24367 The general format should be applied if the section format is "general".
    if stringutil.has_chars(format) and dmlchartformatcodevalidator.is_general_format_code(format):
        result = get_general_format_string_value(value)
    else:
        # WORDSNET-20483 If one of the section is empty, the value corresponding to the section is not rendered.
        result = "" if not format else formatterpal.double_to_str(value, format, ci)

    return result


def double_to_string(value: float, formatCode: str) -> str:
    ci = dmlchartformatcodevalidator.get_culture_info(formatCode)
    fmt = dmlchartformatcodevalidator.remove_additional_conditions(formatCode)
    formats = fmt.split(SectionSeparator)

    # WORDSNET-26910  According to OOXML spec, text between double quotes or chars escaped with backslash
    # in formatCode string should appear without changes in the resulting string.
    additional_text_elements = dmlchartformatcodevalidator.get_format_code_parts(formatCode)
    contains_quoted_text = len(formats) <= 1 and len(additional_text_elements) > 1
    fmt = get_format_depending_on_value(value, contains_quoted_text, formats)
    fmt = dmlchartformatcodevalidator.validate_format_code(fmt)

    value = (
        abs(value)
        if (value < 0) and (len(formats) > 1) and not dmlchartformatcodevalidator.is_general_format_code(fmt)
        else value
    )

    # WORDSNET-22540 The value should be scaled by thousands, if the "comma" specified in the format code.
    result = apply_thousands_separator(value, fmt, ci)

    if contains_quoted_text:
        return f"{additional_text_elements[0]}{result}{additional_text_elements[1]}"
    return result


def get_first_day(date: datetime.datetime, timeUnit: AxisTimeUnit) -> datetime.datetime:
    if timeUnit == AxisTimeUnit.Months:
        # Return the first day of the month;
        return date + datetime.timedelta(days=-date.day + 1)
    if timeUnit == AxisTimeUnit.Years:
        # Return the first day of the year.
        return datetime.datetime(date.year, 1, 1)
    # AxisTimeUnit.Days and any other value.
    return date


def get_format_depending_on_value(value: float, containsQuotedText: bool, formats: list[str]) -> str:
    if containsQuotedText:
        return dmlchartformatcodevalidator.GeneralFormat

    positive_format_index = 0
    negative_format_index = 1
    zero_format_index = 2
    formats_count = len(formats)

    if value > 0:
        index = positive_format_index
    elif value < 0:
        index = negative_format_index if formats_count > 1 else 0
    else:
        index = zero_format_index if formats_count > 2 else 0

    return formats[index]


def get_general_format_string_value(value: float) -> str:
    if ((abs(value) < 1e-7) or (abs(value) > 9.9999999999e8)) and not mathutil.is_zero(value):
        return formatterpal.double_to_exponential(value)
    return formatterpal.double_to_str_9_decimals(value)


def get_if_negativ_sp_pr(extension: DmlExtension) -> DmlChartSpPr:
    if extension is not None:
        return extension.dml_chart_sp_pr

    # WORDSNET-27537 If extension is not specified, MS Word uses white color for the fill and black for border
    # to render the negative bar.
    sp_pr = DmlChartSpPr()
    white = DmlColor.create_from_dr_color(DrColor.White)
    black = DmlColor.create_from_dr_color(DrColor.Black)
    white_fill = DmlSolidFill(white)
    sp_pr.fill = white_fill
    sp_pr.outline.fill = DmlSolidFill(black)
    return sp_pr


def get_month_first_letters_array(monthNames: list[str]) -> list[str]:
    first_letters_of_month_names = [None] * 13

    for i in range(len(monthNames)):
        name = monthNames[i]
        first_letters_of_month_names[i] = name if (name is None or name == "") else name[0:1]

    return first_letters_of_month_names


def get_srting_with_horizontal_ellipsis(text: str, numberOfLetters: int) -> str:
    return text[0:numberOfLetters] + "..."


def get_string_date(date: datetime.datetime, originalFormat: str) -> str:
    ci = dmlchartformatcodevalidator.get_culture_info(originalFormat)
    corrected_format = dmlchartformatcodevalidator.correct_default_date_format(originalFormat)
    corrected_format = dmlchartformatcodevalidator.correct_date_format_code(corrected_format)

    # WORDSNET-24366 "MMMMM" in format code should be replaced with the first letter of the month name (3.8.31).
    if __month_first_letter_format.search(corrected_format) is not None:
        # The current culture is read-only. Clone to make changes.
        ci = ci.clone()
        first_letter_month_names = get_month_first_letters_array(ci.date_time_format.abbreviated_month_names)
        dtfi = DateTimeFormatInfo()
        # Replace the abbreviated name of the month with the first letter of month.
        dtfi.abbreviated_month_names = first_letter_month_names
        ci.date_time_format = dtfi
        # Replace the first letter of month format to the abbreviated name of the month.
        corrected_format = __month_first_letter_format.sub("MMM", corrected_format)

    return DateTimeFormatting.format(date, corrected_format, ci)


def is_outline_empty(outline: DmlOutline) -> bool:
    return (outline is None) or (outline.fill is None) or (outline.fill.dml_fill_type == DmlFillType.NoFill)