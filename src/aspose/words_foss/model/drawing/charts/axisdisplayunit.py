from __future__ import annotations

import copy
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.charts.core.idmlcharttitleholder import IDmlChartTitleHolder
from aspose.words_foss.model.drawing.core.dml.idmlextensionlistsource import IDmlExtensionListSource
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.charts.axisbuiltinunit import AxisBuiltInUnit
    from aspose.words_foss.model.drawing.charts.axiscrosses import AxisCrosses
    from aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition import AxisPosition
    from aspose.words_foss.model.drawing.charts.axisticklabelposition import AxisTickLabelPosition
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem import DmlChartStyleItem
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.charts.core.simpletypes.titleposition import TitlePosition
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    AxisBuiltInUnit = _lazy_import(globals(), 'AxisBuiltInUnit', 'aspose.words_foss.model.drawing.charts.axisbuiltinunit', 'AxisBuiltInUnit')
    AxisCrosses = _lazy_import(globals(), 'AxisCrosses', 'aspose.words_foss.model.drawing.charts.axiscrosses', 'AxisCrosses')
    AxisPosition = _lazy_import(globals(), 'AxisPosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition', 'AxisPosition')
    AxisTickLabelPosition = _lazy_import(globals(), 'AxisTickLabelPosition', 'aspose.words_foss.model.drawing.charts.axisticklabelposition', 'AxisTickLabelPosition')
    DmlChartStyleItem = _lazy_import(globals(), 'DmlChartStyleItem', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem', 'DmlChartStyleItem')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    TitlePosition = _lazy_import(globals(), 'TitlePosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.titleposition', 'TitlePosition')

if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdisplayunitslabel import DmlChartDisplayUnitsLabel
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.charts.core.dmlcharttitle import DmlChartTitle
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension


class AxisDisplayUnit(IDmlChartTitleHolder, IDmlExtensionListSource):

    def __init__(self) -> None:
        self.__unit: AxisBuiltInUnit = AxisBuiltInUnit.None_
        self.__custom_unit: float = 1.0
        self.__label: DmlChartDisplayUnitsLabel = None
        self.__axis: ChartAxis = None
        self.__extensions: StringToObjDictionary[DmlExtension] = None

    @property
    def chart_space(self) -> DmlChartSpace:
        return self.__axis.chart.chart_space

    def clone(self) -> AxisDisplayUnit:
        lhs = copy.copy(self)

        if self.__label is not None:
            lhs.__label = self.__label.clone()
            lhs.__label.set_title_holder(lhs)

        if self.__extensions is not None:
            lhs.__extensions = DmlExtensionListSource.clone_extensions(self.__extensions)

        return lhs

    @property
    def custom_unit(self) -> float:
        return self.__custom_unit

    @custom_unit.setter
    def custom_unit(self, value: float) -> None:
        self.__unit = AxisBuiltInUnit.Custom
        self.__custom_unit = value

    @property
    def dc_title(self) -> DmlChartTitle:
        return self.label

    @dc_title.setter
    def dc_title(self, value: DmlChartTitle) -> None:
        # Do nothing here, DmlChartDisplayUnits actually does not have title,
        # DmlChartDisplayUnitsLabel is rendered instead of title.
        pass

    @property
    def default_displayed_font_size(self) -> float:
        return self.default_font_size

    @property
    def default_font_size(self) -> float:
        return 9.0 if self.__axis.chart.chart_space.is_chart_ex else 10.0

    @property
    def default_title_text(self) -> str:
        return None

    @property
    def document(self) -> DocumentBase:
        return self.__axis.document

    @property
    def does_go_beyond_chart(self) -> bool:
        actual = self.__axis.actual_axis_position

        if actual == AxisPosition.Top:
            based_on_axis_position = TitlePosition.TopRight
        elif actual == AxisPosition.Bottom:
            based_on_axis_position = TitlePosition.BottomRight
        elif actual == AxisPosition.Left:
            based_on_axis_position = TitlePosition.LeftTop
        elif actual == AxisPosition.Right:
            based_on_axis_position = TitlePosition.RightTop
        else:
            based_on_axis_position = TitlePosition.TopRight

        return self.title_position != based_on_axis_position

    @property
    def extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.__extensions

    @extensions.setter
    def extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.__extensions = value

    def get_actual_unit(self) -> float:
        unit = self.__unit
        if unit == AxisBuiltInUnit.Hundreds:
            return 100.0
        if unit == AxisBuiltInUnit.Thousands:
            return 1000.0
        if unit == AxisBuiltInUnit.TenThousands:
            return 10000.0
        if unit == AxisBuiltInUnit.HundredThousands:
            return 100000.0
        if unit == AxisBuiltInUnit.Millions:
            return 1000000.0
        if unit == AxisBuiltInUnit.TenMillions:
            return 10000000.0
        if unit == AxisBuiltInUnit.HundredMillions:
            return 100000000.0
        if unit == AxisBuiltInUnit.Billions:
            return 1000000000.0
        if unit == AxisBuiltInUnit.Trillions:
            return 1000000000000.0
        if unit == AxisBuiltInUnit.Custom:
            return self.__custom_unit
        return 1.0

    def get_display_units_label(self) -> str:
        unit = self.__unit
        if unit == AxisBuiltInUnit.Hundreds:
            return "Hundreds"
        if unit == AxisBuiltInUnit.Thousands:
            return "Thousands"
        if unit == AxisBuiltInUnit.Millions:
            return "Millions"
        if unit == AxisBuiltInUnit.Billions:
            return "Billions"
        if unit == AxisBuiltInUnit.Trillions:
            return "Trillions"
        return f"x {self.get_number_label()}"

    def get_number_label(self) -> str:
        unit = self.get_actual_unit()

        if (unit < 1e-9) or (unit > 9.9999999999e10):
            return formatterpal.double_to_exponential(unit)
        return formatterpal.double_to_str_9_decimals(unit)

    def get_relative_font_size(self, chartFontSize: int) -> int:
        # An axis display unit uses font size defined on the chart without changes.
        return chartFontSize

    @property
    def is_defined(self) -> bool:
        return (
            (self.__unit != AxisBuiltInUnit.None_)
            or (self.__label is not None)
            or ((self.__extensions is not None) and (self.__extensions.count > 0))
        )

    @property
    def is_visible(self) -> bool:
        return self.label is not None

    @property
    def label(self) -> DmlChartTitle:
        return self.__label

    def set_axis(self, axis: ChartAxis) -> None:
        self.__axis = axis

    def set_label(self, value: DmlChartDisplayUnitsLabel) -> None:
        self.__label = value

    @property
    def style_item(self) -> DmlChartStyleItem:
        return DmlChartStyleItem.ValueAxis

    @property
    def title_deleted(self) -> bool:
        return False

    @title_deleted.setter
    def title_deleted(self, value: bool) -> None:
        # Do nothing, because DmlChartDisplayUnits actually does not have title.
        # DmlChartDisplayUnitsLabel is rendered instead of title.
        pass

    @property
    def title_position(self) -> TitlePosition:
        crosses_max = (self.__axis.crosses == AxisCrosses.Maximum)
        labels_low_and_crosses_max = (
            (self.__axis.tick_labels.position == AxisTickLabelPosition.Low) and crosses_max
        )
        labels_high_and_not_crosses_max = (
            (self.__axis.tick_labels.position == AxisTickLabelPosition.High) and not crosses_max
        )

        actual = self.__axis.actual_axis_position

        if actual == AxisPosition.Top:
            return TitlePosition.BottomRight if labels_low_and_crosses_max else TitlePosition.TopRight
        if actual == AxisPosition.Bottom:
            return TitlePosition.TopRight if labels_high_and_not_crosses_max else TitlePosition.BottomRight
        if actual == AxisPosition.Left:
            return TitlePosition.RightTop if labels_high_and_not_crosses_max else TitlePosition.LeftTop
        if actual == AxisPosition.Right:
            return TitlePosition.LeftTop if labels_low_and_crosses_max else TitlePosition.RightTop
        return TitlePosition.TopRight

    @property
    def unit(self) -> AxisBuiltInUnit:
        return self.__unit

    @unit.setter
    def unit(self, value: AxisBuiltInUnit) -> None:
        if self.__axis is not None and self.__axis.chart is not None:
            chart_type = self.__axis.chart.chart_type
            if (value == AxisBuiltInUnit.Custom) and (chart_type == DmlChartType.ChartExChart):
                raise ArgumentException(
                    "The AxisBuiltInUnit.Custom value is not allowed in MS Office 2016 new charts."
                )
            if (value == AxisBuiltInUnit.Percentage) and (chart_type != DmlChartType.ChartExChart):
                raise ArgumentException(
                    f"The AxisBuiltInUnit.Percentage value is not supported by the {chart_type.name} chart type."
                )
        self.__unit = value