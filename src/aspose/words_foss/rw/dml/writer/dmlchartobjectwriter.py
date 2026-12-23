from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter
    from aspose.words_foss.rw.dml.writer import dmlchartserieswriter
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection import BarDirection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.barshape import BarShape
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
    from aspose.words_foss.model.drawing.charts.core.simpletypes.ofpietype import OfPieType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.radarstyle import RadarStyle
    from aspose.words_foss.model.drawing.charts.core.simpletypes.scatterstyle import ScatterStyle
    from aspose.words_foss.model.drawing.charts.core.simpletypes.sizerepresents import SizeRepresents
    from aspose.words_foss.model.drawing.charts.core.simpletypes.splittype import SplitType
else:
    dmlchartcommonwriter = _lazy_import(globals(), 'dmlchartcommonwriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartcommonwriter')
    dmlchartserieswriter = _lazy_import(globals(), 'dmlchartserieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartserieswriter')
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    BarDirection = _lazy_import(globals(), 'BarDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection', 'BarDirection')
    BarShape = _lazy_import(globals(), 'BarShape', 'aspose.words_foss.model.drawing.charts.core.simpletypes.barshape', 'BarShape')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')
    OfPieType = _lazy_import(globals(), 'OfPieType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.ofpietype', 'OfPieType')
    RadarStyle = _lazy_import(globals(), 'RadarStyle', 'aspose.words_foss.model.drawing.charts.core.simpletypes.radarstyle', 'RadarStyle')
    ScatterStyle = _lazy_import(globals(), 'ScatterStyle', 'aspose.words_foss.model.drawing.charts.core.simpletypes.scatterstyle', 'ScatterStyle')
    SizeRepresents = _lazy_import(globals(), 'SizeRepresents', 'aspose.words_foss.model.drawing.charts.core.simpletypes.sizerepresents', 'SizeRepresents')
    SplitType = _lazy_import(globals(), 'SplitType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.splittype', 'SplitType')


def get_chart_tag_name(type: DmlChartType, isChartEx: bool) -> str:
    local_names = {
        DmlChartType.AreaChart: "areaChart",
        DmlChartType.Area3DChart: "area3DChart",
        DmlChartType.LineChart: "lineChart",
        DmlChartType.Line3DChart: "line3DChart",
        DmlChartType.StockChart: "stockChart",
        DmlChartType.RadarChart: "radarChart",
        DmlChartType.ScatterChart: "scatterChart",
        DmlChartType.PieChart: "pieChart",
        DmlChartType.Pie3DChart: "pie3DChart",
        DmlChartType.DoughnutChart: "doughnutChart",
        DmlChartType.BarChart: "barChart",
        DmlChartType.Bar3DChart: "bar3DChart",
        DmlChartType.OfPieChart: "ofPieChart",
        DmlChartType.SurfaceChart: "surfaceChart",
        DmlChartType.Surface3DChart: "surface3DChart",
        DmlChartType.BubbleChart: "bubbleChart",
    }
    local_name = local_names.get(type)
    if local_name is None:
        raise ArgumentException("Unexpected Dml chart type")
    return get_tag_name(local_name, isChartEx)


def get_tag_name(localName: str, isChartEx: bool) -> str:
    return dmlchartcommonwriter.get_tag_name(localName, isChartEx)


def get_tag_prefix(isChartEx: bool) -> str:
    return dmlchartcommonwriter.get_tag_prefix(isChartEx)


def write(chart: DmlChart, writer: DocxDocumentWriterBase, isChartEx: bool) -> None:
    tagName = get_chart_tag_name(chart.chart_type, isChartEx)

    writer.current_builder.start_element(tagName)
    write_chart_properties(chart, writer, isChartEx)
    writer.current_builder.end_element(tagName)


