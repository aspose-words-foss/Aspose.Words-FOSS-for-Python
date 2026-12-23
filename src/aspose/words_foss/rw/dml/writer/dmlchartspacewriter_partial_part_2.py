from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlchartaxiswriter
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter
    from aspose.words_foss.rw.dml.writer import dmlchartobjectwriter
    from aspose.words_foss.rw.dml.writer import dmlchartserieswriter
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import get_tag_name
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import write_color_style
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import write_external_data
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import write_style
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import write_user_shapes
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.charts.core.idmlchart2d import IDmlChart2D
    from aspose.words_foss.model.drawing.charts.core.idmlchart3d import IDmlChart3D
else:
    dmlchartaxiswriter = _lazy_import(globals(), 'dmlchartaxiswriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartaxiswriter')
    dmlchartcommonwriter = _lazy_import(globals(), 'dmlchartcommonwriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartcommonwriter')
    dmlchartobjectwriter = _lazy_import(globals(), 'dmlchartobjectwriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartobjectwriter')
    dmlchartserieswriter = _lazy_import(globals(), 'dmlchartserieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartserieswriter')
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    get_tag_name = _lazy_import(globals(), 'get_tag_name', 'aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1', 'get_tag_name')
    write_color_style = _lazy_import(globals(), 'write_color_style', 'aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1', 'write_color_style')
    write_external_data = _lazy_import(globals(), 'write_external_data', 'aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1', 'write_external_data')
    write_style = _lazy_import(globals(), 'write_style', 'aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1', 'write_style')
    write_user_shapes = _lazy_import(globals(), 'write_user_shapes', 'aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1', 'write_user_shapes')
    DmlChartSpace = _lazy_import(globals(), 'DmlChartSpace', 'aspose.words_foss.model.drawing.charts.core.dmlchartspace', 'DmlChartSpace')
    IDmlChart2D = _lazy_import(globals(), 'IDmlChart2D', 'aspose.words_foss.model.drawing.charts.core.idmlchart2d', 'IDmlChart2D')
    IDmlChart3D = _lazy_import(globals(), 'IDmlChart3D', 'aspose.words_foss.model.drawing.charts.core.idmlchart3d', 'IDmlChart3D')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartdatatable import ChartDataTable
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartcolormapoverride import DmlChartColorMapOverride
    from aspose.words_foss.model.drawing.charts.core.dmlchartformat import DmlChartFormat
    from aspose.words_foss.model.drawing.charts.core.dmlchartplotarea import DmlChartPlotArea
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.themes.theme import Theme


def get_tag_prefix(isChartEx: bool) -> str:
    return dmlchartcommonwriter.get_tag_prefix(isChartEx)


def is_axis_used(axis: ChartAxis, charts: list[DmlChart]) -> bool:
    for chart in charts:
        if isinstance(chart, IDmlChart2D) and (chart.ax_id_x == axis.ax_id or chart.ax_id_y == axis.ax_id):
            return True

        if isinstance(chart, IDmlChart3D) and chart.ax_id_z == axis.ax_id:
            return True

    return False


