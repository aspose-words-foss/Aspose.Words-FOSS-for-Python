from __future__ import annotations
from enum import IntEnum
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.charts.core.ichartformatsource import IChartFormatSource
from aspose.words_foss.model.drawing.charts.core.idmlcharttitleholder import IDmlChartTitleHolder
from aspose.words_foss.model.drawing.core.dml.idmlextensionlistsource import IDmlExtensionListSource
from aspose.words_foss.model.drawing.charts.core.inumberformatprovider import INumberFormatProvider
from aspose.words_foss.model.drawing.charts.chartaxis_partial_part_1 import ChartAxis_partial_part_1
from aspose.words_foss.model.drawing.charts.chartaxis_partial_part_2 import ChartAxis_partial_part_2
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from dotnet.drawing import RectangleF
    from aspose.words_foss.model.drawing.charts.axisdirection import AxisDirection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition import AxisPosition
    from aspose.words_foss.model.drawing.charts.axisticklabelposition import AxisTickLabelPosition
    from aspose.words_foss.model.drawing.charts.axistickmark import AxisTickMark
    from aspose.words_foss.model.drawing.charts.axistimeunit import AxisTimeUnit
    from aspose.words_foss.model.drawing.charts.chartaxistitle import ChartAxisTitle
    from aspose.words_foss.model.drawing.charts.chartaxistype import ChartAxisType
    from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
    from aspose.words_foss.model.drawing.charts.chartnumberformat import ChartNumberFormat
    from aspose.words_foss.model.drawing.charts.core.simpletypes.crossbetween import CrossBetween
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs import DmlChartAxisAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxispr import DmlChartAxisPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.charts.core.dmlcharttitle import DmlChartTitle
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic import DoubleOrAutomatic
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.charts.core.simpletypes.labelalignment import LabelAlignment
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')
    AxisPosition = _lazy_import(globals(), 'AxisPosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition', 'AxisPosition')
    AxisTickLabelPosition = _lazy_import(globals(), 'AxisTickLabelPosition', 'aspose.words_foss.model.drawing.charts.axisticklabelposition', 'AxisTickLabelPosition')
    AxisTickMark = _lazy_import(globals(), 'AxisTickMark', 'aspose.words_foss.model.drawing.charts.axistickmark', 'AxisTickMark')
    AxisTimeUnit = _lazy_import(globals(), 'AxisTimeUnit', 'aspose.words_foss.model.drawing.charts.axistimeunit', 'AxisTimeUnit')
    ChartAxisTitle = _lazy_import(globals(), 'ChartAxisTitle', 'aspose.words_foss.model.drawing.charts.chartaxistitle', 'ChartAxisTitle')
    ChartAxisType = _lazy_import(globals(), 'ChartAxisType', 'aspose.words_foss.model.drawing.charts.chartaxistype', 'ChartAxisType')
    CrossBetween = _lazy_import(globals(), 'CrossBetween', 'aspose.words_foss.model.drawing.charts.core.simpletypes.crossbetween', 'CrossBetween')
    DmlChartAxisAttrs = _lazy_import(globals(), 'DmlChartAxisAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs', 'DmlChartAxisAttrs')
    DmlChartAxisPr = _lazy_import(globals(), 'DmlChartAxisPr', 'aspose.words_foss.model.drawing.charts.core.dmlchartaxispr', 'DmlChartAxisPr')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    LabelAlignment = _lazy_import(globals(), 'LabelAlignment', 'aspose.words_foss.model.drawing.charts.core.simpletypes.labelalignment', 'LabelAlignment')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.axisticklabels import AxisTickLabels
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartplotarea import DmlChartPlotArea


