from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
from aspose.words_foss.model.drawing.core.dml.idmlcommonshapeprsource import IDmlCommonShapePrSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.chartstyle import ChartStyle
    from aspose.words_foss.model.drawing.charts.core.chartstyleresolver import get_style_id
    from aspose.words_foss.model.drawing.charts.charttype import ChartType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartcolormapoverride import DmlChartColorMapOverride
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstyle import DmlChartColorStyle
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatacollection import DmlChartDataCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartformatoverride import DmlChartFormatOverride
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpivotsource import DmlChartPivotSource
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartprotection import DmlChartProtection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem import DmlChartStyleItem
    from aspose.words_foss.model.drawing.charts.core.dmlchartutil import series_type_to_chart_type
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
    from aspose.words_foss.model.drawing.ole.core.iembeddedobject import IEmbeddedObject
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.themes.theme import Theme
else:
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    get_style_id = _lazy_import(globals(), 'get_style_id', 'aspose.words_foss.model.drawing.charts.core.chartstyleresolver', 'get_style_id')
    DmlChartDataCollection = _lazy_import(globals(), 'DmlChartDataCollection', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatacollection', 'DmlChartDataCollection')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')
    series_type_to_chart_type = _lazy_import(globals(), 'series_type_to_chart_type', 'aspose.words_foss.model.drawing.charts.core.dmlchartutil', 'series_type_to_chart_type')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')


