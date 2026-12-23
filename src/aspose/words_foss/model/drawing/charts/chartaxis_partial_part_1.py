from __future__ import annotations

import copy
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core import defaultaxistitles
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.charts.axisscaletype import AxisScaleType
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs import DmlChartAxisAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem import DmlChartStyleItem
else:
    defaultaxistitles = _lazy_import(globals(), 'defaultaxistitles', 'aspose.words_foss.model.drawing.charts.core', 'defaultaxistitles')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    AxisScaleType = _lazy_import(globals(), 'AxisScaleType', 'aspose.words_foss.model.drawing.charts.axisscaletype', 'AxisScaleType')
    DmlChartAxisAttrs = _lazy_import(globals(), 'DmlChartAxisAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs', 'DmlChartAxisAttrs')
    DmlChartStyleItem = _lazy_import(globals(), 'DmlChartStyleItem', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem', 'DmlChartStyleItem')

if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.drawing.charts.axisdisplayunit import AxisDisplayUnit
    from aspose.words_foss.model.drawing.charts.axisscaling import AxisScaling
    from aspose.words_foss.model.drawing.charts.axisticklabels import AxisTickLabels
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
    from aspose.words_foss.model.drawing.charts.chartnumberformat import ChartNumberFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartgridlines import DmlChartGridlines
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumformat import DmlChartNumFormat
    from aspose.words_foss.model.drawing.charts.core.dmlcharttitle import DmlChartTitle
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline


class ChartAxis_partial_part_1:
    def clone(self) -> ChartAxis:
        from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource

        lhs = copy.copy(self)
        if self.chart_axis_pr is not None:
            lhs.chart_axis_pr = self.chart_axis_pr.clone()
            display_unit = lhs.chart_axis_pr.get_direct_property(DmlChartAxisAttrs.DisplayUnit)
            if display_unit is not None:
                display_unit.set_axis(lhs)
        if self._ChartAxis__title_internal is not None:
            lhs._ChartAxis__title_internal = self._ChartAxis__title_internal.clone()
            lhs._ChartAxis__title_internal.set_title_holder(lhs)
        lhs._ChartAxis__cross_axis = None
        lhs._ChartAxis__number_format = None
        lhs._ChartAxis__tick_labels = None
        lhs._ChartAxis__format = None
        if self._ChartAxis__extensions is not None:
            lhs._ChartAxis__extensions = DmlExtensionListSource.clone_extensions(self._ChartAxis__extensions)
        return lhs

    @property
    def cross_axis(self) -> ChartAxis:
        if self._ChartAxis__cross_axis is None:
            self._ChartAxis__cross_axis = self._ChartAxis__plot_area.get_axis(self.cross_ax)
        return self._ChartAxis__cross_axis

    @cross_axis.setter
    def cross_axis(self, value: ChartAxis) -> None:
        self._ChartAxis__cross_axis = value

    @property
    def crosses_at(self) -> float:
        return self.chart_axis_pr.get_property(DmlChartAxisAttrs.CrossesAt)

    @crosses_at.setter
    def crosses_at(self, value: float) -> None:
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.CrossesAt, value)

    @property
    def dc_title(self) -> DmlChartTitle:
        return self.title_internal

    @dc_title.setter
    def dc_title(self, value: DmlChartTitle) -> None:
        self.title_internal = value

    @property
    def default_displayed_font_size(self) -> float:
        return self.get_default_font_size_internal()

    @property
    def default_font_size(self) -> float:
        return self.get_default_font_size_internal()

    @property
    def default_title_text(self) -> str:
        return defaultaxistitles.get_title()

    @property
    def display_unit(self) -> AxisDisplayUnit:
        from aspose.words_foss.model.drawing.charts.axisdisplayunit import AxisDisplayUnit

        disp_unit_obj = self.chart_axis_pr.get_property(DmlChartAxisAttrs.DisplayUnit)
        if disp_unit_obj is None:
            disp_unit_obj = AxisDisplayUnit()
            disp_unit_obj.set_axis(self)
            self.chart_axis_pr.set_property(DmlChartAxisAttrs.DisplayUnit, disp_unit_obj)
        return disp_unit_obj

    @property
    def extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self._ChartAxis__extensions

    @extensions.setter
    def extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self._ChartAxis__extensions = value

    @property
    def fill(self) -> DmlFill:
        return self.sp_pr.fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.sp_pr.fill = value

    @property
    def format(self) -> ChartFormat:
        from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat

        if self._ChartAxis__format is None:
            self._ChartAxis__format = ChartFormat(self)
        return self._ChartAxis__format

    @property
    def format_code(self) -> str:
        if self._ChartAxis__format_code is None:
            num_fmt = self.num_fmt
            self._ChartAxis__format_code = num_fmt.format_code if num_fmt is not None else ""
        return self._ChartAxis__format_code

    @format_code.setter
    def format_code(self, value: str) -> None:
        self._ChartAxis__format_code = value

    @property
    def is_log_scaled(self) -> bool:
        return self.scaling.type_ == AxisScaleType.Logarithmic

    @property
    def is_visible(self) -> bool:
        return not self.title_deleted

    @property
    def labels_rotation(self) -> float:
        return self.tx_pr.body_pr.rotation.value_in_degrees

    @property
    def major_gridlines(self) -> DmlChartGridlines:
        major_gridlines_obj = self.chart_axis_pr.get_property(DmlChartAxisAttrs.MajorGridlines)
        if major_gridlines_obj is not None:
            return major_gridlines_obj
        return None

    @major_gridlines.setter
    def major_gridlines(self, value: DmlChartGridlines) -> None:
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.MajorGridlines, value)

    @property
    def major_tick_mark_extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.chart_axis_pr.get_property(DmlChartAxisAttrs.MajorTickMarkExtensions)

    @major_tick_mark_extensions.setter
    def major_tick_mark_extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.MajorTickMarkExtensions, value)

    @property
    def major_unit(self) -> float:
        return self.major_unit_pr.value

    @major_unit.setter
    def major_unit(self, value: float) -> None:
        argumentutil.check_positive(value, "value")
        self.major_unit_pr.value = value

    @property
    def major_unit_is_auto(self) -> bool:
        return self.major_unit_pr.is_null_or_auto

    @major_unit_is_auto.setter
    def major_unit_is_auto(self, value: bool) -> None:
        self.major_unit_pr.is_auto = value

    @property
    def minor_gridlines(self) -> DmlChartGridlines:
        minor_gridlines_obj = self.chart_axis_pr.get_property(DmlChartAxisAttrs.MinorGridlines)
        if minor_gridlines_obj is not None:
            return minor_gridlines_obj
        return None

    @minor_gridlines.setter
    def minor_gridlines(self, value: DmlChartGridlines) -> None:
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.MinorGridlines, value)

    @property
    def minor_tick_mark_extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.chart_axis_pr.get_property(DmlChartAxisAttrs.MinorTickMarkExtensions)

    @minor_tick_mark_extensions.setter
    def minor_tick_mark_extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.MinorTickMarkExtensions, value)

    @property
    def minor_unit(self) -> float:
        return self.minor_unit_pr.value

    @minor_unit.setter
    def minor_unit(self, value: float) -> None:
        argumentutil.check_positive(value, "value")
        self.minor_unit_pr.value = value

    @property
    def minor_unit_is_auto(self) -> bool:
        return self.minor_unit_pr.is_null_or_auto

    @minor_unit_is_auto.setter
    def minor_unit_is_auto(self, value: bool) -> None:
        self.minor_unit_pr.is_auto = value

    @property
    def num_fmt(self) -> DmlChartNumFormat:
        num_fmt_obj = self.chart_axis_pr.get_property(DmlChartAxisAttrs.NumFmt)
        if num_fmt_obj is not None:
            return num_fmt_obj
        return None

    @num_fmt.setter
    def num_fmt(self, value: DmlChartNumFormat) -> None:
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.NumFmt, value)

    @property
    def num_fmt_i_number_format_provider(self) -> DmlChartNumFormat:
        return self.num_fmt

    @num_fmt_i_number_format_provider.setter
    def num_fmt_i_number_format_provider(self, value: DmlChartNumFormat) -> None:
        self.num_fmt = value

    @property
    def number_format(self) -> ChartNumberFormat:
        from aspose.words_foss.model.drawing.charts.chartnumberformat import ChartNumberFormat

        if self._ChartAxis__number_format is None:
            self._ChartAxis__number_format = ChartNumberFormat(self, self._ChartAxis__chart)
        return self._ChartAxis__number_format

    @property
    def outline(self) -> DmlOutline:
        return self.sp_pr.outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.sp_pr.outline = value

    @property
    def scaling(self) -> AxisScaling:
        return self.chart_axis_pr.get_property(DmlChartAxisAttrs.Scaling)

    def set_display_unit(self, value: AxisDisplayUnit) -> None:
        if value is not None:
            value.set_axis(self)
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.DisplayUnit, value)

    @property
    def style_item(self) -> DmlChartStyleItem:
        return DmlChartStyleItem.AxisTitle

    @property
    def tick_labels(self) -> AxisTickLabels:
        from aspose.words_foss.model.drawing.charts.axisticklabels import AxisTickLabels

        if self._ChartAxis__tick_labels is None:
            self._ChartAxis__tick_labels = AxisTickLabels(self)
        return self._ChartAxis__tick_labels

    @property
    def title_internal(self) -> DmlChartTitle:
        return self._ChartAxis__title_internal

    @title_internal.setter
    def title_internal(self, value: DmlChartTitle) -> None:
        self._ChartAxis__title_internal = value

    @property
    def tx_pr(self) -> DmlChartTxPr:
        return self.chart_axis_pr.get_property(DmlChartAxisAttrs.TxPr)

    @property
    def unit(self) -> float:
        return self.display_unit.get_actual_unit()