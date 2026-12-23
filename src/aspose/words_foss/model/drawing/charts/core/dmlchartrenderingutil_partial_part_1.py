from __future__ import annotations
import math
import re
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.bidi import unicodeutil
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.charts.core.dmlradarchart import DmlRadarChart
    from aspose.words_foss.model.drawing.core.dml.text.dmlrun import DmlRun
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbody import DmlTextBody
    from dotnet.drawing import PointF
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import FormatException
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
    from aspose.words_foss.model.drawing.charts.core.simpletypes.radarstyle import RadarStyle
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    unicodeutil = _lazy_import(globals(), 'unicodeutil', 'aspose.foundation.bidi', 'unicodeutil')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartValue = _lazy_import(globals(), 'DmlChartValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue', 'DmlChartValue')
    DmlChartTx = _lazy_import(globals(), 'DmlChartTx', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx', 'DmlChartTx')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlParagraph = _lazy_import(globals(), 'DmlParagraph', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraph', 'DmlParagraph')
    DmlRadarChart = _lazy_import(globals(), 'DmlRadarChart', 'aspose.words_foss.model.drawing.charts.core.dmlradarchart', 'DmlRadarChart')
    DmlRun = _lazy_import(globals(), 'DmlRun', 'aspose.words_foss.model.drawing.core.dml.text.dmlrun', 'DmlRun')
    DmlTextBody = _lazy_import(globals(), 'DmlTextBody', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbody', 'DmlTextBody')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')
    RadarStyle = _lazy_import(globals(), 'RadarStyle', 'aspose.words_foss.model.drawing.charts.core.simpletypes.radarstyle', 'RadarStyle')


@overload
def add_tx_paragraph(tx: DmlChartTx, text: str, /) -> None: ...
@overload
def add_tx_paragraph(tx: DmlChartTx, stringValues: list[str], baseLineValues: list[float], /) -> None: ...
def add_tx_paragraph(tx: DmlChartTx, text: str | list[str], baseLineValues: list[float] = ..., /) -> None:
    if baseLineValues is ...:
        string_values = [text]
        base_line_values = [0.0]
    else:
        string_values = text
        base_line_values = baseLineValues

    paragraph = DmlParagraph()
    tx.rich_text.add_paragraph(paragraph)

    for i in range(len(string_values)):
        item = string_values[i]
        if not item:
            continue

        run = DmlRun()
        run.text = replace_utf_16_chars(item)

        # Set baseline for subscript or superscript rendering.
        if (i < len(base_line_values)) and not math.isnan(base_line_values[i]):
            run.run_properties.baseline = base_line_values[i]

        paragraph.add_element(run)


def calculate_depth(chart: DmlChart, baseTickWidth: float, depthPercent: int) -> float:
    if not chart.is_3_d:
        return 0.0

    bars_count = get_bar_count(chart)

    # The values are required to calculate size of base and depth.
    gap_width = int(chart.chart_pr.get_property(DmlChartAttrs.GapWidth))
    gap_depth = int(chart.chart_pr.get_property(DmlChartAttrs.GapDepth))

    # It seems size of base equals width of bar.
    base_size = baseTickWidth / (bars_count + gap_width / 100.0)
    depth = base_size * (depthPercent / 100) * (1 + gap_depth / 100)

    return depth


@overload
def create_tx(text: str, /) -> DmlChartTx: ...
@overload
def create_tx(texts: list[str], /) -> DmlChartTx: ...
def create_tx(text: str | list[str], /) -> DmlChartTx:
    tx = create_tx_core()

    if isinstance(text, str) or text is None:
        if not text:
            return tx

        # Split text into paragraphs.
        paragraphs = [paragraph for paragraph in text.split(controlchar.CrLf) if paragraph]
        for paragraph in paragraphs:
            add_tx_paragraph(tx, paragraph)

        return tx

    for item in text:
        add_tx_paragraph(tx, item)

    return tx


def create_tx_core() -> DmlChartTx:
    tx = DmlChartTx()
    tx.rich_text = DmlTextBody()
    return tx


def floor_twips_to_emus(emus: float) -> float:
    quotient = emus / convertutilcore.EmusPerTwip
    if math.isfinite(quotient):
        quotient = float(math.floor(quotient))
    return quotient * convertutilcore.EmusPerTwip


def get_bar_count(chart: DmlChart) -> int:
    grouping = chart.chart_pr.grouping

    if (chart.chart_type == DmlChartType.Bar3DChart) and (grouping == Grouping.Clustered):
        return chart.series.count

    is_distributed_series = (chart.chart_type == DmlChartType.Bar3DChart) and (grouping == Grouping.Standard)
    is_distributed_series = is_distributed_series or (chart.chart_type == DmlChartType.Line3DChart)
    is_distributed_series = is_distributed_series or (
        (chart.chart_type == DmlChartType.Area3DChart) and not chart.is_stacked
    )

    return 2 if is_distributed_series else 1


def get_line_point(p0: PointF, p1: PointF, x: float) -> PointF:
    # Special case - vertical line.
    if mathutil.are_equal(p0.x, p1.x):
        return PointF(x, p0.y + (p1.y - p0.y))

    slope = (p1.y - p0.y) / (p1.x - p0.x)
    y = slope * (x - p0.x) + p0.y
    return PointF(x, y)


