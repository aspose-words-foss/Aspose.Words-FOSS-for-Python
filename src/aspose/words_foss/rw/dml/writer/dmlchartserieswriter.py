from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.simpletypes import barshape
    from aspose.words_foss.model.drawing.charts import chartdatapointcollection
    from aspose.words_foss.model.drawing.charts.core import dmlchartattrs
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.words_foss.model.drawing.charts.core import dmlcharttype
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from dotnet.exceptions import ArgumentException
else:
    barshape = _lazy_import(globals(), 'barshape', 'aspose.words_foss.model.drawing.charts.core.simpletypes', 'barshape')
    dmlchartattrs = _lazy_import(globals(), 'dmlchartattrs', 'aspose.words_foss.model.drawing.charts.core', 'dmlchartattrs')
    dmlchartcommonwriter = _lazy_import(globals(), 'dmlchartcommonwriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartcommonwriter')
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    dmlcharttype = _lazy_import(globals(), 'dmlcharttype', 'aspose.words_foss.model.drawing.charts.core', 'dmlcharttype')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


def get_tag_name(localName: str, isChartEx: bool) -> str:
    return dmlchartcommonwriter.get_tag_name(localName, isChartEx)


def get_tag_prefix(isChartEx: bool) -> str:
    return dmlchartcommonwriter.get_tag_prefix(isChartEx)


def write(chart: DmlChart, writer: DocxDocumentWriterBase) -> None:
    series = chart.chart_pr.get_direct_property(dmlchartattrs.DmlChartAttrs.Series)
    if series is None or len(series) == 0:
        return

    chart_type = chart.chart_type
    if chart_type in (
        dmlcharttype.DmlChartType.AreaChart,
        dmlcharttype.DmlChartType.Area3DChart,
    ):
        write_area_chart_series(series, writer)
    elif chart_type in (
        dmlcharttype.DmlChartType.LineChart,
        dmlcharttype.DmlChartType.Line3DChart,
        dmlcharttype.DmlChartType.StockChart,
    ):
        write_line_chart_series(series, writer)
    elif chart_type == dmlcharttype.DmlChartType.RadarChart:
        write_radar_chart_series(series, writer)
    elif chart_type == dmlcharttype.DmlChartType.ScatterChart:
        write_scatter_chart_series(series, writer)
    elif chart_type in (
        dmlcharttype.DmlChartType.PieChart,
        dmlcharttype.DmlChartType.Pie3DChart,
        dmlcharttype.DmlChartType.DoughnutChart,
        dmlcharttype.DmlChartType.OfPieChart,
    ):
        write_pie_chart_series(series, writer)
    elif chart_type in (
        dmlcharttype.DmlChartType.BarChart,
        dmlcharttype.DmlChartType.Bar3DChart,
    ):
        write_bar_chart_series(series, writer)
    elif chart_type in (
        dmlcharttype.DmlChartType.SurfaceChart,
        dmlcharttype.DmlChartType.Surface3DChart,
    ):
        write_surface_chart_series(series, writer)
    elif chart_type == dmlcharttype.DmlChartType.BubbleChart:
        write_bubble_chart_series(series, writer)
    elif chart_type == dmlcharttype.DmlChartType.ChartExChart:
        write_chart_ex_series(series, writer)
    else:
        raise ArgumentException("Unexpected Dml chart type")


