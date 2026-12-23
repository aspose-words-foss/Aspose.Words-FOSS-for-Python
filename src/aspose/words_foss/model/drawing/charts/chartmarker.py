from __future__ import annotations

import copy
from typing import Any, overload

from aspose.words_foss.model.drawing.charts.core.ichartformatsource import IChartFormatSource
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.images import imageutil
    from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
    from aspose.words_foss.model.drawing.charts.chartshapetype import ChartShapeType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerattr import DmlChartMarkerAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerpr import DmlChartMarkerPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from dotnet.drawing import PointF
    from dotnet.drawing import RectangleF
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.charts.markersymbol import MarkerSymbol
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    ChartFormat = _lazy_import(globals(), 'ChartFormat', 'aspose.words_foss.model.drawing.charts.chartformat', 'ChartFormat')
    ChartShapeType = _lazy_import(globals(), 'ChartShapeType', 'aspose.words_foss.model.drawing.charts.chartshapetype', 'ChartShapeType')
    DmlBlipFill = _lazy_import(globals(), 'DmlBlipFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill', 'DmlBlipFill')
    DmlChart = _lazy_import(globals(), 'DmlChart', 'aspose.words_foss.model.drawing.charts.core.dmlchart', 'DmlChart')
    DmlChartMarkerAttr = _lazy_import(globals(), 'DmlChartMarkerAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerattr', 'DmlChartMarkerAttr')
    DmlChartMarkerPr = _lazy_import(globals(), 'DmlChartMarkerPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerpr', 'DmlChartMarkerPr')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MarkerSymbol = _lazy_import(globals(), 'MarkerSymbol', 'aspose.words_foss.model.drawing.charts.markersymbol', 'MarkerSymbol')


