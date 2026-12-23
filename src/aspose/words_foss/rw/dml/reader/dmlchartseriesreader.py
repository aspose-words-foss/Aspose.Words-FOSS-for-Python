from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.objtointdictionary import ObjToIntDictionary
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.chartmarker import ChartMarker
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr import DmlChartDataPointAttr
    from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.rw.dml import dmlchartsenum
else:
    ChartSeries = _lazy_import(globals(), 'ChartSeries', 'aspose.words_foss.model.drawing.charts.chartseries', 'ChartSeries')
    ChartMarker = _lazy_import(globals(), 'ChartMarker', 'aspose.words_foss.model.drawing.charts.chartmarker', 'ChartMarker')
    DmlChartDataPointAttr = _lazy_import(globals(), 'DmlChartDataPointAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr', 'DmlChartDataPointAttr')
    DmlChartComplexTypesReader = _lazy_import(globals(), 'DmlChartComplexTypesReader', 'aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader', 'DmlChartComplexTypesReader')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')


class DmlChartSeriesReader(DmlReaderBase):
    def __init__(self) -> None:
        super().__init__()

    @staticmethod
    def build(reader: DocxDocumentReaderBase, chart: DmlChart, ownerMap: ObjToIntDictionary[ChartSeries]) -> ChartSeries:
        xml_reader = reader.xml_reader
        series = ChartSeries(chart)
        tag_name = xml_reader.local_name

        if xml_reader.namespace_uri == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartEx, False):
            while xml_reader.move_to_next_attribute():
                name = xml_reader.local_name
                if name == "layoutId":
                    series.layout_type = dmlchartsenum.dml_to_series_layout(xml_reader.value)
                elif name == "hidden":
                    series.hidden = xml_reader.value_as_bool
                elif name == "ownerIdx":
                    index = xml_reader.value_as_int
                    if index < chart.series.count:
                        series.owner = chart.series[index]
                    else:
                        ownerMap.add(series, index)
                elif name == "uniqueId":
                    series.unique_id = xml_reader.value
                elif name == "formatIdx":
                    series.format_index = xml_reader.value_as_int
                else:
                    DmlReaderBase.warn_unexpected(xml_reader)

            xml_reader.move_to_element()

        while xml_reader.read_child(tag_name):
            name = xml_reader.local_name
            if name == "idx":
                series.index = xml_reader.read_int_attribute(0)
            elif name == "order":
                series.order = xml_reader.read_int_attribute(0)
            elif name == "explosion":
                series.default_data_point.point_pr.set_property(
                    DmlChartDataPointAttr.Explosion, xml_reader.read_int_attribute(0))
            elif name == "invertIfNegative":
                series.default_data_point.point_pr.set_property(
                    DmlChartDataPointAttr.InvertIfNegative, xml_reader.read_bool_attribute(True))
            elif name == "bubble3D":
                series.default_data_point.point_pr.set_property(
                    DmlChartDataPointAttr.Bubble3D, xml_reader.read_bool_attribute(True))
            elif name == "smooth":
                series.smooth = xml_reader.read_bool_attribute(True)
            elif name == "shape":
                series.shape = dmlchartsenum.dml_to_shape(xml_reader.read_attribute(""))
            elif name in ("cat", "xVal"):
                DmlChartComplexTypesReader.read_chart_data_source(reader, series.x.data_source)
            elif name in ("val", "yVal"):
                DmlChartComplexTypesReader.read_chart_data_source(reader, series.y.data_source)
            elif name == "bubbleSize":
                DmlChartComplexTypesReader.read_chart_data_source(reader, series.size.data_source)
            elif name == "errBars":
                series.add_error_bars(DmlChartComplexTypesReader.read_chart_error_bars(reader))
            elif name == "marker":
                marker = ChartMarker(chart)
                DmlChartComplexTypesReader.read_chart_marker(reader, marker)
                series.default_data_point.point_pr.set_property(DmlChartDataPointAttr.Marker, marker)
            elif name in ("dLbls", "dataLabels"):
                series.data_labels = DmlChartComplexTypesReader.read_chart_data_label_collection(reader, chart, series)
            elif name in ("dPt", "dataPt"):
                series.data_points.add_data_point(DmlChartComplexTypesReader.read_chart_data_point(reader, chart))
            elif name == "pictureOptions":
                series.default_data_point.point_pr.set_property(
                    DmlChartDataPointAttr.PictureOptions,
                    DmlChartComplexTypesReader.read_chart_picture_options(xml_reader))
            elif name == "trendline":
                series.add_trendline(DmlChartComplexTypesReader.read_chart_trendline(reader))
            elif name == "tx":
                series.tx = DmlChartComplexTypesReader.read_chart_tx(reader)
            elif name == "spPr":
                sp_pr = DmlChartSpPr()
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, sp_pr)
                series.default_data_point.point_pr.set_property(DmlChartDataPointAttr.SpPr, sp_pr)
            elif name == "valueColors":
                series.value_colors = DmlChartComplexTypesReader.read_value_colors(reader)
            elif name == "dataId":
                series.data_id = xml_reader.read_int_attribute(-1)
            elif name == "axisId":
                series.axis_id = xml_reader.read_int_attribute(-1)
            elif name == "layoutPr":
                DmlChartComplexTypesReader.read_layout_properties(reader, series.layout_pr)
            elif name == "extLst":
                series.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        DmlChartSeriesReader.normalize_data_point_invert_if_negative(series)

        series.end_reading()

        return series

    @staticmethod
    def normalize_data_point_invert_if_negative(series: ChartSeries) -> None:
        # The series-level "invertIfNegative" is collapsed into the materialized
        # data points, so that changing it in the collection affects them too.
        series_point_pr = series.default_data_point.point_pr
        if not series_point_pr.is_property_specified(DmlChartDataPointAttr.InvertIfNegative):
            return

        series_value = series.invert_if_negative
        # The default value depends on a document version.
        default_value = bool(series_point_pr.get_inherited_property(DmlChartDataPointAttr.InvertIfNegative))

        for data_point in series.data_points.materialized_data_points:
            if data_point.point_pr.is_property_specified(DmlChartDataPointAttr.InvertIfNegative):
                if data_point.invert_if_negative == series_value:
                    data_point.point_pr.remove_property(DmlChartDataPointAttr.InvertIfNegative)
            else:
                if series_value != default_value:
                    data_point.invert_if_negative = default_value