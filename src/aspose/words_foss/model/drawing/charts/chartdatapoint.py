from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.charts.ichartdatapoint import IChartDataPoint
from aspose.words_foss.model.drawing.charts.core.ichartformatsource import IChartFormatSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
    from aspose.words_foss.model.drawing.charts.chartmarker import ChartMarker
    from aspose.words_foss.model.drawing.charts.chartshapetype import ChartShapeType
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr import DmlChartDataPointAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointpr import DmlChartDataPointPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpictureoptions import DmlChartPictureOptions
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ChartFormat = _lazy_import(globals(), 'ChartFormat', 'aspose.words_foss.model.drawing.charts.chartformat', 'ChartFormat')
    ChartMarker = _lazy_import(globals(), 'ChartMarker', 'aspose.words_foss.model.drawing.charts.chartmarker', 'ChartMarker')
    ChartShapeType = _lazy_import(globals(), 'ChartShapeType', 'aspose.words_foss.model.drawing.charts.chartshapetype', 'ChartShapeType')
    DmlChartDataPointAttr = _lazy_import(globals(), 'DmlChartDataPointAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr', 'DmlChartDataPointAttr')
    DmlChartDataPointPr = _lazy_import(globals(), 'DmlChartDataPointPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointpr', 'DmlChartDataPointPr')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class ChartDataPoint(IChartDataPoint, IChartFormatSource):
    def __init__(self, chart: DmlChart) -> None:
        self.__chart: DmlChart = chart
        document = chart.document if chart is not None else None
        self.__point_pr: DmlChartDataPointPr = DmlChartDataPointPr(document)
        self.__sp_pr: DmlChartSpPr = None
        self.__marker: ChartMarker = None
        self.__format: ChartFormat = None

    @property
    def bubble_3_d(self) -> bool:
        return self.__point_pr.get_property(DmlChartDataPointAttr.Bubble3D)

    @bubble_3_d.setter
    def bubble_3_d(self, value: bool) -> None:
        if self.__chart.chart_type == DmlChartType.BubbleChart:
            self.__point_pr.set_property(DmlChartDataPointAttr.Bubble3D, value)
        else:
            self.__chart.warn(
                WarningType.MinorFormattingLoss,
                "Bubble3D is not supported by this type of chart, value will not be set.")

    @property
    def chart(self) -> DmlChart:
        return self.__chart

    def clear_format(self) -> None:
        index = self.index
        self.__point_pr.clear()
        self.index = index
        if self.__marker is not None:
            self.__marker.marker_pr.clear()
            self.__point_pr.set_property(DmlChartDataPointAttr.Marker, self.__marker)

    def clone(self) -> ChartDataPoint:
        lhs: ChartDataPoint = copy.copy(self)
        if self.__point_pr is not None:
            lhs.__point_pr = self.__point_pr.clone()
        if self.__sp_pr is not None:
            lhs.__sp_pr = lhs.__point_pr.get_property(DmlChartDataPointAttr.SpPr)
        if self.__marker is not None:
            lhs.__marker = lhs.__point_pr.get_property(DmlChartDataPointAttr.Marker)
        lhs.__format = None
        return lhs

    def copy_format_from(self, dataPoint: ChartDataPoint) -> None:
        if self is dataPoint:
            return
        index = self.index
        self.__point_pr = dataPoint.point_pr.clone()
        self.index = index
        self.__sp_pr = self.__point_pr.get_direct_property(DmlChartDataPointAttr.SpPr)
        self.__marker = self.__point_pr.get_direct_property(DmlChartDataPointAttr.Marker)
        self.__format = None

    @property
    def explosion(self) -> int:
        return self.__point_pr.get_property(DmlChartDataPointAttr.Explosion)

    @explosion.setter
    def explosion(self, value: int) -> None:
        if self.__chart.is_pie_chart:
            self.__point_pr.set_property(DmlChartDataPointAttr.Explosion, value)
        else:
            self.__chart.warn(
                WarningType.MinorFormattingLoss,
                "Explosion is not supported by this type of chart, value will not be set.")

    @property
    def fill(self) -> DmlFill:
        return self.sp_pr.fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.sp_pr.fill = value

    @property
    def format(self) -> ChartFormat:
        if self.__format is None:
            self.__format = ChartFormat(self)
        return self.__format

    @property
    def has_marker(self) -> bool:
        return self.__point_pr.is_property_specified(DmlChartDataPointAttr.Marker)

    @property
    def has_non_default_formatting(self) -> bool:
        return self.__point_pr.has_non_default_formatting

    @property
    def index(self) -> int:
        return self.__point_pr.get_property(DmlChartDataPointAttr.Index)

    @index.setter
    def index(self, value: int) -> None:
        self.__point_pr.set_property(DmlChartDataPointAttr.Index, value)

    @property
    def invert_if_negative(self) -> bool:
        return self.__point_pr.get_property(DmlChartDataPointAttr.InvertIfNegative)

    @invert_if_negative.setter
    def invert_if_negative(self, value: bool) -> None:
        self.__point_pr.set_property(DmlChartDataPointAttr.InvertIfNegative, value)

    @property
    def is_fill_supported(self) -> bool:
        return True

    @property
    def is_format_defined(self) -> bool:
        return (self.__point_pr.is_property_specified(DmlChartDataPointAttr.SpPr)
                and not self.sp_pr.is_empty)

    @property
    def marker(self) -> ChartMarker:
        if self.__marker is None:
            self.__marker = self.__point_pr.get_direct_property(DmlChartDataPointAttr.Marker)
        if self.__marker is None:
            self.set_marker(ChartMarker(self.__chart))
        return self.__marker

    def materialize_sp_pr(self) -> None:
        # Un-links the data point SpPr from the series default; done only on change, not on read.
        if self.__point_pr.is_property_specified(DmlChartDataPointAttr.SpPr):
            return
        parent_sp_pr = self.__point_pr.get_property(DmlChartDataPointAttr.SpPr)
        sp_pr = parent_sp_pr.clone() if parent_sp_pr is not None else DmlChartSpPr()
        self.set_sp_pr(sp_pr)

    def merge_format_from(self, dataPoint: ChartDataPoint) -> None:
        self.__point_pr.copy_direct_properties_from(dataPoint.point_pr)
        self.__sp_pr = self.__point_pr.get_direct_property(DmlChartDataPointAttr.SpPr)
        self.__marker = self.__point_pr.get_direct_property(DmlChartDataPointAttr.Marker)

    @property
    def outline(self) -> DmlOutline:
        return self.sp_pr.outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.sp_pr.outline = value

    @property
    def picture_options(self) -> DmlChartPictureOptions:
        return self.__point_pr.get_property(DmlChartDataPointAttr.PictureOptions)

    @property
    def point_pr(self) -> DmlChartDataPointPr:
        return self.__point_pr

    def set_chart(self, chart: DmlChart) -> None:
        self.__chart = chart

    def set_marker(self, marker: ChartMarker) -> None:
        self.__marker = marker
        self.__point_pr.set_property(DmlChartDataPointAttr.Marker, self.__marker)

    def set_parent(self, parent: ChartDataPoint) -> None:
        self.__point_pr.set_parent(parent.point_pr)

    def set_sp_pr(self, spPr: DmlChartSpPr) -> None:
        self.__sp_pr = spPr
        self.__point_pr.set_property(DmlChartDataPointAttr.SpPr, self.__sp_pr)

    @property
    def shape_type(self) -> ChartShapeType:
        return ChartShapeType.Default

    @shape_type.setter
    def shape_type(self, value: ChartShapeType) -> None:
        if value != ChartShapeType.Default:
            raise InvalidOperationException("Cannot change the shape type of this chart element.")

    @property
    def sp_pr(self) -> DmlChartSpPr:
        # Lazy initialization, as in the C# source: read the direct property, else create one.
        if self.__sp_pr is None:
            self.__sp_pr = self.__point_pr.get_property(DmlChartDataPointAttr.SpPr)
        if self.__sp_pr is None:
            self.set_sp_pr(DmlChartSpPr())
        return self.__sp_pr

    @property
    def theme_provider(self) -> IThemeProvider:
        return self.__chart.document.get_theme_internal()

    bubble_3d = bubble_3_d
