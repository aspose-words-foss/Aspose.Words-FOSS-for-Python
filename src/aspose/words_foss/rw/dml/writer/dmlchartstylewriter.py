from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlcolormodifierswriter
    from aspose.words_foss.rw.dml.writer import dmlcolorwriter
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml import dmlextensionsnamespace
    from aspose.words_foss.rw.dml.writer import dmlshapepropertieswriter
    from aspose.words_foss.rw.dml.writer import dmltextshapewriter
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartfontreference import DmlChartFontReference
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartmarkerlayout import DmlChartMarkerLayout
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyle import DmlChartStyle
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstylecolor import DmlChartStyleColor
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleentry import DmlChartStyleEntry
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem import DmlChartStyleItem
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstylereference import DmlChartStyleReference
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
else:
    dmlcolormodifierswriter = _lazy_import(globals(), 'dmlcolormodifierswriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolormodifierswriter')
    dmlcolorwriter = _lazy_import(globals(), 'dmlcolorwriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolorwriter')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlextensionsnamespace = _lazy_import(globals(), 'dmlextensionsnamespace', 'aspose.words_foss.rw.dml', 'dmlextensionsnamespace')
    dmlshapepropertieswriter = _lazy_import(globals(), 'dmlshapepropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapepropertieswriter')
    dmltextshapewriter = _lazy_import(globals(), 'dmltextshapewriter', 'aspose.words_foss.rw.dml.writer', 'dmltextshapewriter')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DmlChartStyleEntry = _lazy_import(globals(), 'DmlChartStyleEntry', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleentry', 'DmlChartStyleEntry')
    DmlChartStyleItem = _lazy_import(globals(), 'DmlChartStyleItem', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem', 'DmlChartStyleItem')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')


def get_element_full_name(nameWithoutPrefix: str) -> str:
    return "cs:" + ("" if nameWithoutPrefix is None else str(nameWithoutPrefix))


def write(style: DmlChartStyle, writer: DocxDocumentWriterBase) -> None:
    if style is None:
        return

    builder = writer.current_builder

    builder.start_element("cs:chartStyle")
    builder.write_attribute("xmlns:cs", dmlextensionsnamespace.ChartStyle)
    builder.write_attribute(
        "xmlns:a",
        DocxNamespaces.get_namespace(
            DocxNamespace.DrawingMLMain,
            writer.compliance == OoxmlComplianceCore.IsoStrict,
        ),
    )

    builder.write_attribute("id", style.id)

    write_style_entry(style[DmlChartStyleItem.AxisTitle], "axisTitle", writer)
    write_style_entry(style[DmlChartStyleItem.CategoryAxis], "categoryAxis", writer)
    write_style_entry(style[DmlChartStyleItem.ChartArea], "chartArea", writer)
    write_style_entry(style[DmlChartStyleItem.DataLabel], "dataLabel", writer)
    write_style_entry(style[DmlChartStyleItem.DataLabelCallout], "dataLabelCallout", writer)
    write_style_entry(style[DmlChartStyleItem.DataPoint], "dataPoint", writer)
    write_style_entry(style[DmlChartStyleItem.DataPoint3D], "dataPoint3D", writer)
    write_style_entry(style[DmlChartStyleItem.DataPointLine], "dataPointLine", writer)
    write_style_entry(style[DmlChartStyleItem.DataPointMarker], "dataPointMarker", writer)
    write_marker_layout(style.data_point_marker_layout, "dataPointMarkerLayout", writer)
    write_style_entry(style[DmlChartStyleItem.DataPointWireframe], "dataPointWireframe", writer)
    write_style_entry(style[DmlChartStyleItem.DataTable], "dataTable", writer)
    write_style_entry(style[DmlChartStyleItem.DownBar], "downBar", writer)
    write_style_entry(style[DmlChartStyleItem.DropLine], "dropLine", writer)
    write_style_entry(style[DmlChartStyleItem.ErrorBar], "errorBar", writer)
    write_style_entry(style[DmlChartStyleItem.Floor], "floor", writer)
    write_style_entry(style[DmlChartStyleItem.GridlineMajor], "gridlineMajor", writer)
    write_style_entry(style[DmlChartStyleItem.GridlineMinor], "gridlineMinor", writer)
    write_style_entry(style[DmlChartStyleItem.HighLowLine], "hiLoLine", writer)
    write_style_entry(style[DmlChartStyleItem.LeaderLine], "leaderLine", writer)
    write_style_entry(style[DmlChartStyleItem.Legend], "legend", writer)
    write_style_entry(style[DmlChartStyleItem.PlotArea], "plotArea", writer)
    write_style_entry(style[DmlChartStyleItem.PlotArea3D], "plotArea3D", writer)
    write_style_entry(style[DmlChartStyleItem.SeriesAxis], "seriesAxis", writer)
    write_style_entry(style[DmlChartStyleItem.SeriesLine], "seriesLine", writer)
    write_style_entry(style[DmlChartStyleItem.Title], "title", writer)
    write_style_entry(style[DmlChartStyleItem.TrendLine], "trendline", writer)
    write_style_entry(style[DmlChartStyleItem.TrendlineLabel], "trendlineLabel", writer)
    write_style_entry(style[DmlChartStyleItem.UpBar], "upBar", writer)
    write_style_entry(style[DmlChartStyleItem.ValueAxis], "valueAxis", writer)
    write_style_entry(style[DmlChartStyleItem.Wall], "wall", writer)

    dmlextensionlistwriter.write("cs", style.extensions, writer)

    builder.end_element("cs:chartStyle")
    builder.flush()


def write_font_reference(fontReference: DmlChartFontReference, tagName: str, writer: DocxDocumentWriterBase) -> None:
    write_reference(
        dmlenum.font_collection_index_to_dml(fontReference.font_collection_index),
        fontReference.color,
        fontReference.modifiers,
        tagName,
        writer,
    )


def write_marker_layout(markerLayout: DmlChartMarkerLayout, tagName: str, writer: DocxDocumentWriterBase) -> None:
    if markerLayout is None:
        return

    builder = writer.current_builder

    builder.start_element(get_element_full_name(tagName))

    if stringutil.has_chars(markerLayout.symbol):
        builder.write_attribute("symbol", markerLayout.symbol)
    if markerLayout.size > 0:
        builder.write_attribute("size", markerLayout.size)

    builder.end_element(get_element_full_name(tagName))


def write_reference(collectionIndex: str, color: DmlColor, modifiers: list[str], tagName: str, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element(get_element_full_name(tagName))

    builder.write_attribute("idx", collectionIndex)
    if (modifiers is not None) and (len(modifiers) > 0):
        builder.write_attribute("mods", " ".join(modifiers))

    if color is not None:
        if color.color_type == DmlColorType.ChartStyleColor:
            write_style_color(color, writer)
        else:
            dmlcolorwriter.write(color, writer)

    builder.end_element(get_element_full_name(tagName))


def write_style_color(styleColor: DmlChartStyleColor, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("cs:styleClr")

    builder.write_attribute("val", styleColor.value)
    dmlcolormodifierswriter.write("a", styleColor.color_modifiers, writer)

    builder.end_element("cs:styleClr")


def write_style_entry(styleEntry: DmlChartStyleEntry, tagName: str, writer: DocxDocumentWriterBase) -> None:
    if styleEntry is None:
        return

    builder = writer.current_builder

    builder.start_element(get_element_full_name(tagName))

    if (styleEntry.modifiers is not None) and (len(styleEntry.modifiers) > 0):
        builder.write_attribute("mods", " ".join(styleEntry.modifiers))

    write_style_reference(styleEntry.line_reference, "lnRef", writer)
    if not mathutil.are_equal(styleEntry.line_width_scale, DmlChartStyleEntry.LineWidthScaleDefault):
        builder.write_element(
            "cs:lineWidthScale",
            formatterpal.double_to_str_9_decimals(styleEntry.line_width_scale),
        )
    write_style_reference(styleEntry.fill_reference, "fillRef", writer)
    write_style_reference(styleEntry.effect_reference, "effectRef", writer)
    write_font_reference(styleEntry.font_reference, "fontRef", writer)

    if styleEntry.shape_pr is not None:
        dmlshapepropertieswriter.write("cs", styleEntry.shape_pr, writer, True)
    if styleEntry.default_run_pr is not None:
        dmltextshapewriter.write_dml_run_properties("cs:defRPr", styleEntry.default_run_pr, writer)
    if styleEntry.text_body_pr is not None:
        dmltextshapewriter.write_dml_text_shape_body_pr("cs:bodyPr", styleEntry.text_body_pr, writer)
    if styleEntry.has_extensions:
        dmlextensionlistwriter.write("cs", styleEntry.extensions, writer)

    builder.end_element(get_element_full_name(tagName))


def write_style_reference(styleReference: DmlChartStyleReference, tagName: str, writer: DocxDocumentWriterBase) -> None:
    write_reference(
        formatterpal.int_to_xml(styleReference.style_matrix_index),
        styleReference.color,
        styleReference.modifiers,
        tagName,
        writer,
    )