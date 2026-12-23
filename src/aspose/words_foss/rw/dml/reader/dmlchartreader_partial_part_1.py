from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.objtointdictionary import ObjToIntDictionary
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader
    from aspose.words_foss.model.drawing.charts.core.dmlchartplotarea import DmlChartPlotArea
    from aspose.words_foss.model.drawing.charts.core.dmlchartseriescollection import DmlChartSeriesCollection
    from aspose.words_foss.rw.dml.reader.dmlchartseriesreader import DmlChartSeriesReader
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartupdownbars import DmlChartUpDownBars
    from dotnet.exceptions import ArgumentException
else:
    ObjToIntDictionary = _lazy_import(globals(), 'ObjToIntDictionary', 'aspose.foundation.collections.auto.objtointdictionary', 'ObjToIntDictionary')
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartComplexTypesReader = _lazy_import(globals(), 'DmlChartComplexTypesReader', 'aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader', 'DmlChartComplexTypesReader')
    DmlChartSeriesReader = _lazy_import(globals(), 'DmlChartSeriesReader', 'aspose.words_foss.rw.dml.reader.dmlchartseriesreader', 'DmlChartSeriesReader')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlChartUpDownBars = _lazy_import(globals(), 'DmlChartUpDownBars', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartupdownbars', 'DmlChartUpDownBars')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


class DmlChartReader_partial_part_1:
    def build_chart(self, doc: DocumentBase) -> DmlChart:
        # dmlchartfactory_mod and dmlbubblechart_mod are written after this
        # group, so they are imported inside the function that needs them.
        from aspose.words_foss.model.drawing.charts.core import dmlchartfactory
        from aspose.words_foss.model.drawing.charts.core.dmlbubblechart import DmlBubbleChart

        tag_name = self.xml_reader.local_name
        chart_type = self.get_chart_type(tag_name)
        chart = dmlchartfactory.create_chart(chart_type)
        # WORDSNET-20873 The defaults depend on the document version.
        chart.document = doc

        while self.xml_reader.read_child(tag_name):
            local_name = self.xml_reader.local_name
            if local_name == "axId":
                chart.add_ax_id(self.xml_reader.read_int_attribute(0))
            elif local_name == "dLbls":
                chart.chart_pr.set_property(
                    DmlChartAttrs.DLbls,
                    DmlChartComplexTypesReader.read_chart_data_label_collection(
                        self._DmlChartReader__document_reader, chart, None))
            elif local_name == "dropLines":
                chart.chart_pr.set_property(DmlChartAttrs.IsDropLinesVisible, True)
                DmlChartComplexTypesReader.read_chart_sp_pr_container(
                    self._DmlChartReader__document_reader,
                    chart.chart_pr.get_property(DmlChartAttrs.DropLines))
            elif local_name == "ser":
                # WORDSNET-7285 Add series to the collection only if it is not empty.
                # It seems, MS Word ignores series with no data.
                series = DmlChartSeriesReader.build(
                    self._DmlChartReader__document_reader, chart, None)
                if series.value_count > 0:
                    chart.series.add_for_load(series)
            elif local_name == "varyColors":
                chart.chart_pr.set_property(
                    DmlChartAttrs.VaryColors, self.xml_reader.read_bool_attribute(True))
            elif local_name == "grouping":
                chart.chart_pr.grouping = dmlchartsenum.dml_to_grouping(
                    self.xml_reader.read_attribute(""))
            elif local_name == "gapDepth":
                chart.chart_pr.set_property(
                    DmlChartAttrs.GapDepth, self.xml_reader.read_int_attribute(150))
            elif local_name == "barDir":
                chart.chart_pr.set_property(
                    DmlChartAttrs.BarDir,
                    dmlchartsenum.dml_to_bar_direction(self.xml_reader.read_attribute("")))
            elif local_name == "gapWidth":
                chart.chart_pr.set_property(
                    DmlChartAttrs.GapWidth, self.xml_reader.read_int_attribute(150))
            elif local_name == "shape":
                chart.chart_pr.set_property(
                    DmlChartAttrs.Shape,
                    dmlchartsenum.dml_to_shape(self.xml_reader.read_attribute("")))
            elif local_name == "overlap":
                chart.chart_pr.set_property(
                    DmlChartAttrs.Overlap, self.xml_reader.read_int_attribute(0))
            elif local_name == "serLines":
                chart.chart_pr.set_property(DmlChartAttrs.ShowSerLine, True)
                DmlChartComplexTypesReader.read_chart_sp_pr_container(
                    self._DmlChartReader__document_reader,
                    chart.chart_pr.get_property(DmlChartAttrs.SerLines))
            elif local_name == "bubbleScale":
                chart.chart_pr.set_property(
                    DmlChartAttrs.BubbleScale, self.xml_reader.read_int_attribute(0))
            elif local_name == "showNegBubbles":
                chart.chart_pr.set_property(
                    DmlChartAttrs.ShowNegBubbles, self.xml_reader.read_bool_attribute(True))
            elif local_name == "sizeRepresents":
                chart.chart_pr.set_property(
                    DmlChartAttrs.SizeRepresents,
                    dmlchartsenum.dml_to_size_represents(self.xml_reader.read_attribute("")))
            elif local_name == "firstSliceAng":
                chart.chart_pr.set_property(
                    DmlChartAttrs.FirstSliceAng, self.xml_reader.read_int_attribute(0))
            elif local_name == "holeSize":
                chart.chart_pr.set_property(
                    DmlChartAttrs.HoleSize, self.xml_reader.read_int_attribute(10))
            elif local_name == "hiLowLines":
                chart.chart_pr.set_property(DmlChartAttrs.IsHiLowLinesVisible, True)
                DmlChartComplexTypesReader.read_chart_sp_pr_container(
                    self._DmlChartReader__document_reader,
                    chart.chart_pr.get_property(DmlChartAttrs.HiLowLines))
            elif local_name == "marker":
                chart.chart_pr.set_property(
                    DmlChartAttrs.ShowMarker, self.xml_reader.read_bool_attribute(True))
            elif local_name == "smooth":
                chart.chart_pr.set_property(
                    DmlChartAttrs.Smooth, self.xml_reader.read_bool_attribute(True))
            elif local_name == "upDownBars":
                up_down_bars = DmlChartUpDownBars()
                DmlChartComplexTypesReader.read_chart_up_down_bars(
                    self._DmlChartReader__document_reader, up_down_bars)
                chart.chart_pr.set_property(DmlChartAttrs.UpDownBars, up_down_bars)
            elif local_name == "custSplit":
                chart.chart_pr.set_property(
                    DmlChartAttrs.CustSplit,
                    DmlChartComplexTypesReader.read_chart_custom_split(self.xml_reader))
            elif local_name == "ofPieType":
                chart.chart_pr.of_pie_type = dmlchartsenum.dml_to_of_pie_type(
                    self.xml_reader.read_attribute(""))
            elif local_name == "secondPieSize":
                chart.chart_pr.set_property(
                    DmlChartAttrs.SecondPieSize, self.xml_reader.read_int_attribute(75))
            elif local_name == "splitPos":
                chart.chart_pr.set_property(
                    DmlChartAttrs.SplitPos, self.xml_reader.read_double_attribute(0.0))
            elif local_name == "splitType":
                chart.chart_pr.set_property(
                    DmlChartAttrs.SplitType,
                    dmlchartsenum.dml_to_split_type(self.xml_reader.read_attribute("")))
            elif local_name == "radarStyle":
                chart.chart_pr.set_property(
                    DmlChartAttrs.RadarStyle,
                    dmlchartsenum.dml_to_radar_style(self.xml_reader.read_attribute("")))
            elif local_name == "scatterStyle":
                chart.chart_pr.set_property(
                    DmlChartAttrs.ScatterStyle,
                    dmlchartsenum.dml_to_scatter_style(self.xml_reader.read_attribute("")))
            elif local_name == "bandFmts":
                DmlChartComplexTypesReader.read_chart_band_fmts(
                    self._DmlChartReader__document_reader,
                    chart.chart_pr.get_property(DmlChartAttrs.BandFmts))
            elif local_name == "wireframe":
                chart.chart_pr.set_property(
                    DmlChartAttrs.Wireframe, self.xml_reader.read_bool_attribute(True))
            elif local_name == "extLst":
                chart.chart_pr.set_property(
                    DmlChartAttrs.Extensions,
                    DmlExtensionListReader.read(self._DmlChartReader__document_reader))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        if isinstance(chart, DmlBubbleChart) and chart.series.count > 0 and chart.series[0].bubble_3_d:
            chart.bubble_3_d = True
        return chart

    @staticmethod
    def get_chart_type(tagName: str) -> DmlChartType:
        chart_types = {
            "area3DChart": DmlChartType.Area3DChart,
            "areaChart": DmlChartType.AreaChart,
            "bar3DChart": DmlChartType.Bar3DChart,
            "barChart": DmlChartType.BarChart,
            "bubbleChart": DmlChartType.BubbleChart,
            "doughnutChart": DmlChartType.DoughnutChart,
            "line3DChart": DmlChartType.Line3DChart,
            "lineChart": DmlChartType.LineChart,
            "ofPieChart": DmlChartType.OfPieChart,
            "pie3DChart": DmlChartType.Pie3DChart,
            "pieChart": DmlChartType.PieChart,
            "radarChart": DmlChartType.RadarChart,
            "scatterChart": DmlChartType.ScatterChart,
            "stockChart": DmlChartType.StockChart,
            "surface3DChart": DmlChartType.Surface3DChart,
            "surfaceChart": DmlChartType.SurfaceChart,
        }
        chart_type = chart_types.get(tagName)
        if chart_type is None:
            raise ArgumentException("Unexpected tag name")
        return chart_type

    def read_plot_area_region(self, plotArea: DmlChartPlotArea) -> None:
        chart = plotArea.first_chart
        owner_map = ObjToIntDictionary()

        while self.xml_reader.read_child("plotAreaRegion"):
            local_name = self.xml_reader.local_name
            if local_name == "plotSurface":
                plotArea.surface = DmlChartComplexTypesReader.read_chart_surface(
                    self._DmlChartReader__document_reader)
            elif local_name == "series":
                chart.series.add_for_load(DmlChartSeriesReader.build(
                    self._DmlChartReader__document_reader, chart, owner_map))
            elif local_name == "extLst":
                plotArea.region_extensions = DmlExtensionListReader.read(
                    self._DmlChartReader__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        self.resolve_series_owners(chart.series, owner_map)

    @staticmethod
    def resolve_series_owners(seriesCollection: DmlChartSeriesCollection, ownerMap: ObjToIntDictionary[ChartSeries]) -> None:
        for series in ownerMap.keys:
            owner_index = ownerMap[series]
            series.owner = seriesCollection[owner_index]