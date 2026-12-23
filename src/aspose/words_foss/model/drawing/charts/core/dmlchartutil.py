from __future__ import annotations
import datetime
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.charts.charttype import ChartType
from aspose.words_foss.model.document.document import Document
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.charts.axiscrosses import AxisCrosses
    from aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition import AxisPosition
    from aspose.words_foss.model.drawing.charts.chartdatalabelposition import ChartDataLabelPosition
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.crossbetween import CrossBetween
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    AxisCrosses = _lazy_import(globals(), 'AxisCrosses', 'aspose.words_foss.model.drawing.charts.axiscrosses', 'AxisCrosses')
    AxisPosition = _lazy_import(globals(), 'AxisPosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition', 'AxisPosition')
    ChartDataLabelPosition = _lazy_import(globals(), 'ChartDataLabelPosition', 'aspose.words_foss.model.drawing.charts.chartdatalabelposition', 'ChartDataLabelPosition')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    CrossBetween = _lazy_import(globals(), 'CrossBetween', 'aspose.words_foss.model.drawing.charts.core.simpletypes.crossbetween', 'CrossBetween')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis


MinDateValue: datetime.datetime = datetime.datetime(1900, 1, 1)
__one_ms_word_second: float = 1.15740740727512e-05
__word_one_day_difference_numeric_date_value: int = 61
__word_two_days_difference_numeric_date_value: int = 1
UnknownChartType: ChartType = ChartType(-1)
ChartExUnsupportedProperty: str = "The property cannot be set in a Word 2016 chart."


def can_be_date(value: float) -> bool:
    date = get_date_from_double(value)

    return (date > datetime.datetime.min) and (date < datetime.datetime.max)


def get_data_label_default_position(seriesType: ChartSeriesType) -> ChartDataLabelPosition:
    if seriesType in (
        ChartSeriesType.Area,
        ChartSeriesType.AreaStacked,
        ChartSeriesType.AreaPercentStacked,
        ChartSeriesType.Area3D,
        ChartSeriesType.Area3DStacked,
        ChartSeriesType.Area3DPercentStacked,
        ChartSeriesType.Bar3D,
        ChartSeriesType.Bar3DStacked,
        ChartSeriesType.Bar3DPercentStacked,
        ChartSeriesType.Column3D,
        ChartSeriesType.Column3DStacked,
        ChartSeriesType.Column3DPercentStacked,
        ChartSeriesType.Column3DClustered,
        ChartSeriesType.Doughnut,
        ChartSeriesType.Line3D,
        ChartSeriesType.Radar,
        ChartSeriesType.Surface,
        ChartSeriesType.Surface3D,
        ChartSeriesType.Treemap,
        ChartSeriesType.Sunburst,
        ChartSeriesType.ParetoLine,
        ChartSeriesType.Funnel,
        ChartSeriesType.RegionMap,
    ):
        from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr import DmlChartDataLabelPr

        return DmlChartDataLabelPr.DefaultPosition
    if seriesType in (
        ChartSeriesType.Bar,
        ChartSeriesType.Column,
        ChartSeriesType.Histogram,
        ChartSeriesType.Pareto,
        ChartSeriesType.Waterfall,
    ):
        return ChartDataLabelPosition.OutsideEnd
    if seriesType in (
        ChartSeriesType.BarStacked,
        ChartSeriesType.BarPercentStacked,
        ChartSeriesType.ColumnStacked,
        ChartSeriesType.ColumnPercentStacked,
    ):
        return ChartDataLabelPosition.Center
    if seriesType in (
        ChartSeriesType.Bubble,
        ChartSeriesType.Bubble3D,
        ChartSeriesType.Line,
        ChartSeriesType.LineStacked,
        ChartSeriesType.LinePercentStacked,
        ChartSeriesType.Scatter,
        ChartSeriesType.Stock,
    ):
        return ChartDataLabelPosition.Right
    if seriesType in (
        ChartSeriesType.Pie,
        ChartSeriesType.Pie3D,
        ChartSeriesType.PieOfBar,
        ChartSeriesType.PieOfPie,
    ):
        return ChartDataLabelPosition.BestFit
    if seriesType == ChartSeriesType.BoxAndWhisker:
        return ChartDataLabelPosition.Right
    raise InvalidOperationException("Unknown series type.")


def get_date_from_double(value: float) -> datetime.datetime:
    corrected_value = value

    if value < __word_one_day_difference_numeric_date_value:
        corrected_value += 2 if value < __word_two_days_difference_numeric_date_value else 1

    max_oa_date = 255611462399999 / 86400000

    if mathutil.is_less_or_equal(corrected_value, 0.0):
        base_date = datetime.datetime.min
    elif mathutil.is_greater_or_equal(corrected_value, max_oa_date):
        base_date = datetime.datetime.max
    else:
        base_date = get_ms_word_date(corrected_value)

    return base_date