def write_chart_properties(chart: DmlChart, writer: DocxDocumentWriterBase, isChartEx: bool) -> None:
    builder = writer.current_builder
    pr = chart.chart_pr

    bar_dir = pr.get_direct_property(DmlChartAttrs.BarDir)
    if bar_dir is not None:
        builder.write_element_with_attributes(
            get_tag_name("barDir", isChartEx), "val",
            dmlchartsenum.bar_direction_to_dml(BarDirection(bar_dir)))

    of_pie_type = pr.get_direct_property(DmlChartAttrs.OfPieType)
    if of_pie_type is not None:
        builder.write_element_with_attributes(
            get_tag_name("ofPieType", isChartEx), "val",
            dmlchartsenum.of_pie_type_to_dml(OfPieType(of_pie_type)))

    radar_style = pr.get_direct_property(DmlChartAttrs.RadarStyle)
    if radar_style is not None:
        builder.write_element_with_attributes(
            get_tag_name("radarStyle", isChartEx), "val",
            dmlchartsenum.radar_style_to_dml(RadarStyle(radar_style)))

    scatter_style = pr.get_direct_property(DmlChartAttrs.ScatterStyle)
    if scatter_style is not None:
        builder.write_element_with_attributes(
            get_tag_name("scatterStyle", isChartEx), "val",
            dmlchartsenum.scatter_style_to_dml(ScatterStyle(scatter_style)))

    wireframe = pr.get_direct_property(DmlChartAttrs.Wireframe)
    if wireframe is not None:
        builder.write_element_with_attributes(
            get_tag_name("wireframe", isChartEx), "val", wireframe)

    grouping = pr.get_direct_property(DmlChartAttrs.Grouping)
    if grouping is not None:
        builder.write_element_with_attributes(
            get_tag_name("grouping", isChartEx), "val",
            dmlchartsenum.grouping_to_dml(Grouping(grouping)))

    vary_colors = pr.get_direct_property(DmlChartAttrs.VaryColors)
    if vary_colors is not None:
        builder.write_element_with_attributes(
            get_tag_name("varyColors", isChartEx), "val", vary_colors)

    series = pr.get_direct_property(DmlChartAttrs.Series)
    if series is not None:
        dmlchartserieswriter.write(chart, writer)

    d_lbls = pr.get_direct_property(DmlChartAttrs.DLbls)
    if d_lbls is not None:
        dmlchartcommonwriter.write_data_labels(d_lbls, writer, isChartEx)

    drop_lines = pr.get_direct_property(DmlChartAttrs.DropLines)
    is_drop_lines_visible = pr.get_property(DmlChartAttrs.IsDropLinesVisible)
    if drop_lines is not None:
        dmlchartcommonwriter.write_wrapped_sp_pr(
            get_tag_name("dropLines", isChartEx), drop_lines, writer,
            is_drop_lines_visible, isChartEx)

    hi_low_lines = pr.get_direct_property(DmlChartAttrs.HiLowLines)
    is_hi_low_lines_visible = pr.get_property(DmlChartAttrs.IsHiLowLinesVisible)
    if hi_low_lines is not None:
        dmlchartcommonwriter.write_wrapped_sp_pr(
            get_tag_name("hiLowLines", isChartEx), hi_low_lines, writer,
            is_hi_low_lines_visible, isChartEx)

    gap_width = pr.get_direct_property(DmlChartAttrs.GapWidth)
    if gap_width is not None:
        builder.write_element_with_attributes(
            get_tag_name("gapWidth", isChartEx), "val", gap_width)

    gap_depth = pr.get_direct_property(DmlChartAttrs.GapDepth)
    if gap_depth is not None:
        builder.write_element_with_attributes(
            get_tag_name("gapDepth", isChartEx), "val", gap_depth)

    shape = pr.get_direct_property(DmlChartAttrs.Shape)
    if shape is not None:
        builder.write_element_with_attributes(
            get_tag_name("shape", isChartEx), "val",
            dmlchartsenum.shape_to_dml(BarShape(shape)))

    overlap = pr.get_direct_property(DmlChartAttrs.Overlap)
    if overlap is not None:
        builder.write_element_with_attributes(
            get_tag_name("overlap", isChartEx), "val", overlap)

    split_type = pr.get_direct_property(DmlChartAttrs.SplitType)
    if split_type is not None:
        builder.write_element_with_attributes(
            get_tag_name("splitType", isChartEx), "val",
            dmlchartsenum.split_type_to_dml(SplitType(split_type)))

    split_pos = pr.get_direct_property(DmlChartAttrs.SplitPos)
    if split_pos is not None:
        builder.write_element_with_attributes(
            get_tag_name("splitPos", isChartEx), "val", split_pos)

    cust_split = pr.get_direct_property(DmlChartAttrs.CustSplit)
    if cust_split is not None:
        dmlchartcommonwriter.write_custom_split(cust_split, builder, isChartEx)

    second_pie_size = pr.get_direct_property(DmlChartAttrs.SecondPieSize)
    if second_pie_size is not None:
        builder.write_element_with_attributes(
            get_tag_name("secondPieSize", isChartEx), "val", second_pie_size)

    ser_lines = pr.get_direct_property(DmlChartAttrs.SerLines)
    if ser_lines is not None:
        dmlchartcommonwriter.write_wrapped_sp_pr(
            get_tag_name("serLines", isChartEx), ser_lines, writer,
            pr.get_property(DmlChartAttrs.ShowSerLine), isChartEx)

    bubble_scale = pr.get_direct_property(DmlChartAttrs.BubbleScale)
    if bubble_scale is not None:
        builder.write_element_with_attributes(
            get_tag_name("bubbleScale", isChartEx), "val", bubble_scale)

    show_neg_bubbles = pr.get_direct_property(DmlChartAttrs.ShowNegBubbles)
    if show_neg_bubbles is not None:
        builder.write_element_with_attributes(
            get_tag_name("showNegBubbles", isChartEx), "val", show_neg_bubbles)

    size_represents = pr.get_direct_property(DmlChartAttrs.SizeRepresents)
    if size_represents is not None:
        builder.write_element_with_attributes(
            get_tag_name("sizeRepresents", isChartEx), "val",
            dmlchartsenum.size_represents_to_dml(SizeRepresents(size_represents)))

    first_slice_ang = pr.get_direct_property(DmlChartAttrs.FirstSliceAng)
    if first_slice_ang is not None:
        builder.write_element_with_attributes(
            get_tag_name("firstSliceAng", isChartEx), "val", first_slice_ang)

    hole_size = pr.get_direct_property(DmlChartAttrs.HoleSize)
    if hole_size is not None:
        builder.write_element_with_attributes(
            get_tag_name("holeSize", isChartEx), "val", hole_size)

    up_down_bars = pr.get_direct_property(DmlChartAttrs.UpDownBars)
    if up_down_bars is not None:
        dmlchartcommonwriter.write_up_down_bars(up_down_bars, writer, isChartEx)

    show_marker = pr.get_direct_property(DmlChartAttrs.ShowMarker)
    if show_marker is not None:
        builder.write_element_with_attributes(
            get_tag_name("marker", isChartEx), "val", show_marker)

    smooth = pr.get_direct_property(DmlChartAttrs.Smooth)
    if smooth is not None:
        builder.write_element_with_attributes(
            get_tag_name("smooth", isChartEx), "val", smooth)

    band_fmts = pr.get_direct_property(DmlChartAttrs.BandFmts)
    if band_fmts is not None:
        dmlchartcommonwriter.write_band_formats(band_fmts, writer, isChartEx)

    ax_id_x = pr.get_direct_property(DmlChartAttrs.AxIdX)
    if ax_id_x is not None:
        builder.write_element_with_attributes(
            get_tag_name("axId", isChartEx), "val", ax_id_x)

    ax_id_y = pr.get_direct_property(DmlChartAttrs.AxIdY)
    if ax_id_y is not None:
        builder.write_element_with_attributes(
            get_tag_name("axId", isChartEx), "val", ax_id_y)

    ax_id_z = pr.get_direct_property(DmlChartAttrs.AxIdZ)
    if ax_id_z is not None:
        builder.write_element_with_attributes(
            get_tag_name("axId", isChartEx), "val", ax_id_z)

    dml_extensions = pr.get_direct_property(DmlChartAttrs.Extensions)
    if dml_extensions is not None:
        dmlextensionlistwriter.write(
            get_tag_prefix(isChartEx), dml_extensions, writer)