def get_stacked_maximums(chart: DmlChart) -> list[float]:
    max_values = [0.0] * chart.max_points_count
    for series in chart.series:
        for i in range(len(max_values)):
            # WORDSNET-13069 Stacked maximum value is a range between minimum and maximum stacked values,
            # that is why calculate it as sum of absolute values.
            value = series.y.data.get_original_value(i)
            max_values[i] += abs(0.0 if DmlChartValue.is_null_or_na_n(value) else value.value)

    # Validate stacked maximum values to prevent dividing by zero.
    for i in range(len(max_values)):
        # If maximum value is zero, reset it to 1 so that upon dividing,
        # the original value stay unchanged.
        if mathutil.is_zero(max_values[i]):
            max_values[i] = 1.0

    return max_values


def get_tick_index_increment(tickSize: float, labelSize: float) -> int:
    if mathutil.is_greater_or_equal(tickSize, labelSize):
        return 1

    try:
        quotient = labelSize / tickSize + 1
    except ZeroDivisionError:
        quotient = math.inf

    if math.isnan(quotient):
        return 0

    return int(min(2147483647.0, max(-2147483648.0, quotient)))


@overload
def get_trimmed_string(value: DmlChartValue, maxStringLength: int, /) -> str: ...
@overload
def get_trimmed_string(stringVale: str, maxStringLength: int, /) -> str: ...
def get_trimmed_string(value: DmlChartValue | str, maxStringLength: int, /) -> str:
    if not isinstance(value, str):
        # Sometimes value might be null, in this case simply return an empty string.
        if DmlChartValue.is_null_or_none(value) or not value.string_value:
            return ""
        return get_trimmed_string(value.string_value, maxStringLength)

    string_vale = value
    if not string_vale:
        return string_vale

    result = replace_utf_16_chars(string_vale)
    result_length = len(result.encode("utf-16-le", "surrogatepass")) // 2

    if mathutil.is_less_or_equal(maxStringLength, 0.0) or mathutil.is_less_or_equal(result_length, maxStringLength):
        return result

    from aspose.words_foss.model.drawing.charts.core import dmlchartrenderingutil

    # Text should not be split at the first char if the first char is a white space.
    words = []
    last_end = 0
    for match in dmlchartrenderingutil.SpaceRegex.finditer(result, 1):
        words.append(result[last_end:match.start()])
        words.extend(group for group in match.groups() if group is not None)
        last_end = match.end()
    words.append(result[last_end:])

    word_lengths = [len(word.encode("utf-16-le", "surrogatepass")) // 2 for word in words]
    max_word_length = 0
    for word_length in word_lengths:
        max_word_length = max(max_word_length, word_length)

    max_length = min(maxStringLength, max_word_length)
    first_word_length = min(max_length, word_lengths[0])

    if max_word_length < maxStringLength:
        return result

    return dmlchartrenderingutil.get_srting_with_horizontal_ellipsis(result, first_word_length)


def is_chart_filled(chart: DmlChart) -> bool:
    if chart is None:
        return False

    if chart.is_bar_chart or (chart.chart_type == DmlChartType.AreaChart) or chart.is_pie_chart:
        return True

    if chart.is_radar_chart:
        radar_chart = chart if isinstance(chart, DmlRadarChart) else None
        return radar_chart.radar_style == RadarStyle.Filled

    return False


def is_orthogonal(angle: float) -> bool:
    normalized_angle = mathutil.normalize_angle(angle)
    return mathutil.are_equal(normalized_angle, 90.0) or mathutil.are_equal(normalized_angle, 270.0)


def is_wrong_log_scaled_value(axis: ChartAxis, value: float) -> bool:
    return axis.is_log_scaled and ((value < 0) or mathutil.is_zero(value))


def replace_utf_16_chars(text: str) -> str:
    from aspose.words_foss.model.drawing.charts.core import dmlchartrenderingutil

    if dmlchartrenderingutil.__utf_16_code_regex.search(text) is None:
        return text

    matches = list(dmlchartrenderingutil.__utf_16_code_regex.finditer(text))

    for mat in matches:
        # Get the string representation of the Unicode code point.
        utf16_code = "0" + mat.group(0)[1:-1]

        # Converts string representation to integer.
        try:
            utf_char = int(utf16_code, 16)
        except ValueError:
            raise FormatException("Could not find any recognizable digits.") from None

        # Get char and convert to string.
        utf16_string = unicodeutil.convert_from_utf_32(utf_char)

        # Replace the char symbols.
        text = re.sub(mat.group(0), lambda _match: utf16_string, text)

    return text


def split_to_segments(points: list[PointF], segmentsIndices: list[int]) -> list[list[PointF]]:
    if len(segmentsIndices) % 2 > 0:
        raise ArgumentException("Length of segment indexes array must be even.")

    segments: list[list[PointF]] = []

    for i in range(0, len(segmentsIndices), 2):
        start_index = segmentsIndices[i]
        segment_length = segmentsIndices[i + 1]

        if start_index < 0 or segment_length < 0 or start_index + segment_length > len(points):
            raise ArgumentException(
                "Source array was not long enough. Check the source index, length, and the array's lower bounds."
            )

        segment = points[start_index:start_index + segment_length]
        segments.append(segment)

    return segments