def get_double_from_date(value: datetime.datetime) -> float:
    if value == datetime.datetime.min:
        numeric_value = 0.0
    else:
        # DateTime.ToOADate: whole milliseconds from 1899-12-30, truncated toward zero
        microseconds = (value - datetime.datetime(1899, 12, 30)) // datetime.timedelta(microseconds=1)
        millis = abs(microseconds) // 1000
        if microseconds < 0:
            millis = -millis
        if millis < 0:
            frac = -((-millis) % 86400000)
            if frac != 0:
                millis -= (86400000 + frac) * 2
        numeric_value = millis / 86400000

    if numeric_value < __word_one_day_difference_numeric_date_value:
        numeric_value -= 2 if numeric_value < __word_two_days_difference_numeric_date_value + 1 else 1

    return numeric_value


def get_ms_word_date(value: float) -> datetime.datetime:
    int_part = round(value)
    delta = value - int_part
    base_date = datetime.datetime(1899, 12, 30) + datetime.timedelta(days=int_part)

    if mathutil.is_zero(delta):
        return base_date

    seconds = round(delta / __one_ms_word_second)

    return base_date + datetime.timedelta(seconds=seconds)


def is_data_label_position_supported(seriesType: ChartSeriesType, value: ChartDataLabelPosition) -> bool:
    if seriesType in (
        ChartSeriesType.Area,
        ChartSeriesType.AreaStacked,
        ChartSeriesType.AreaPercentStacked,
        ChartSeriesType.Area3D,
        ChartSeriesType.Area3DStacked,
        ChartSeriesType.Area3DPercentStacked,
        ChartSeriesType.Bar3D,
        ChartSeriesType.Bar3DStacked,
        ChartSeriesType.Bar3DPercentStacked,
        ChartSeriesType.Column3D,
        ChartSeriesType.Column3DStacked,
        ChartSeriesType.Column3DPercentStacked,
        ChartSeriesType.Column3DClustered,
        ChartSeriesType.Doughnut,
        ChartSeriesType.Line3D,
        ChartSeriesType.Radar,
        ChartSeriesType.Surface,
        ChartSeriesType.Surface3D,
        ChartSeriesType.Treemap,
        ChartSeriesType.Sunburst,
        ChartSeriesType.ParetoLine,
        ChartSeriesType.Funnel,
        ChartSeriesType.RegionMap,
    ):
        return False
    if seriesType in (
        ChartSeriesType.Bar,
        ChartSeriesType.Column,
        ChartSeriesType.Histogram,
        ChartSeriesType.Pareto,
        ChartSeriesType.Waterfall,
    ):
        return value in (
            ChartDataLabelPosition.Center,
            ChartDataLabelPosition.InsideBase,
            ChartDataLabelPosition.InsideEnd,
            ChartDataLabelPosition.OutsideEnd,
        )
    if seriesType in (
        ChartSeriesType.BarStacked,
        ChartSeriesType.BarPercentStacked,
        ChartSeriesType.ColumnStacked,
        ChartSeriesType.ColumnPercentStacked,
    ):
        return value in (
            ChartDataLabelPosition.Center,
            ChartDataLabelPosition.InsideBase,
            ChartDataLabelPosition.InsideEnd,
        )
    if seriesType in (
        ChartSeriesType.Bubble,
        ChartSeriesType.Bubble3D,
        ChartSeriesType.Line,
        ChartSeriesType.LineStacked,
        ChartSeriesType.LinePercentStacked,
        ChartSeriesType.Scatter,
        ChartSeriesType.Stock,
    ):
        return value in (
            ChartDataLabelPosition.Center,
            ChartDataLabelPosition.Left,
            ChartDataLabelPosition.Right,
            ChartDataLabelPosition.Above,
            ChartDataLabelPosition.Below,
        )
    if seriesType in (
        ChartSeriesType.Pie,
        ChartSeriesType.Pie3D,
        ChartSeriesType.PieOfBar,
        ChartSeriesType.PieOfPie,
    ):
        return value in (
            ChartDataLabelPosition.Center,
            ChartDataLabelPosition.InsideEnd,
            ChartDataLabelPosition.OutsideEnd,
            ChartDataLabelPosition.BestFit,
        )
    if seriesType == ChartSeriesType.BoxAndWhisker:
        return value in (
            ChartDataLabelPosition.Left,
            ChartDataLabelPosition.Right,
            ChartDataLabelPosition.Above,
            ChartDataLabelPosition.Below,
        )
    raise InvalidOperationException("Unknown series type.")


