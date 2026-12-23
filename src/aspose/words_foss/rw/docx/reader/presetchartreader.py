from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.model.drawing.charts.charttype import ChartType
    from aspose.words_foss.rw.dml.reader.dmlchartreader import DmlChartReader
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyle import DmlChartStyle
    from aspose.words_foss.rw.dml.reader.dmlchartstylereader import DmlChartStyleReader
    from aspose.words_foss.rw.docx.reader.docxreaderfactory import create_document_reader
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.resourceutil import fetch_resource_stream
    from dotnet.encoding import MemoryStream
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    OpcPackagePart = _lazy_import(globals(), 'OpcPackagePart', 'aspose.foundation.opcpackaging.opcpackagepart', 'OpcPackagePart')
    ChartType = _lazy_import(globals(), 'ChartType', 'aspose.words_foss.model.drawing.charts.charttype', 'ChartType')
    DmlChartReader = _lazy_import(globals(), 'DmlChartReader', 'aspose.words_foss.rw.dml.reader.dmlchartreader', 'DmlChartReader')
    DmlChartStyleReader = _lazy_import(globals(), 'DmlChartStyleReader', 'aspose.words_foss.rw.dml.reader.dmlchartstylereader', 'DmlChartStyleReader')
    create_document_reader = _lazy_import(globals(), 'create_document_reader', 'aspose.words_foss.rw.docx.reader.docxreaderfactory', 'create_document_reader')
    DocxXmlReader = _lazy_import(globals(), 'DocxXmlReader', 'aspose.words_foss.rw.docx.reader.docxxmlreader', 'DocxXmlReader')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    fetch_resource_stream = _lazy_import(globals(), 'fetch_resource_stream', 'aspose.words_foss.resourceutil', 'fetch_resource_stream')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')

__chart_style_resource_file_start_id: list[int] = [1, 222, 245, 264, 284, 305, 326, 346, 385, 415]


def get_chart_style_resource_name(styleId: int) -> str:
    i = 1
    while (i < len(__chart_style_resource_file_start_id)) and (styleId >= __chart_style_resource_file_start_id[i]):
        i += 1

    return "Aspose.Words.Resources.Charts.ChartStyles" + str(__chart_style_resource_file_start_id[i - 1]) + ".xml"


def get_docx_document_reader_stub() -> OpcPackagePart:
    document_part_stub = OpcPackagePart("document.xml", "test")
    document_part_stub.stream = MemoryStream()
    streamutil.write_ansi_string_to_stream("<document />", document_part_stub.stream)
    document_part_stub.stream.seek(0)
    return document_part_stub


def get_resource_tag_name(chartType: ChartType) -> str:
    if chartType in (ChartType.Area, ChartType.AreaStacked, ChartType.AreaPercentStacked):
        return "areaChart"
    if chartType in (ChartType.Area3D, ChartType.Area3DStacked, ChartType.Area3DPercentStacked):
        return "area3DChart"
    if chartType in (ChartType.Bar, ChartType.BarStacked, ChartType.BarPercentStacked):
        return "barChart"
    if chartType in (ChartType.Bar3D, ChartType.Bar3DStacked, ChartType.Bar3DPercentStacked):
        return "bar3DChart"
    if chartType in (ChartType.Bubble, ChartType.Bubble3D):
        return "bubbleChart"
    if chartType in (ChartType.Column, ChartType.ColumnStacked, ChartType.ColumnPercentStacked):
        return "colChart"
    if chartType == ChartType.Column3D:
        return "col3DChart"
    if chartType in (ChartType.Column3DClustered, ChartType.Column3DStacked, ChartType.Column3DPercentStacked):
        return "col3DClusteredChart"
    if chartType == ChartType.Doughnut:
        return "doughnutChart"
    if chartType in (ChartType.Line, ChartType.LineStacked, ChartType.LinePercentStacked):
        return "lineChart"
    if chartType == ChartType.Line3D:
        return "line3DChart"
    if chartType == ChartType.Pie:
        return "pieChart"
    if chartType in (ChartType.PieOfBar, ChartType.PieOfPie):
        return "ofPieChart"
    if chartType == ChartType.Pie3D:
        return "pie3DChart"
    if chartType == ChartType.Radar:
        return "radarChart"
    if chartType == ChartType.Scatter:
        return "scatterChart"
    if chartType == ChartType.Stock:
        return "stockChart"
    if chartType == ChartType.Surface:
        return "surfaceChart"
    if chartType == ChartType.Surface3D:
        return "surface3DChart"
    if chartType == ChartType.Treemap:
        return "treemap"
    if chartType == ChartType.Sunburst:
        return "sunburst"
    if chartType == ChartType.Histogram:
        return "histogram"
    if chartType == ChartType.Pareto:
        return "pareto"
    if chartType == ChartType.BoxAndWhisker:
        return "boxWhisker"
    if chartType == ChartType.Waterfall:
        return "waterfall"
    if chartType == ChartType.Funnel:
        return "funnel"
    return ""


def read_chart_style(styleId: int, document: Document) -> DmlChartStyle:
    resource_name = get_chart_style_resource_name(styleId)

    # This initializes a theme if it doesn't exist.
    if document.theme is None:
        pass

    with fetch_resource_stream(resource_name) as stream:
        stream.seek(0)

        xml_reader = DocxXmlReader(stream, OoxmlComplianceInfo())

        reader = create_document_reader(get_docx_document_reader_stub())

        reader.push_part_reader(xml_reader)

        string_id = str(styleId)

        while reader.xml_reader.read_child("chartStyles"):
            if reader.xml_reader.read_attribute("id", "") == string_id:
                return DmlChartStyleReader.read(reader)

            reader.xml_reader.ignore_element()

    return None


def read_preset_chart(chartSpace: DmlChartSpace, chartType: ChartType, documentVersion: int) -> None:
    resource_name = "Aspose.Words.Resources.Charts.ChartTypes.xml"

    with fetch_resource_stream(resource_name) as stream:
        stream.seek(0)

        xml_reader = DocxXmlReader(stream, OoxmlComplianceInfo())

        reader = create_document_reader(get_docx_document_reader_stub())

        # Some chart property defaults depend on a document version: need to set the version so that the defaults
        # are generated using the correct document version.
        if documentVersion >= 0:
            reader_document = reader.document
            reader_document.built_in_document_properties.version = documentVersion

        reader.push_part_reader(xml_reader)

        tag_name = get_resource_tag_name(chartType)

        while reader.xml_reader.read_child("chartTypes"):
            if reader.xml_reader.local_name == tag_name:
                while reader.xml_reader.read_child(tag_name):
                    DmlChartReader.read(reader, chartSpace)
            else:
                reader.xml_reader.ignore_element()