def write_area_chart_series(series: list[ChartSeries], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for ser in series:
        builder.start_element(get_tag_name("ser", False))
        write_series_shared(ser, writer, False)
        dmlchartcommonwriter.write_picture_options(
            ser.default_data_point.picture_options, builder, False
        )
        dmlchartcommonwriter.write_data_points(ser, writer, False)
        if ser.has_data_labels:
            dmlchartcommonwriter.write_data_labels(ser.data_labels, writer, False)
        dmlchartcommonwriter.write_trend_lines(ser.trendlines, writer, False)
        dmlchartcommonwriter.write_error_bars(ser.x_error_bars, writer, False)
        dmlchartcommonwriter.write_error_bars(ser.y_error_bars, writer, False)
        dmlchartcommonwriter.write_data_source(
            get_tag_name("cat", False), ser.x.data_source, writer, False
        )
        dmlchartcommonwriter.write_data_source(
            get_tag_name("val", False), ser.y.data_source, writer, False
        )
        write_series_end(ser, writer, False)


def write_bar_chart_series(series: list[ChartSeries], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for ser in series:
        builder.start_element(get_tag_name("ser", False))
        write_series_shared(ser, writer, False)
        builder.write_element_with_attributes(
            get_tag_name("invertIfNegative", False),
            "val",
            ser.default_data_point.invert_if_negative,
        )
        dmlchartcommonwriter.write_picture_options(
            ser.default_data_point.picture_options, builder, False
        )
        dmlchartcommonwriter.write_data_points(ser, writer, False)
        if ser.has_data_labels:
            dmlchartcommonwriter.write_data_labels(ser.data_labels, writer, False)
        dmlchartcommonwriter.write_trend_lines(ser.trendlines, writer, False)
        dmlchartcommonwriter.write_error_bars(ser.x_error_bars, writer, False)
        dmlchartcommonwriter.write_error_bars(ser.y_error_bars, writer, False)
        dmlchartcommonwriter.write_data_source(
            get_tag_name("cat", False), ser.x.data_source, writer, False
        )
        dmlchartcommonwriter.write_data_source(
            get_tag_name("val", False), ser.y.data_source, writer, False
        )
        # Write Shape of series only if it differs from the parent chart shape.
        if ser.shape != barshape.BarShape.None_ and ser.shape != barshape.BarShape(
            ser.chart.chart_pr.get_property(dmlchartattrs.DmlChartAttrs.Shape)
        ):
            builder.write_element_with_attributes(
                get_tag_name("shape", False),
                "val",
                dmlchartsenum.shape_to_dml(ser.shape),
            )
        write_series_end(ser, writer, False)


def write_bubble_chart_series(series: list[ChartSeries], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for ser in series:
        builder.start_element(get_tag_name("ser", False))
        write_series_shared(ser, writer, False)
        builder.write_element_with_attributes(
            get_tag_name("invertIfNegative", False),
            "val",
            ser.default_data_point.invert_if_negative,
        )
        dmlchartcommonwriter.write_data_points(ser, writer, False)
        if ser.has_data_labels:
            dmlchartcommonwriter.write_data_labels(ser.data_labels, writer, False)
        dmlchartcommonwriter.write_trend_lines(ser.trendlines, writer, False)
        dmlchartcommonwriter.write_error_bars(ser.x_error_bars, writer, False)
        dmlchartcommonwriter.write_error_bars(ser.y_error_bars, writer, False)
        dmlchartcommonwriter.write_data_source(
            get_tag_name("xVal", False), ser.x.data_source, writer, False
        )
        dmlchartcommonwriter.write_data_source(
            get_tag_name("yVal", False), ser.y.data_source, writer, False
        )
        dmlchartcommonwriter.write_data_source(
            get_tag_name("bubbleSize", False), ser.size.data_source, writer, False
        )
        builder.write_element_with_attributes(
            get_tag_name("bubble3D", False),
            "val",
            ser.default_data_point.bubble_3_d,
        )
        write_series_end(ser, writer, False)


def write_chart_ex_series(seriesCollection: list[ChartSeries], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for series in seriesCollection:
        builder.start_element(get_tag_name("series", True))

        builder.write_attribute(
            "layoutId", dmlchartsenum.series_layout_to_dml(series.layout_type)
        )
        if series.hidden:
            builder.write_attribute("hidden", series.hidden)
        if series.owner is not None:
            try:
                owner_index = seriesCollection.index(series.owner)
            except ValueError:
                owner_index = -1
            if owner_index >= 0:
                builder.write_attribute("ownerIdx", owner_index)
        builder.write_attribute("uniqueId", series.unique_id)
        if series.format_index >= 0:
            builder.write_attribute("formatIdx", series.format_index)

        write_series_shared(series, writer, True)
        dmlchartcommonwriter.write_value_colors(series.value_colors, writer)
        dmlchartcommonwriter.write_data_points(series, writer, True)
        if series.has_data_labels:
            dmlchartcommonwriter.write_data_labels(series.data_labels, writer, True)

        if series.data_id >= 0:
            builder.write_element_with_attributes(
                get_tag_name("dataId", True), "val", series.data_id
            )
        dmlchartcommonwriter.write_layout_properties(series.layout_pr, writer)
        if series.axis_id >= 0:
            builder.write_element_with_attributes(
                get_tag_name("axisId", True), "val", series.axis_id
            )

        write_series_end(series, writer, True)


def write_line_chart_series(series: list[ChartSeries], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for ser in series:
        builder.start_element(get_tag_name("ser", False))
        write_series_shared(ser, writer, False)

        if ser.default_data_point.has_marker:
            dmlchartcommonwriter.write_marker(
                ser.default_data_point.marker, writer, False
            )

        dmlchartcommonwriter.write_data_points(ser, writer, False)
        if ser.has_data_labels:
            dmlchartcommonwriter.write_data_labels(ser.data_labels, writer, False)
        dmlchartcommonwriter.write_trend_lines(ser.trendlines, writer, False)
        dmlchartcommonwriter.write_error_bars(ser.x_error_bars, writer, False)
        dmlchartcommonwriter.write_error_bars(ser.y_error_bars, writer, False)
        dmlchartcommonwriter.write_data_source(
            get_tag_name("cat", False), ser.x.data_source, writer, False
        )
        dmlchartcommonwriter.write_data_source(
            get_tag_name("val", False), ser.y.data_source, writer, False
        )
        builder.write_element_with_attributes(
            get_tag_name("smooth", False), "val", ser.smooth
        )
        write_series_end(ser, writer, False)


def write_pie_chart_series(series: list[ChartSeries], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for ser in series:
        builder.start_element(get_tag_name("ser", False))
        write_series_shared(ser, writer, False)
        if ser.default_data_point.explosion != -1:
            builder.write_element_with_attributes(
                get_tag_name("explosion", False),
                "val",
                ser.default_data_point.explosion,
            )
        dmlchartcommonwriter.write_data_points(ser, writer, False)
        if ser.has_data_labels:
            dmlchartcommonwriter.write_data_labels(ser.data_labels, writer, False)
        dmlchartcommonwriter.write_data_source(
            get_tag_name("cat", False), ser.x.data_source, writer, False
        )
        dmlchartcommonwriter.write_data_source(
            get_tag_name("val", False), ser.y.data_source, writer, False
        )
        write_series_end(ser, writer, False)


def write_radar_chart_series(series: list[ChartSeries], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for ser in series:
        builder.start_element(get_tag_name("ser", False))
        write_series_shared(ser, writer, False)
        dmlchartcommonwriter.write_marker(ser.default_data_point.marker, writer, False)
        dmlchartcommonwriter.write_data_points(ser, writer, False)
        if ser.has_data_labels:
            dmlchartcommonwriter.write_data_labels(ser.data_labels, writer, False)
        dmlchartcommonwriter.write_data_source(
            get_tag_name("cat", False), ser.x.data_source, writer, False
        )
        dmlchartcommonwriter.write_data_source(
            get_tag_name("val", False), ser.y.data_source, writer, False
        )
        write_series_end(ser, writer, False)


def write_scatter_chart_series(series: list[ChartSeries], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for ser in series:
        builder.start_element(get_tag_name("ser", False))
        write_series_shared(ser, writer, False)
        dmlchartcommonwriter.write_marker(ser.default_data_point.marker, writer, False)
        dmlchartcommonwriter.write_data_points(ser, writer, False)
        if ser.has_data_labels:
            dmlchartcommonwriter.write_data_labels(ser.data_labels, writer, False)
        dmlchartcommonwriter.write_trend_lines(ser.trendlines, writer, False)
        dmlchartcommonwriter.write_error_bars(ser.x_error_bars, writer, False)
        dmlchartcommonwriter.write_error_bars(ser.y_error_bars, writer, False)
        dmlchartcommonwriter.write_data_source(
            get_tag_name("xVal", False), ser.x.data_source, writer, False
        )
        dmlchartcommonwriter.write_data_source(
            get_tag_name("yVal", False), ser.y.data_source, writer, False
        )
        builder.write_element_with_attributes(
            get_tag_name("smooth", False), "val", ser.smooth
        )
        write_series_end(ser, writer, False)


def write_series_end(series: ChartSeries, writer: DocxDocumentWriterBase, isChartEx: bool) -> None:
    extensions = series.extensions

    if extensions is not None:
        dmlextensionlistwriter.write(get_tag_prefix(isChartEx), extensions, writer)

    writer.current_builder.end_element(
        get_tag_name("series" if isChartEx else "ser", isChartEx)
    )


def write_series_shared(series: ChartSeries, writer: DocxDocumentWriterBase, isChartEx: bool) -> None:
    builder = writer.current_builder
    if not isChartEx:
        builder.write_element_with_attributes(
            get_tag_name("idx", isChartEx), "val", series.index
        )
        builder.write_element_with_attributes(
            get_tag_name("order", isChartEx), "val", series.order
        )
    dmlchartcommonwriter.write_tx(series.tx, writer, isChartEx)
    dmlchartcommonwriter.write_shape_properties(
        series.default_data_point.sp_pr, writer, isChartEx
    )


def write_surface_chart_series(series: list[ChartSeries], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for ser in series:
        builder.start_element(get_tag_name("ser", False))
        write_series_shared(ser, writer, False)
        dmlchartcommonwriter.write_data_source(
            get_tag_name("cat", False), ser.x.data_source, writer, False
        )
        dmlchartcommonwriter.write_data_source(
            get_tag_name("val", False), ser.y.data_source, writer, False
        )
        write_series_end(ser, writer, False)