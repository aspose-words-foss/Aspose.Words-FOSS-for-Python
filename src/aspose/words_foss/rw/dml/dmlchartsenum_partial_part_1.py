from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.axisbuiltinunit import AxisBuiltInUnit
    from aspose.words_foss.model.drawing.charts.axiscrosses import AxisCrosses
    from aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition import AxisPosition
    from aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection import BarDirection
    from aspose.words_foss.model.drawing.charts.chartdatalabelposition import ChartDataLabelPosition
    from aspose.words_foss.model.drawing.charts.core.simpletypes.crossbetween import CrossBetween
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
else:
    AxisBuiltInUnit = _lazy_import(globals(), 'AxisBuiltInUnit', 'aspose.words_foss.model.drawing.charts.axisbuiltinunit', 'AxisBuiltInUnit')
    AxisCrosses = _lazy_import(globals(), 'AxisCrosses', 'aspose.words_foss.model.drawing.charts.axiscrosses', 'AxisCrosses')
    AxisPosition = _lazy_import(globals(), 'AxisPosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition', 'AxisPosition')
    BarDirection = _lazy_import(globals(), 'BarDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection', 'BarDirection')
    ChartDataLabelPosition = _lazy_import(globals(), 'ChartDataLabelPosition', 'aspose.words_foss.model.drawing.charts.chartdatalabelposition', 'ChartDataLabelPosition')
    CrossBetween = _lazy_import(globals(), 'CrossBetween', 'aspose.words_foss.model.drawing.charts.core.simpletypes.crossbetween', 'CrossBetween')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')


def axis_position_to_dml(value: AxisPosition) -> str:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return dmlchartsenum.__axis_position_map.get_value(int(value), "")


def bar_direction_to_dml(value: BarDirection) -> str:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return dmlchartsenum.__bar_direction_map.get_value(int(value), "")


def built_in_unit_to_dml(value: AxisBuiltInUnit) -> str:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return dmlchartsenum.__built_in_unit_map.get_value(int(value), "")


def cross_between_to_dml(value: CrossBetween) -> str:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return dmlchartsenum.__cross_between_map.get_value(int(value), "")


def crosses_to_dml(value: AxisCrosses) -> str:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return dmlchartsenum.__crosses_map.get_value(int(value), "")


def data_label_position_to_dml(value: ChartDataLabelPosition) -> str:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return dmlchartsenum.__data_label_position_map.get_value(int(value), "")


def dml_to_axis_position(value: str) -> AxisPosition:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return AxisPosition(
        dmlchartsenum.__axis_position_map.get_value(value, int(AxisPosition.Bottom))
    )


def dml_to_bar_direction(value: str) -> BarDirection:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return BarDirection(
        dmlchartsenum.__bar_direction_map.get_value(value, int(BarDirection.Column))
    )


def dml_to_built_in_unit(value: str) -> AxisBuiltInUnit:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return AxisBuiltInUnit(
        dmlchartsenum.__built_in_unit_map.get_value(value, int(AxisBuiltInUnit.Thousands))
    )


def dml_to_cross_between(value: str) -> CrossBetween:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return CrossBetween(
        dmlchartsenum.__cross_between_map.get_value(value, int(CrossBetween.Between))
    )


def dml_to_crosses(value: str) -> AxisCrosses:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return AxisCrosses(
        dmlchartsenum.__crosses_map.get_value(value, int(AxisCrosses.Automatic))
    )


def dml_to_data_label_position(value: str) -> ChartDataLabelPosition:
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.words_foss.model.drawing.charts.core.complextypes import dmlchartdatalabelpr
    return ChartDataLabelPosition(
        dmlchartsenum.__data_label_position_map.get_value(
            value, int(dmlchartdatalabelpr.DmlChartDataLabelPr.DefaultPosition)
        )
    )


def dml_to_grouping(value: str) -> Grouping:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return Grouping(
        dmlchartsenum.__bar_grouping_map.get_value(value, int(Grouping.Clustered))
    )


def grouping_to_dml(value: Grouping) -> str:
    from aspose.words_foss.rw.dml import dmlchartsenum
    return dmlchartsenum.__bar_grouping_map.get_value(int(value), "")