def write(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    chartSpace = dml.dml_node
    if not isinstance(chartSpace, DmlChartSpace):
        return

    builder = writer.current_builder
    isIsoStrict = writer.compliance == OoxmlComplianceCore.IsoStrict
    isChartEx = chartSpace.is_chart_ex

    builder.start_document(get_tag_name("chartSpace", isChartEx))
    builder.write_attribute("xmlns:" + get_tag_prefix(isChartEx), DocxNamespaces.get_namespace(
        DocxNamespace.DrawingMLChartEx if chartSpace.is_chart_ex else DocxNamespace.DrawingMLChart, isIsoStrict))
    builder.write_attribute("xmlns:a", DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, isIsoStrict))
    builder.write_attribute("xmlns:r", DocxNamespaces.get_namespace(DocxNamespace.Relationships, isIsoStrict))

    if isChartEx:
        write_chart_data(chartSpace, writer)
    else:
        builder.write_element_with_attributes(get_tag_name("date1904", isChartEx), "val", chartSpace.date_1904)
        builder.write_element_with_attributes(get_tag_name("lang", isChartEx), "val", chartSpace.lang)
        builder.write_element_with_attributes(get_tag_name("roundedCorners", isChartEx), "val", chartSpace.rounded_corners)
        write_style(chartSpace, builder)
        write_colormap_override(chartSpace.color_map_override, writer, isChartEx)
        dmlchartcommonwriter.write_pivot_source(chartSpace.pivot_source, writer, isChartEx)
        dmlchartcommonwriter.write_protection(chartSpace.protection, builder, isChartEx)

    write_chart(chartSpace.chart_format, writer, isChartEx)
    dmlchartcommonwriter.write_shape_properties(chartSpace.sp_pr, writer, isChartEx)
    dmlchartcommonwriter.write_text_properties(chartSpace.tx_pr, writer, isChartEx)

    if isChartEx:
        write_colormap_override(chartSpace.color_map_override, writer, isChartEx)
        write_format_overrides(chartSpace, writer)
    else:
        write_external_data(chartSpace, writer)

    write_user_shapes(dml, writer, isChartEx)
    write_theme_override(chartSpace.theme_override, writer)
    write_color_style(chartSpace.color_style, writer)
    write_style(chartSpace.dml_chart_style, writer)
    dmlextensionlistwriter.write(get_tag_prefix(isChartEx), chartSpace.extensions, writer)

    builder.end_document()


def write_chart(chartFormat: DmlChartFormat, writer: DocxDocumentWriterBase, isChartEx: bool) -> None:
    builder = writer.current_builder

    builder.start_element(get_tag_name("chart", isChartEx))
    dmlchartcommonwriter.write_title(chartFormat.dc_title, writer, chartFormat.auto_title_deleted, isChartEx, False)
    if not isChartEx:
        builder.write_element_with_attributes(get_tag_name("autoTitleDeleted", isChartEx), "val", chartFormat.auto_title_deleted)
        dmlchartcommonwriter.write_pivot_fmts(chartFormat.pivot_fmts, writer, isChartEx)
        dmlchartcommonwriter.write_view_3_d(chartFormat, writer, isChartEx)
        dmlchartcommonwriter.write_surface(get_tag_name("floor", isChartEx), chartFormat.floor, writer, isChartEx)
        dmlchartcommonwriter.write_surface(get_tag_name("sideWall", isChartEx), chartFormat.side_wall, writer, isChartEx)
        dmlchartcommonwriter.write_surface(get_tag_name("backWall", isChartEx), chartFormat.back_wall, writer, isChartEx)

    write_plot_area(chartFormat.plot_area, writer, isChartEx)
    dmlchartcommonwriter.write_legend(chartFormat.legend, writer, isChartEx)

    if not isChartEx:
        dmlchartcommonwriter.write_wrapped_boolean_if_true(get_tag_name("plotVisOnly", isChartEx), chartFormat.plot_vis_only, builder)
        builder.write_element_with_attributes(
            get_tag_name("dispBlanksAs", isChartEx), "val",
            dmlchartsenum.display_blanks_as_to_dml(chartFormat.disp_blanks_as))
        builder.write_element_with_attributes(get_tag_name("showDLblsOverMax", isChartEx), "val", chartFormat.show_d_lbls_over_max)

    dmlextensionlistwriter.write(get_tag_prefix(isChartEx), chartFormat.extensions, writer)

    builder.end_element(get_tag_name("chart", isChartEx))


