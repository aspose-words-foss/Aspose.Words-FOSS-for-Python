from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.charts.chartdatalabel_partial_part_1 import ChartDataLabel_partial_part_1
from aspose.words_foss.model.drawing.charts.chartdatalabel_partial_part_2 import ChartDataLabel_partial_part_2
from aspose.words_foss.model.drawing.charts.chartdatalabel_partial_part_3 import ChartDataLabel_partial_part_3
from aspose.words_foss.model.drawing.charts.core.ichartformatsource import IChartFormatSource
from aspose.words_foss.model.drawing.charts.core.ichartitemtextproperties import IChartItemTextProperties
from aspose.words_foss.model.drawing.charts.core.inumberformatprovider import INumberFormatProvider
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartdatalabellocationmode import ChartDataLabelLocationMode
    from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
    from aspose.words_foss.model.drawing.charts.chartnumberformat import ChartNumberFormat
    from aspose.words_foss.model.drawing.charts.chartshapetype import ChartShapeType
    from aspose.words_foss.model.drawing.charts.core.chartshapetypeutil import chart_shape_type_to_dml_preset_geom
    from aspose.words_foss.model.drawing.charts.core.chartshapetypeutil import preset_geometry_to_chart_shape_type
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr import DmlChartDataLabelPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartshapeproperties import DmlChartShapeProperties
    from aspose.words_foss.model.drawing.core.dml.geometries.dmlgeometry import DmlGeometry
    from aspose.words_foss.model.drawing.charts.core.simpletypes.layoutmode import LayoutMode