class DmlChartSpace(DmlNode, IDmlCommonShapePrSource):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, isChartEx: bool, /) -> None: ...
    def __init__(self, isChartEx: bool = ..., /) -> None:
        if isChartEx is ...:
            isChartEx = False
        super().__init__()
        self.__ext_lst: StringToObjDictionary[DmlExtension] = None
        self.__chart_external_data: list[int] = None
        self.__auto_update: bool = True
        self.__color_map_override: DmlChartColorMapOverride = None
        self.__chart_format: "DmlChartFormat" = None
        self.__date_1904: bool = False
        self.__lang: str = None
        self.__pivot_source: DmlChartPivotSource = None
        self.__protection: DmlChartProtection = None
        self.__rounded_corners: bool = False
        self.__sp_pr: DmlChartSpPr = None
        self.__style_index: int = 2
        self.__word_2010_style: int = -2147483648
        self.__tx_pr: DmlChartTxPr = None
        self.__is_chart_ex: bool = isChartEx
        self.__linked_data: str = None
        self.__theme_override: Theme = None
        self.__color_style: DmlChartColorStyle = None
        self.__dml_chart_style: "DmlChartStyle" = None
        self.__data: DmlChartDataCollection = None
        self.__format_overrides: list[DmlChartFormatOverride] = None
        self.__embedded_data: IEmbeddedObject = None

    @property
    def alternative_text(self) -> str:
        return super().alternative_text if self.dml.is_top_level else ""

    @alternative_text.setter
    def alternative_text(self, value: str) -> None:
        if self.dml.is_top_level:
            DmlNode.alternative_text.fset(self, value)

    @overload
    def apply_chart_style(self, series: "ChartSeries", /) -> None: ...
    @overload
    def apply_chart_style(self, dataLabels: "ChartDataLabelCollection", /) -> None: ...
    @overload
    def apply_chart_style(self, axis: "ChartAxis", /) -> None: ...
    @overload
    def apply_chart_style(self, legend: "ChartLegend", /) -> None: ...
    @overload
    def apply_chart_style(self, dataTable: "ChartDataTable", /) -> None: ...
    @overload
    def apply_chart_style(self, txPr: DmlChartTxPr, styleItem: DmlChartStyleItem, /) -> None: ...
    @overload
    def apply_chart_style(self, marker: "ChartMarker", seriesIndex: int, /) -> None: ...
    def apply_chart_style(self, series: "ChartSeries | ChartDataLabelCollection | ChartAxis | ChartLegend | ChartDataTable | DmlChartTxPr | ChartMarker", styleItem: DmlChartStyleItem | int = ..., /) -> None:
        if self.__dml_chart_style is None:
            return
        from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier
        style_applier = ChartStyleApplier(self)
        if styleItem is ...:
            style_applier.apply_style(series)
        else:
            style_applier.apply_style(series, styleItem)

    def apply_chart_style_to_axis_title(self, axis: "ChartAxis") -> None:
        if self.__dml_chart_style is None:
            return
        from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier
        style_applier = ChartStyleApplier(self)
        style_applier.apply_style_to_axis_title(axis)

    def apply_chart_style_to_chart_title(self) -> None:
        if self.__dml_chart_style is None:
            return
        from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier
        style_applier = ChartStyleApplier(self)
        style_applier.apply_style_to_chart_title()

    @property
    def aspect_ratio_locked(self) -> bool:
        return self.dml.is_top_level and super().aspect_ratio_locked

    @aspect_ratio_locked.setter
    def aspect_ratio_locked(self, value: bool) -> None:
        if self.dml.is_top_level:
            DmlNode.aspect_ratio_locked.fset(self, value)

    @property
    def auto_update(self) -> bool:
        return self.__auto_update

    @auto_update.setter
    def auto_update(self, value: bool) -> None:
        self.__auto_update = value

    @property
    def chart_external_data(self) -> list[int]:
        return self.__chart_external_data

    @chart_external_data.setter
    def chart_external_data(self, value: list[int]) -> None:
        self.__chart_external_data = value

    @property
    def chart_format(self) -> "DmlChartFormat":
        return self.__chart_format

    @chart_format.setter
    def chart_format(self, value: "DmlChartFormat") -> None:
        value.set_chart_space(self)
        self.__chart_format = value

    @property
    def charts(self) -> "list[DmlChart]":
        return self.__chart_format.plot_area.charts

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener) -> DmlNode:
        # Probably we should set mEmbeddedData data to null here. It seems we do the same for embedded ole objects in shapes.
        lhs = super().clone(isCloneChildren, cloningListener)

        if self.__chart_format is not None:
            lhs.chart_format = self.__chart_format.clone()
            lhs.chart_format.set_chart_space(lhs)

        if self.__sp_pr is not None:
            lhs.__sp_pr = self.__sp_pr.clone()

        if self.__pivot_source is not None:
            lhs.__pivot_source = self.__pivot_source.clone()

        if self.__protection is not None:
            lhs.__protection = self.__protection.clone()

        if self.__tx_pr is not None:
            lhs.__tx_pr = self.__tx_pr.clone()

        if self.__theme_override is not None:
            lhs.__theme_override = self.__theme_override.clone()

        if self.__color_map_override is not None:
            lhs.__color_map_override = self.__color_map_override.clone()

        if self.__color_style is not None:
            lhs.__color_style = self.__color_style.clone()

        if self.__dml_chart_style is not None:
            lhs.__dml_chart_style = self.__dml_chart_style.clone()

        if self.__data is not None:
            lhs.__data = self.__data.clone()

        if self.__format_overrides is not None:
            lhs.__format_overrides = []
            for item in self.__format_overrides:
                lhs.__format_overrides.append(item.clone())

        if self.__ext_lst is not None:
            lhs.__ext_lst = StringToObjDictionary()
            for ext in self.__ext_lst.values:
                cloned = ext.clone()
                lhs.__ext_lst[cloned.uri] = cloned

        return lhs

    @property
    def color_map_override(self) -> DmlChartColorMapOverride:
        return self.__color_map_override

    @color_map_override.setter
    def color_map_override(self, value: DmlChartColorMapOverride) -> None:
        self.__color_map_override = value

    @property
    def color_style(self) -> DmlChartColorStyle:
        return self.__color_style

    @color_style.setter
    def color_style(self, value: DmlChartColorStyle) -> None:
        self.__color_style = value

    @property
    def data(self) -> DmlChartDataCollection:
        if self.__data is None:
            self.__data = DmlChartDataCollection()
        return self.__data

    @property
    def date_1904(self) -> bool:
        return self.__date_1904

    @date_1904.setter
    def date_1904(self, value: bool) -> None:
        self.__date_1904 = value

    @property
    def dml_chart_style(self) -> "DmlChartStyle":
        return self.__dml_chart_style

    @dml_chart_style.setter
    def dml_chart_style(self, value: "DmlChartStyle") -> None:
        self.__dml_chart_style = value

    @property
    def dml_node_type(self) -> DmlNodeType:
        return DmlNodeType.ChartEx if self.__is_chart_ex else DmlNodeType.Chart

    @property
    def embedded_data(self) -> IEmbeddedObject:
        return self.__embedded_data

    @embedded_data.setter
    def embedded_data(self, value: IEmbeddedObject) -> None:
        self.__embedded_data = value

    @property
    def fill(self) -> DmlFill:
        return self.sp_pr.fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.sp_pr.fill = value

    @property
    def first_chart(self) -> "DmlChart":
        return self.__chart_format.plot_area.first_chart

    @property
    def format_overrides(self) -> list[DmlChartFormatOverride]:
        if self.__format_overrides is None:
            self.__format_overrides = []
        return self.__format_overrides

    @property
    def has_external_data(self) -> bool:
        return (self.embedded_data is not None) or (self.linked_data is not None)

    @property
    def hidden(self) -> bool:
        return self.dml.is_top_level and super().hidden

    @hidden.setter
    def hidden(self, value: bool) -> None:
        # Probably chart always placed into the "graphic frame" i.e. needs a container in which to be displayed.
        if self.dml.is_top_level:
            DmlNode.hidden.fset(self, value)

    @property
    def is_chart_ex(self) -> bool:
        return self.__is_chart_ex

    @property
    def is_word_2007_or_lower(self) -> bool:
        doc = self.dml.document
        return (doc is not None) and doc.built_in_document_properties.is_word_2007_or_lower

    @property
    def lang(self) -> str:
        return self.__lang

    @lang.setter
    def lang(self, value: str) -> None:
        self.__lang = value

    @property
    def linked_data(self) -> str:
        return self.__linked_data

    @linked_data.setter
    def linked_data(self, value: str) -> None:
        self.__linked_data = value

    @property
    def name(self) -> str:
        return super().name if self.dml.is_top_level else ""

    @name.setter
    def name(self, value: str) -> None:
        if self.dml.is_top_level:
            DmlNode.name.fset(self, value)

    @property
    def outline(self) -> DmlOutline:
        return self.sp_pr.outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.sp_pr.outline = value

    @property
    def pivot_source(self) -> DmlChartPivotSource:
        return self.__pivot_source

    @pivot_source.setter
    def pivot_source(self, value: DmlChartPivotSource) -> None:
        self.__pivot_source = value

    @property
    def protection(self) -> DmlChartProtection:
        return self.__protection

    @protection.setter
    def protection(self, value: DmlChartProtection) -> None:
        self.__protection = value

    def remove_external_data_linkage(self) -> None:
        # Just remove embedded document or link to a file, but keep reference formulas like '<c:f>Sheet1!$B$1</c:f>'
        # to preserve structure of XLSX file if possible.
        self.embedded_data = None
        self.__linked_data = None

    @property
    def rounded_corners(self) -> bool:
        return self.__rounded_corners

    @rounded_corners.setter
    def rounded_corners(self, value: bool) -> None:
        self.__rounded_corners = value

    @overload
    def set_chart_style(self, chartStyle: ChartStyle, /) -> None: ...
    @overload
    def set_chart_style(self, chartStyle: ChartStyle, chartType: ChartType, apply: bool, /) -> None: ...
    def set_chart_style(self, chartStyle: ChartStyle, chartType: ChartType = ..., apply: bool = ..., /) -> None:
        if chartType is ...:
            series_type = ChartSeriesType(-1)
            first_chart = self.first_chart
            if first_chart is not None:
                if first_chart.series.count > 0:
                    series_type = first_chart.series[0].series_type
                else:
                    series_type = first_chart.series_type
            chartType = series_type_to_chart_type(series_type)
            apply = True

        style_id = get_style_id(chartType, chartStyle)
        from aspose.words_foss.rw.docx.reader import presetchartreader
        self.__dml_chart_style = presetchartreader.read_chart_style(style_id, self.dml.document)

        if apply:
            from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier
            style_applier = ChartStyleApplier(self)
            style_applier.apply_style()

    @property
    def sp_pr(self) -> DmlChartSpPr:
        if self.__sp_pr is None:
            self.__sp_pr = DmlChartSpPr()
        return self.__sp_pr

    @property
    def style(self) -> DmlShapeStyle:
        # Currently only index of the ShapeStyle is stored in the model, to preserve it during
        # open/save, please see StyleIndex property.
        # That is why null is always returned.
        return None

    @style.setter
    def style(self, value: DmlShapeStyle) -> None:
        # Do nothing.
        pass

    @property
    def style_index(self) -> int:
        return self.__style_index

    @style_index.setter
    def style_index(self, value: int) -> None:
        if 1 <= value <= 48:
            self.__style_index = value

    @property
    def theme_override(self) -> Theme:
        return self.__theme_override

    @theme_override.setter
    def theme_override(self, value: Theme) -> None:
        self.__theme_override = value

    @property
    def title(self) -> str:
        return super().title if self.dml.is_top_level else ""

    @title.setter
    def title(self, value: str) -> None:
        if self.dml.is_top_level:
            DmlNode.title.fset(self, value)

    @property
    def tx_pr(self) -> DmlChartTxPr:
        if self.__tx_pr is None:
            self.__tx_pr = DmlChartTxPr()
        return self.__tx_pr

    @tx_pr.setter
    def tx_pr(self, value: DmlChartTxPr) -> None:
        self.__tx_pr = value

    @property
    def use_word_2010_style(self) -> bool:
        return self.word_2010_style > 0 or self.is_chart_ex

    @property
    def word_2010_style(self) -> int:
        return self.__word_2010_style

    @word_2010_style.setter
    def word_2010_style(self, value: int) -> None:
        self.__word_2010_style = value