def write_chart_data(chartSpace: DmlChartSpace, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    isChartEx = chartSpace.is_chart_ex

    builder.start_element(get_tag_name("chartData", isChartEx))

    write_external_data(chartSpace, writer)
    for dataItem in chartSpace.data:
        dmlchartcommonwriter.write_data(dataItem, writer, isChartEx)
    dmlextensionlistwriter.write(get_tag_prefix(isChartEx), chartSpace.data.extensions, writer)

    builder.end_element(get_tag_name("chartData", isChartEx))


def write_colormap_override(colorMapOverride: DmlChartColorMapOverride, writer: DocxDocumentWriterBase, isChartEx: bool) -> None:
    if colorMapOverride is None:
        return

    builder = writer.current_builder
    builder.write_element_with_attributes(get_tag_name("clrMapOvr", isChartEx),
        "bg1", colorMapOverride.Bg1,
        "tx1", colorMapOverride.Tx1,
        "bg2", colorMapOverride.Bg2,
        "tx2", colorMapOverride.Tx2,
        "accent1", colorMapOverride.Accent1,
        "accent2", colorMapOverride.Accent2,
        "accent3", colorMapOverride.Accent3,
        "accent4", colorMapOverride.Accent4,
        "accent5", colorMapOverride.Accent5,
        "accent6", colorMapOverride.Accent6,
        "hlink", colorMapOverride.Hlink,
        "folHlink", colorMapOverride.FolHlink)


def write_data_table(dt: ChartDataTable, writer: DocxDocumentWriterBase, isChartEx: bool) -> None:
    if dt is None or not dt.show:
        return

    builder = writer.current_builder

    builder.start_element(get_tag_name("dTable", isChartEx))
    builder.write_element_with_attributes(get_tag_name("showHorzBorder", isChartEx), "val", dt.has_horizontal_border)
    builder.write_element_with_attributes(get_tag_name("showVertBorder", isChartEx), "val", dt.has_vertical_border)
    builder.write_element_with_attributes(get_tag_name("showOutline", isChartEx), "val", dt.has_outline_border)
    builder.write_element_with_attributes(get_tag_name("showKeys", isChartEx), "val", dt.has_legend_keys)
    dmlchartcommonwriter.write_shape_properties(dt.sp_pr, writer, isChartEx)
    dmlchartcommonwriter.write_text_properties(dt.tx_pr, writer, isChartEx)

    builder.end_element(get_tag_name("dTable", isChartEx))


def write_format_overrides(chartSpace: DmlChartSpace, writer: DocxDocumentWriterBase) -> None:
    if len(chartSpace.format_overrides) == 0:
        return

    builder = writer.current_builder
    isChartEx = chartSpace.is_chart_ex

    builder.start_element(get_tag_name("fmtOvrs", isChartEx))

    for item in chartSpace.format_overrides:
        dmlchartcommonwriter.write_format_override(item, writer, isChartEx)

    builder.end_element(get_tag_name("fmtOvrs", isChartEx))


def write_plot_area(plotArea: DmlChartPlotArea, writer: DocxDocumentWriterBase, isChartEx: bool) -> None:
    builder = writer.current_builder

    builder.start_element(get_tag_name("plotArea", isChartEx))
    if not isChartEx:
        dmlchartcommonwriter.write_manual_layout(get_tag_prefix(isChartEx), plotArea.layout, writer, isChartEx)

        for chart in plotArea.charts:
            dmlchartobjectwriter.write(chart, writer, isChartEx)
    else:
        write_plot_area_region(plotArea, writer)

    # It looks like MS Word cannot open a document with a non-combo pre-Word 2016 chart that has secondary axes:
    # do not write them.
    removeUnusedAxes = (not isChartEx) and (len(plotArea.charts) == 1)

    for axis in plotArea.axes:
        if removeUnusedAxes and not is_axis_used(axis, plotArea.charts):
            continue

        if isChartEx:
            dmlchartaxiswriter.write_chart_ex_axis(axis, writer)
        else:
            dmlchartaxiswriter.write(axis, writer)

    if not isChartEx:
        write_data_table(plotArea.data_table, writer, isChartEx)

    dmlchartcommonwriter.write_shape_properties(plotArea.sp_pr, writer, isChartEx)

    dmlextensionlistwriter.write(get_tag_prefix(isChartEx), plotArea.extensions, writer)

    builder.end_element(get_tag_name("plotArea", isChartEx))


def write_plot_area_region(plotArea: DmlChartPlotArea, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element(get_tag_name("plotAreaRegion", True))

    dmlchartcommonwriter.write_surface(get_tag_name("plotSurface", True), plotArea.surface, writer, True)

    # plotArea.FirstChart: plot area of a chartEx chart may contain only one chart.
    dmlchartserieswriter.write(plotArea.first_chart, writer)

    dmlextensionlistwriter.write(get_tag_prefix(True), plotArea.region_extensions, writer)

    builder.end_element(get_tag_name("plotAreaRegion", True))


def write_theme_override(themeOverride: Theme, writer: DocxDocumentWriterBase) -> None:
    if themeOverride is None:
        return

    from aspose.words_foss.rw.docx.writer.docxdocumentwriter import DocxDocumentWriter

    DocxDocumentWriter.write_theme(themeOverride, writer, True)