class ChartMarker(IChartFormatSource):
    DefaultMarkerSize: int = 7

    @overload
    def __init__(self, chart: DmlChart, /) -> None: ...
    @overload
    def __init__(self, themeProvider: IThemeProvider, /) -> None: ...
    def __init__(self, chart: DmlChart | IThemeProvider, /) -> None:
        self.__marker_pr: DmlChartMarkerPr = DmlChartMarkerPr()
        self.__format: ChartFormat | None = None
        self.__theme_provider: IThemeProvider | None = None
        self.__chart: DmlChart | None = None
        if isinstance(chart, DmlChart):
            self.__theme_provider = chart.document.get_theme_internal()
            self.__chart = chart
        else:
            self.__theme_provider = chart

    def clone(self) -> ChartMarker:
        lhs = copy.copy(self)
        lhs.__marker_pr = self.__marker_pr.clone()
        lhs.__format = None
        return lhs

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

    @overload
    def get_marker_bounds(self, center: PointF, specialSize: float, /) -> RectangleF: ...
    @overload
    def get_marker_bounds(self, center: PointF, /) -> RectangleF: ...
    def get_marker_bounds(self, center: PointF, specialSize: float = ..., /) -> RectangleF:
        if specialSize is ...:
            specialSize = 0
        if self.symbol == MarkerSymbol.Picture and self.is_rendered:
            fill = self.sp_pr.fill
            blip_fill = fill if isinstance(fill, DmlBlipFill) else None
            image_size = imageutil.get_image_size(blip_fill.image_bytes)
            width = image_size.width_emus
            height = image_size.height_emus
            half_width = abs(width) // 2 if width >= 0 else -(abs(width) // 2)
            half_height = abs(height) // 2 if height >= 0 else -(abs(height) // 2)
            bounding_box = RectangleF(
                center.x - half_width,
                center.y - half_height,
                width,
                height,
            )
        else:
            size = convertutilcore.point_to_emu(
                self.size if mathutil.is_zero(specialSize) else specialSize
            )
            bounding_box = RectangleF(
                center.x - size / 2,
                center.y - size / 2,
                size,
                size,
            )
        return bounding_box

    @property
    def has_non_default_formatting(self) -> bool:
        return self.__marker_pr.has_non_default_formatting

    @property
    def is_default_size(self) -> bool:
        # False means that size is not set and default size must be used.
        return not self.__marker_pr.is_property_specified(DmlChartMarkerAttr.Size)

    @property
    def is_fill_supported(self) -> bool:
        return True

    @property
    def is_format_defined(self) -> bool:
        return self.__marker_pr.is_property_specified(DmlChartMarkerAttr.SpPr) and not self.sp_pr.is_empty

    @property
    def is_rendered(self) -> bool:
        if self.symbol == MarkerSymbol.Picture:
            fill = self.sp_pr.fill
            blip_fill = fill if isinstance(fill, DmlBlipFill) else None
            # WORDSNET-20219 If "picture" is specified as a marker symbol, but there is no image file, then
            # MS Word does not render markers.
            return (
                blip_fill is not None
                and blip_fill.image_bytes is not None
                and len(blip_fill.image_bytes) != 0
            )

        # If the marker symbol is "None" do not render it.
        return self.symbol != MarkerSymbol.None_

    @property
    def marker_pr(self) -> DmlChartMarkerPr:
        return self.__marker_pr

    def materialize_sp_pr(self) -> None:
        # This un-links marker SpPr from SpPr of series. Do it only on changing properties, not on reading, for
        # the behavior to not depend on a fact whether a customer has read ChartFormat properties or hasn't.
        if self.__marker_pr.is_property_specified(DmlChartMarkerAttr.SpPr):
            return

        parent_sp_pr = self.__marker_pr.get_property(DmlChartMarkerAttr.SpPr)
        sp_pr = parent_sp_pr.clone() if parent_sp_pr is not None else DmlChartSpPr()
        self.__marker_pr.set_property(DmlChartMarkerAttr.SpPr, sp_pr)

    @property
    def outline(self) -> DmlOutline:
        return self.sp_pr.outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.sp_pr.outline = value

    def set_symbol_internal(self, value: Any) -> None:
        self.__marker_pr.set_property(DmlChartMarkerAttr.Symbol, value)

    @property
    def shape_type(self) -> ChartShapeType:
        return ChartShapeType.Default

    @shape_type.setter
    def shape_type(self, value: ChartShapeType) -> None:
        if value != ChartShapeType.Default:
            raise InvalidOperationException("Cannot change the shape type of this chart element.")

    @property
    def size(self) -> int:
        return int(self.__marker_pr.get_property(DmlChartMarkerAttr.Size))

    @size.setter
    def size(self, value: int) -> None:
        # Value cannot be less than 2 and more than 72
        if 2 <= value <= 72:
            self.__marker_pr.set_property(DmlChartMarkerAttr.Size, value)
        else:
            raise ArgumentException("Marker size has to be in range from 2 to 72.")

    @property
    def sp_pr(self) -> DmlChartSpPr:
        return self.__marker_pr.get_property(DmlChartMarkerAttr.SpPr)

    @property
    def symbol(self) -> Any:
        return MarkerSymbol(self.__marker_pr.get_property(DmlChartMarkerAttr.Symbol))

    @symbol.setter
    def symbol(self, value: Any) -> None:
        need_apply_style = self.symbol == MarkerSymbol.None_ and value != MarkerSymbol.None_
        self.set_symbol_internal(value)

        if need_apply_style and self.__chart is not None:
            series_index = 0
            series = self.__chart.series
            for i in range(series.count):
                if series[i].marker is self:
                    series_index = i
                    break

            self.__chart.chart_space.apply_chart_style(self, series_index)

            if value != MarkerSymbol.Default:
                self.set_symbol_internal(value)

    @property
    def theme_provider(self) -> IThemeProvider:
        return self.__theme_provider


from inspect import getattr_static as _static

ChartMarker.__init__ = _api.keywords(_static(ChartMarker, '__init__'), False, [['chart'], ['themeProvider']])