class ChartAxis(ChartAxis_partial_part_1, ChartAxis_partial_part_2, IDmlChartTitleHolder, IDmlExtensionListSource, INumberFormatProvider, IChartFormatSource):

    class GridlineType(IntEnum):
        Minor = 0
        Major = 1

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    def __init__(self, axisType: ChartAxisType, chart: 'DmlChart', document: DocumentBase, isChartEx: bool) -> None:
        self.__extensions: StringToObjDictionary[DmlExtension] = None
        self.__chart: 'DmlChart' = None
        self.__cross_axis: 'ChartAxis' = None
        self.__axis_type: ChartAxisType = 0
        self.__plot_area: 'DmlChartPlotArea' = None
        self.__series: 'list[ChartSeries]' = []
        self.__plot_area_target_rect: RectangleF = RectangleF()
        self.__is_percent_stacked: bool = False
        self.__is_stacked: bool = False
        self.__is_3_d: bool = False
        self.__is_2_d_surface: bool = False
        self.__format_code: str = None
        self.__title_internal: DmlChartTitle = None
        self.__title: ChartAxisTitle = None
        self.__has_title: bool = True
        self.__number_format: ChartNumberFormat = None
        self.__tick_labels: 'AxisTickLabels' = None
        self.__format: ChartFormat = None
        self.__chart_axis_pr: DmlChartAxisPr = None
        self.__direction: AxisDirection = 0
        self.__axis_type = axisType
        self.__chart = chart
        self.chart_axis_pr = DmlChartAxisPr(document, isChartEx)

    @property
    def ax_id(self) -> int:
        return int(self.__chart_axis_pr.get_property(DmlChartAxisAttrs.AxId))

    @ax_id.setter
    def ax_id(self, value: int) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.AxId, value)

    @property
    def ax_pos(self) -> AxisPosition:
        return AxisPosition(self.__chart_axis_pr.get_property(DmlChartAxisAttrs.AxPos))

    @ax_pos.setter
    def ax_pos(self, value: AxisPosition) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.AxPos, value)

    @property
    def axis_between_categories(self) -> bool:
        return self.cross_between == CrossBetween.Between

    @axis_between_categories.setter
    def axis_between_categories(self, value: bool) -> None:
        self.cross_between = CrossBetween.Between if value else CrossBetween.MidpointOfCategory

    @property
    def base_time_unit(self) -> AxisTimeUnit:
        return AxisTimeUnit(self.__chart_axis_pr.get_property(DmlChartAxisAttrs.BaseTimeUnit))

    @base_time_unit.setter
    def base_time_unit(self, value: AxisTimeUnit) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.BaseTimeUnit, value)

    @property
    def can_plot_area_overlap_labels(self) -> bool:
        tick_lbl_pos = self.__chart_axis_pr.get_direct_property(DmlChartAxisAttrs.TickLblPos)
        return (tick_lbl_pos is not None) and (AxisTickLabelPosition(tick_lbl_pos) == AxisTickLabelPosition.NextToAxis)

    @property
    def chart(self) -> 'DmlChart':
        return self.__chart

    @property
    def chart_axis_pr(self) -> DmlChartAxisPr:
        return self.__chart_axis_pr

    @chart_axis_pr.setter
    def chart_axis_pr(self, value: DmlChartAxisPr) -> None:
        self.__chart_axis_pr = value

    @property
    def chart_space(self) -> DmlChartSpace:
        return self.chart.chart_space

    @property
    def cross_ax(self) -> int:
        return int(self.__chart_axis_pr.get_property(DmlChartAxisAttrs.CrossAx))

    @cross_ax.setter
    def cross_ax(self, value: int) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.CrossAx, value)

    @property
    def cross_between(self) -> CrossBetween:
        return CrossBetween(self.__chart_axis_pr.get_property(DmlChartAxisAttrs.CrossBetween))

    @cross_between.setter
    def cross_between(self, value: CrossBetween) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.CrossBetween, value)

    @property
    def direction(self) -> AxisDirection:
        return self.__direction

    @direction.setter
    def direction(self, value: AxisDirection) -> None:
        self.__direction = value

    @property
    def document(self) -> DocumentBase:
        return self.chart.chart_space.dml.document

    def get_default_font_size_internal(self) -> int:
        return 9 if self.chart.chart_space.is_chart_ex else 10

    @property
    def is_2_d_surface(self) -> bool:
        return self.__is_2_d_surface

    @is_2_d_surface.setter
    def is_2_d_surface(self, value: bool) -> None:
        self.__is_2_d_surface = value

    @property
    def is_3_d(self) -> bool:
        return self.__is_3_d

    @is_3_d.setter
    def is_3_d(self, value: bool) -> None:
        self.__is_3_d = value

    @property
    def is_category(self) -> bool:
        return self.type_ == ChartAxisType.Category

    @property
    def is_fill_supported(self) -> bool:
        return not self.chart.chart_space.is_chart_ex

    @property
    def is_format_defined(self) -> bool:
        return self.__chart_axis_pr.is_property_specified(DmlChartAxisAttrs.SpPr) and not self.sp_pr.is_empty

    @property
    def is_inherited(self) -> bool:
        return False

    @property
    def is_percent_stacked(self) -> bool:
        return self.__is_percent_stacked

    @is_percent_stacked.setter
    def is_percent_stacked(self, value: bool) -> None:
        self.__is_percent_stacked = value

    @property
    def is_staked(self) -> bool:
        return self.__is_stacked

    @is_staked.setter
    def is_staked(self, value: bool) -> None:
        self.__is_stacked = value

    @property
    def lbl_algn(self) -> LabelAlignment:
        return LabelAlignment(self.__chart_axis_pr.get_property(DmlChartAxisAttrs.LblAlgn))

    @lbl_algn.setter
    def lbl_algn(self, value: LabelAlignment) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.LblAlgn, value)

    @property
    def major_tick_mark(self) -> AxisTickMark:
        return AxisTickMark(self.__chart_axis_pr.get_property(DmlChartAxisAttrs.MajorTickMark))

    @major_tick_mark.setter
    def major_tick_mark(self, value: AxisTickMark) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.MajorTickMark, value)

    @property
    def major_unit_pr(self) -> DoubleOrAutomatic:
        return self.__chart_axis_pr.get_property(DmlChartAxisAttrs.MajorUnit)

    @property
    def major_unit_scale(self) -> AxisTimeUnit:
        return AxisTimeUnit(self.__chart_axis_pr.get_property(DmlChartAxisAttrs.MajorUnitScale))

    @major_unit_scale.setter
    def major_unit_scale(self, value: AxisTimeUnit) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.MajorUnitScale, value)

    def materialize_sp_pr(self) -> None:
        if self.__chart_axis_pr.is_property_specified(DmlChartAxisAttrs.SpPr):
            return

        sp_pr = DmlChartSpPr()
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.SpPr, sp_pr)

    @property
    def minor_tick_mark(self) -> AxisTickMark:
        return AxisTickMark(self.__chart_axis_pr.get_property(DmlChartAxisAttrs.MinorTickMark))

    @minor_tick_mark.setter
    def minor_tick_mark(self, value: AxisTickMark) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.MinorTickMark, value)

    @property
    def minor_unit_pr(self) -> DoubleOrAutomatic:
        return self.__chart_axis_pr.get_property(DmlChartAxisAttrs.MinorUnit)

    @property
    def minor_unit_scale(self) -> AxisTimeUnit:
        return AxisTimeUnit(self.__chart_axis_pr.get_property(DmlChartAxisAttrs.MinorUnitScale))

    @minor_unit_scale.setter
    def minor_unit_scale(self, value: AxisTimeUnit) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.MinorUnitScale, value)

    @property
    def no_multi_lvl_lbl(self) -> bool:
        return bool(self.__chart_axis_pr.get_property(DmlChartAxisAttrs.NoMultiLvlLbl))

    @no_multi_lvl_lbl.setter
    def no_multi_lvl_lbl(self, value: bool) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.NoMultiLvlLbl, value)

    @property
    def plot_area(self) -> 'DmlChartPlotArea':
        return self.__plot_area

    @plot_area.setter
    def plot_area(self, value: 'DmlChartPlotArea') -> None:
        self.__plot_area = value

    @property
    def series(self) -> 'list[ChartSeries]':
        return self.__series

    def set_chart(self, chart: 'DmlChart') -> None:
        self.__chart = chart

        for series in chart.series:
            self.series.append(series)

    def set_hidden_internal(self, value: bool) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.Hidden, value)

    def set_type(self, value: ChartAxisType) -> None:
        self.__axis_type = value

    @property
    def sp_pr(self) -> DmlChartSpPr:
        return self.__chart_axis_pr.get_property(DmlChartAxisAttrs.SpPr)

    @property
    def target_rectangle(self) -> RectangleF:
        return self.__plot_area_target_rect

    @target_rectangle.setter
    def target_rectangle(self, value: RectangleF) -> None:
        self.__plot_area_target_rect = value

    @property
    def theme_provider(self) -> IThemeProvider:
        return self.document.get_theme_internal()

    @property
    def tick_label_extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.__chart_axis_pr.get_property(DmlChartAxisAttrs.TickLblExtensions)

    @tick_label_extensions.setter
    def tick_label_extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.TickLblExtensions, value)

    @property
    def tick_mark_spacing(self) -> int:
        return int(self.__chart_axis_pr.get_property(DmlChartAxisAttrs.TickMarkSpacing))

    @tick_mark_spacing.setter
    def tick_mark_spacing(self, value: int) -> None:
        argumentutil.check_positive(value, "value")
        self.__chart_axis_pr.set_property(DmlChartAxisAttrs.TickMarkSpacing, value)

    @property
    def tick_mark_spacing_is_auto(self) -> bool:
        return self.__chart_axis_pr.get_direct_property(DmlChartAxisAttrs.TickMarkSpacing) is None

    @property
    def title(self) -> ChartAxisTitle:
        if self.__title is None:
            self.__title = ChartAxisTitle(self)

        return self.__title

    @property
    def type_(self) -> ChartAxisType:
        return self.__axis_type

    type = type_


from inspect import getattr_static as _static

ChartAxis.__init__ = _api.keywords(_static(ChartAxis, '__init__'), False, [['axisType', 'chart', 'document', 'isChartEx']])