def is_ms_word_2007_or_lower(doc: DocumentBase) -> bool:
    document = doc if isinstance(doc, Document) else None
    if document is None:
        return True

    version = MsWordVersionCore(document.built_in_document_properties.version >> 16)

    return version <= MsWordVersionCore.Word2007


def series_type_to_chart_type(seriesType: ChartSeriesType) -> ChartType:
    chart_types = {
        ChartSeriesType.Area: ChartType.Area,
        ChartSeriesType.AreaStacked: ChartType.AreaStacked,
        ChartSeriesType.AreaPercentStacked: ChartType.AreaPercentStacked,
        ChartSeriesType.Area3D: ChartType.Area3D,
        ChartSeriesType.Area3DStacked: ChartType.Area3DStacked,
        ChartSeriesType.Area3DPercentStacked: ChartType.Area3DPercentStacked,
        ChartSeriesType.Bar: ChartType.Bar,
        ChartSeriesType.BarStacked: ChartType.BarStacked,
        ChartSeriesType.BarPercentStacked: ChartType.BarPercentStacked,
        ChartSeriesType.Bar3D: ChartType.Bar3D,
        ChartSeriesType.Bar3DStacked: ChartType.Bar3DStacked,
        ChartSeriesType.Bar3DPercentStacked: ChartType.Bar3DPercentStacked,
        ChartSeriesType.Bubble: ChartType.Bubble,
        ChartSeriesType.Bubble3D: ChartType.Bubble3D,
        ChartSeriesType.Column: ChartType.Column,
        ChartSeriesType.ColumnStacked: ChartType.ColumnStacked,
        ChartSeriesType.ColumnPercentStacked: ChartType.ColumnPercentStacked,
        ChartSeriesType.Column3D: ChartType.Column3D,
        ChartSeriesType.Column3DStacked: ChartType.Column3DStacked,
        ChartSeriesType.Column3DPercentStacked: ChartType.Column3DPercentStacked,
        ChartSeriesType.Column3DClustered: ChartType.Column3DClustered,
        ChartSeriesType.Doughnut: ChartType.Doughnut,
        ChartSeriesType.Line: ChartType.Line,
        ChartSeriesType.LineStacked: ChartType.LineStacked,
        ChartSeriesType.LinePercentStacked: ChartType.LinePercentStacked,
        ChartSeriesType.Line3D: ChartType.Line3D,
        ChartSeriesType.Pie: ChartType.Pie,
        ChartSeriesType.Pie3D: ChartType.Pie3D,
        ChartSeriesType.PieOfBar: ChartType.PieOfBar,
        ChartSeriesType.PieOfPie: ChartType.PieOfPie,
        ChartSeriesType.Radar: ChartType.Radar,
        ChartSeriesType.Scatter: ChartType.Scatter,
        ChartSeriesType.Stock: ChartType.Stock,
        ChartSeriesType.Surface: ChartType.Surface,
        ChartSeriesType.Surface3D: ChartType.Surface3D,
        ChartSeriesType.Treemap: ChartType.Treemap,
        ChartSeriesType.Sunburst: ChartType.Sunburst,
        ChartSeriesType.Histogram: ChartType.Histogram,
        ChartSeriesType.Pareto: ChartType.Pareto,
        ChartSeriesType.ParetoLine: ChartType.Pareto,
        ChartSeriesType.BoxAndWhisker: ChartType.BoxAndWhisker,
        ChartSeriesType.Waterfall: ChartType.Waterfall,
        ChartSeriesType.Funnel: ChartType.Funnel,
    }

    return chart_types.get(seriesType, UnknownChartType)


def set_x_axis_opposite_position(axis: "ChartAxis", referencedPosition: AxisPosition) -> None:
    if referencedPosition == AxisPosition.Bottom:
        if axis.actual_axis_position == AxisPosition.Top:
            return

        axis.ax_pos = AxisPosition.Top
        axis.crosses = AxisCrosses.Maximum
        # Axis title overlaps tick labels without this.
        axis.cross_between = CrossBetween.MidpointOfCategory
    elif referencedPosition == AxisPosition.Top:
        if axis.actual_axis_position == AxisPosition.Bottom:
            return

        axis.ax_pos = AxisPosition.Bottom
        axis.crosses = AxisCrosses.Automatic


def set_y_axis_opposite_position(axis: "ChartAxis", referencedPosition: AxisPosition) -> None:
    if referencedPosition == AxisPosition.Left:
        if axis.actual_axis_position == AxisPosition.Right:
            return

        axis.ax_pos = AxisPosition.Right
        axis.crosses = AxisCrosses.Maximum
    elif referencedPosition == AxisPosition.Right:
        if axis.actual_axis_position == AxisPosition.Left:
            return

        axis.ax_pos = AxisPosition.Left
        axis.crosses = AxisCrosses.Automatic