else:
    ChartDataLabelLocationMode = _lazy_import(globals(), 'ChartDataLabelLocationMode', 'aspose.words_foss.model.drawing.charts.chartdatalabellocationmode', 'ChartDataLabelLocationMode')
    ChartFormat = _lazy_import(globals(), 'ChartFormat', 'aspose.words_foss.model.drawing.charts.chartformat', 'ChartFormat')
    ChartNumberFormat = _lazy_import(globals(), 'ChartNumberFormat', 'aspose.words_foss.model.drawing.charts.chartnumberformat', 'ChartNumberFormat')
    ChartShapeType = _lazy_import(globals(), 'ChartShapeType', 'aspose.words_foss.model.drawing.charts.chartshapetype', 'ChartShapeType')
    chart_shape_type_to_dml_preset_geom = _lazy_import(globals(), 'chart_shape_type_to_dml_preset_geom', 'aspose.words_foss.model.drawing.charts.core.chartshapetypeutil', 'chart_shape_type_to_dml_preset_geom')
    preset_geometry_to_chart_shape_type = _lazy_import(globals(), 'preset_geometry_to_chart_shape_type', 'aspose.words_foss.model.drawing.charts.core.chartshapetypeutil', 'preset_geometry_to_chart_shape_type')
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartDataLabelPr = _lazy_import(globals(), 'DmlChartDataLabelPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr', 'DmlChartDataLabelPr')
    DmlChartShapeProperties = _lazy_import(globals(), 'DmlChartShapeProperties', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartshapeproperties', 'DmlChartShapeProperties')
    DmlGeometry = _lazy_import(globals(), 'DmlGeometry', 'aspose.words_foss.model.drawing.core.dml.geometries.dmlgeometry', 'DmlGeometry')
    LayoutMode = _lazy_import(globals(), 'LayoutMode', 'aspose.words_foss.model.drawing.charts.core.simpletypes.layoutmode', 'LayoutMode')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmanuallayout import DmlChartManualLayout
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.text.font import Font


class ChartDataLabel(
    ChartDataLabel_partial_part_1,
    ChartDataLabel_partial_part_2,
    ChartDataLabel_partial_part_3,
    INumberFormatProvider,
    IChartItemTextProperties,
    IChartFormatSource,
):

    def __init__(self, parentPr: DmlChartDataLabelPr, series: ChartSeries) -> None:
        self.__layout: DmlChartManualLayout = None
        self.__label_pr: DmlChartDataLabelPr = DmlChartDataLabelPr(
            parentPr, series.chart if series is not None else None
        )
        self.__tx: DmlChartTx = None
        self.__tx_pr: DmlChartTxPr = None
        self.__sp_pr: DmlChartSpPr = None
        self.__series: ChartSeries = series
        self.__number_format: ChartNumberFormat = None
        self.__font: Font = None
        self.__format: ChartFormat = None
        self.__series_element_index: int = 0

    @property
    def chart(self) -> DmlChart:
        return self.__series.chart if self.__series is not None else None

    def clear_format(self) -> None:
        index = self.index
        self.__label_pr.clear()
        self.index = index

    @property
    def collection_tx_pr(self) -> DmlChartTxPr:
        return self.__series.data_labels.tx_pr if self.__series is not None else None

    @property
    def format(self) -> ChartFormat:
        if self.__format is None:
            self.__format = ChartFormat(self)
        return self.__format

    @property
    def index(self) -> int:
        return int(self.__label_pr.get_property(DmlChartDataLabelAttrs.Idx))

    @index.setter
    def index(self, value: int) -> None:
        self.__label_pr.set_property(DmlChartDataLabelAttrs.Idx, value)

    @property
    def is_fill_supported(self) -> bool:
        return True

    @property
    def label_pr(self) -> DmlChartDataLabelPr:
        return self.__label_pr

    @staticmethod
    def layout_mode_to_location_mode(value: LayoutMode) -> ChartDataLabelLocationMode:
        if value == LayoutMode.Edge:
            return ChartDataLabelLocationMode.Absolute
        return ChartDataLabelLocationMode.Offset

    @staticmethod
    def location_mode_to_layout_mode(value: ChartDataLabelLocationMode) -> LayoutMode:
        if value == ChartDataLabelLocationMode.Absolute:
            return LayoutMode.Edge
        return LayoutMode.Factor

    @property
    def number_format(self) -> ChartNumberFormat:
        if self.__number_format is None:
            self.__number_format = ChartNumberFormat(self, self.chart)
        return self.__number_format

    @property
    def series_element_index(self) -> int:
        return self.__series_element_index

    @series_element_index.setter
    def series_element_index(self, value: int) -> None:
        self.__series_element_index = value

    def set_series(self, series: ChartSeries) -> None:
        self.__series = series

    @property
    def shape_type(self) -> ChartShapeType:
        shape_pr = self.__label_pr.get_property(DmlChartDataLabelAttrs.ShapePr)
        if shape_pr is not None and shape_pr.geometry is not None:
            return preset_geometry_to_chart_shape_type(shape_pr.geometry.preset_name)
        return ChartShapeType.Default

    @shape_type.setter
    def shape_type(self, value: ChartShapeType) -> None:
        if self.shape_type == value:
            return

        if self.__series.data_labels.shape_type == value:
            self.__label_pr.remove_extension_property(DmlChartDataLabelAttrs.ShapePr)
            return

        shape_pr = self.__label_pr.get_extension_property(DmlChartDataLabelAttrs.ShapePr)
        if shape_pr is None:
            shape_pr = DmlChartShapeProperties()
            self.__label_pr.set_extension_property(DmlChartDataLabelAttrs.ShapePr, shape_pr)

        if value == ChartShapeType.Default:
            shape_pr.geometry = None
        else:
            if shape_pr.geometry is None:
                shape_pr.geometry = DmlGeometry()
            shape_pr.geometry.preset_name = chart_shape_type_to_dml_preset_geom(value)

    @property
    def show_data_labels_range(self) -> bool:
        return bool(self.__label_pr.get_property(DmlChartDataLabelAttrs.ShowDataLabelsRange))

    @show_data_labels_range.setter
    def show_data_labels_range(self, value: bool) -> None:
        self.__label_pr.set_extension_property(DmlChartDataLabelAttrs.ShowDataLabelsRange, value)
        # When the property is defined, UniqueId extension is required.
        self.__label_pr.create_unique_id_extension_if_none()

    @property
    def show_leader_lines(self) -> bool:
        return bool(self.__label_pr.get_property(DmlChartDataLabelAttrs.ShowLeaderLines))

    @show_leader_lines.setter
    def show_leader_lines(self, value: bool) -> None:
        self.__label_pr.set_property(DmlChartDataLabelAttrs.ShowLeaderLines, value)

    @property
    def show_percentage(self) -> bool:
        return bool(self.__label_pr.get_property(DmlChartDataLabelAttrs.ShowPercent))

    @show_percentage.setter
    def show_percentage(self, value: bool) -> None:
        self.__label_pr.set_property(DmlChartDataLabelAttrs.ShowPercent, value)

    @property
    def show_series_name(self) -> bool:
        return bool(self.__label_pr.get_property(DmlChartDataLabelAttrs.ShowSerName))

    @show_series_name.setter
    def show_series_name(self, value: bool) -> None:
        self.__label_pr.set_property(DmlChartDataLabelAttrs.ShowSerName, value)

    @property
    def show_value(self) -> bool:
        return bool(self.__label_pr.get_property(DmlChartDataLabelAttrs.ShowVal))

    @show_value.setter
    def show_value(self, value: bool) -> None:
        self.__label_pr.set_property(DmlChartDataLabelAttrs.ShowVal, value)


from inspect import getattr_static as _static

ChartDataLabel.__init__ = _api.keywords(_static(ChartDataLabel, '__init__'), False, [['parentPr', 'series']])
