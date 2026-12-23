from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.charts.axisbuiltinunit import AxisBuiltInUnit
    from aspose.words_foss.model.drawing.charts.chartdatapointcollection import ChartDataPointCollection
    from aspose.words_foss.model.drawing.charts.chartlegend import ChartLegend
    from aspose.words_foss.model.drawing.charts.chartnumberformat import ChartNumberFormat
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_text_properties
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_tx
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_wrapped_boolean_if_true
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2 import write_marker
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2 import write_picture_options
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2 import write_shape_properties
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr import DmlChartDataPointAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlineattr import DmlChartTrendlineAttr
    from aspose.words_foss.model.drawing.charts.core.simpletypes.positionalignment import PositionAlignment
    from aspose.words_foss.model.drawing.charts.core.simpletypes.sideposition import SidePosition
else:
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    AxisBuiltInUnit = _lazy_import(globals(), 'AxisBuiltInUnit', 'aspose.words_foss.model.drawing.charts.axisbuiltinunit', 'AxisBuiltInUnit')
    ChartDataPointCollection = _lazy_import(globals(), 'ChartDataPointCollection', 'aspose.words_foss.model.drawing.charts.chartdatapointcollection', 'ChartDataPointCollection')
    ChartLegend = _lazy_import(globals(), 'ChartLegend', 'aspose.words_foss.model.drawing.charts.chartlegend', 'ChartLegend')
    ChartNumberFormat = _lazy_import(globals(), 'ChartNumberFormat', 'aspose.words_foss.model.drawing.charts.chartnumberformat', 'ChartNumberFormat')
    write_text_properties = _lazy_import(globals(), 'write_text_properties', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1', 'write_text_properties')
    write_tx = _lazy_import(globals(), 'write_tx', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1', 'write_tx')
    write_wrapped_boolean_if_true = _lazy_import(globals(), 'write_wrapped_boolean_if_true', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1', 'write_wrapped_boolean_if_true')
    write_marker = _lazy_import(globals(), 'write_marker', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2', 'write_marker')
    write_picture_options = _lazy_import(globals(), 'write_picture_options', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2', 'write_picture_options')
    write_shape_properties = _lazy_import(globals(), 'write_shape_properties', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2', 'write_shape_properties')
    DmlChartDataPointAttr = _lazy_import(globals(), 'DmlChartDataPointAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr', 'DmlChartDataPointAttr')
    DmlChartTrendlineAttr = _lazy_import(globals(), 'DmlChartTrendlineAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlineattr', 'DmlChartTrendlineAttr')
    PositionAlignment = _lazy_import(globals(), 'PositionAlignment', 'aspose.words_foss.model.drawing.charts.core.simpletypes.positionalignment', 'PositionAlignment')
    SidePosition = _lazy_import(globals(), 'SidePosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.sideposition', 'SidePosition')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.axisdisplayunit import AxisDisplayUnit
    from aspose.words_foss.model.drawing.charts.chartlegendentry import ChartLegendEntry
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointpr import DmlChartDataPointPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumformat import DmlChartNumFormat
    from aspose.words_foss.model.drawing.charts.core.dmlcharttitle import DmlChartTitle
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendline import DmlChartTrendline
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlinelabel import DmlChartTrendlineLabel
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlinepr import DmlChartTrendlinePr
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder


def write_data_point_attr(pr: DmlChartDataPointPr, attr: DmlChartDataPointAttr, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    val = pr.get_direct_property(attr)
    if val is None:
        return

    builder = writer.builder
    if attr == DmlChartDataPointAttr.Index:
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("idx", isChartEx), "val", val)
    elif attr == DmlChartDataPointAttr.Explosion:
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("explosion", isChartEx), "val", val)
    elif attr == DmlChartDataPointAttr.InvertIfNegative:
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("invertIfNegative", isChartEx), "val", val)
    elif attr == DmlChartDataPointAttr.Bubble3D:
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("bubble3D", isChartEx), "val", val)
    elif attr == DmlChartDataPointAttr.Marker:
        write_marker(val, writer, isChartEx)
    elif attr == DmlChartDataPointAttr.SpPr:
        write_shape_properties(val, writer, isChartEx)
    elif attr == DmlChartDataPointAttr.PictureOptions:
        write_picture_options(val, builder, isChartEx)
    elif attr == DmlChartDataPointAttr.Extensions:
        dmlextensionlistwriter.write(dmlchartcommonwriter.get_tag_prefix(isChartEx), val, writer)


def write_data_points(series: ChartSeries, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    write_invert_if_negative = ChartDataPointCollection.supports_invert_if_negative(series.chart.chart_type)

    builder = writer.builder
    for dpt in series.data_points.materialized_data_points:
        if not dpt.has_non_default_formatting:
            continue

        data_pt_name = "dataPt" if isChartEx else "dPt"
        builder.start_element(dmlchartcommonwriter.get_tag_name(data_pt_name, isChartEx))
        point_pr = dpt.point_pr
        if isChartEx:
            builder.write_attribute("idx", dpt.index)
        else:
            write_data_point_attr(point_pr, DmlChartDataPointAttr.Index, writer, isChartEx)

            # 'invertIfNegative' is written for all materialized data points in the charts
            # where the collection (series) always writes it.
            if write_invert_if_negative or point_pr.is_property_specified(DmlChartDataPointAttr.InvertIfNegative):
                builder.write_element_with_attributes(
                    dmlchartcommonwriter.get_tag_name("invertIfNegative", False),
                    "val",
                    dpt.invert_if_negative)

            write_data_point_attr(point_pr, DmlChartDataPointAttr.Bubble3D, writer, isChartEx)
            write_data_point_attr(point_pr, DmlChartDataPointAttr.Explosion, writer, isChartEx)
            write_data_point_attr(point_pr, DmlChartDataPointAttr.Marker, writer, isChartEx)
            write_data_point_attr(point_pr, DmlChartDataPointAttr.PictureOptions, writer, isChartEx)
        write_data_point_attr(point_pr, DmlChartDataPointAttr.SpPr, writer, isChartEx)
        write_data_point_attr(point_pr, DmlChartDataPointAttr.Extensions, writer, isChartEx)
        builder.end_element(dmlchartcommonwriter.get_tag_name(data_pt_name, isChartEx))


def write_display_units(dispUnits: AxisDisplayUnit, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if (dispUnits is None) or not dispUnits.is_defined:
        return

    builder = writer.builder
    element_name = "units" if isChartEx else "dispUnits"

    builder.start_element(dmlchartcommonwriter.get_tag_name(element_name, isChartEx))

    if dispUnits.unit != AxisBuiltInUnit.None_:
        if isChartEx:
            if dispUnits.unit != AxisBuiltInUnit.Custom:
                builder.write_attribute("unit", dmlchartsenum.built_in_unit_to_dml(dispUnits.unit))
        else:
            if dispUnits.unit != AxisBuiltInUnit.Custom:
                builder.write_element_with_attributes(
                    dmlchartcommonwriter.get_tag_name("builtInUnit", isChartEx),
                    "val",
                    dmlchartsenum.built_in_unit_to_dml(dispUnits.unit))
            else:
                builder.write_element_with_attributes(
                    dmlchartcommonwriter.get_tag_name("custUnit", isChartEx),
                    "val",
                    formatterpal.double_to_str_roundtrip(dispUnits.custom_unit))

    write_display_units_label(dispUnits.label, writer, isChartEx)
    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx),
        dispUnits.extensions,
        writer)

    builder.end_element(dmlchartcommonwriter.get_tag_name(element_name, isChartEx))


def write_display_units_label(dispUnitsLbl: DmlChartTitle, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if dispUnitsLbl is None:
        return

    builder = writer.builder
    element_name = "unitsLabel" if isChartEx else "dispUnitsLbl"

    builder.start_element(dmlchartcommonwriter.get_tag_name(element_name, isChartEx))

    if not isChartEx:
        dmlchartcommonwriter.write_manual_layout(
            dmlchartcommonwriter.get_tag_prefix(isChartEx),
            dispUnitsLbl.layout,
            writer,
            isChartEx)

    write_shape_properties(dispUnitsLbl.sp_pr, writer, isChartEx)
    write_text_properties(dispUnitsLbl.tx_pr, writer, isChartEx)
    write_tx(dispUnitsLbl.tx, writer, isChartEx)

    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx),
        dispUnitsLbl.extensions,
        writer)

    builder.end_element(dmlchartcommonwriter.get_tag_name(element_name, isChartEx))


def write_legend(legend: ChartLegend, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if (legend is None) or not legend.is_visible:
        return

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("legend", isChartEx))

    if isChartEx:
        if legend.side_position != ChartLegend.ChartExDefaultSidePosition:
            builder.write_attribute("pos", dmlchartsenum.side_position_to_dml(legend.side_position))
        if legend.position_alignment != PositionAlignment.Center:
            builder.write_attribute("align", dmlchartsenum.position_alignment_to_dml(legend.position_alignment))

        builder.write_attribute_if_true(dmlchartcommonwriter.__overlay, legend.overlay)
    else:
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name("legendPos", isChartEx),
            "val",
            dmlchartsenum.legend_position_to_dml(legend.position))

        for entry in legend.legend_entries.materialized_legend_entries:
            write_legend_entry(entry, writer, isChartEx)

        dmlchartcommonwriter.write_manual_layout(
            dmlchartcommonwriter.get_tag_prefix(isChartEx),
            legend.layout,
            writer,
            isChartEx)
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name(dmlchartcommonwriter.__overlay, isChartEx),
            "val",
            legend.overlay)

    write_shape_properties(legend.sp_pr, writer, isChartEx)
    write_text_properties(legend.tx_pr, writer, isChartEx)
    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx),
        legend.extensions,
        writer)

    builder.end_element(dmlchartcommonwriter.get_tag_name("legend", isChartEx))


def write_legend_entry(entry: ChartLegendEntry, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if not entry.has_non_default_formatting:
        return

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("legendEntry", isChartEx))
    builder.write_element_with_attributes(
        dmlchartcommonwriter.get_tag_name("idx", isChartEx),
        "val",
        entry.index)
    write_wrapped_boolean_if_true(
        dmlchartcommonwriter.get_tag_name("delete", isChartEx),
        entry.is_hidden,
        builder)
    write_text_properties(entry.tx_pr, writer, isChartEx)
    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx),
        entry.extensions,
        writer)
    builder.end_element(dmlchartcommonwriter.get_tag_name("legendEntry", isChartEx))


def write_number_format(format: DmlChartNumFormat, builder: NrxXmlBuilder, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if format is None:
        return

    builder.start_element(dmlchartcommonwriter.get_tag_name("numFmt", isChartEx))
    builder.write_attribute(
        "formatCode",
        format.source_format_code if format.source_format_code else ChartNumberFormat.GeneralFormatCode)
    builder.write_attribute("sourceLinked", format.source_linked)
    builder.end_element(dmlchartcommonwriter.get_tag_name("numFmt", isChartEx))


def write_title(title: DmlChartTitle, writer: IDmlShapeWriterContext, isAutoTitleDeleted: bool, isChartEx: bool, isAxisTitle: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if (title is None) or isAutoTitleDeleted:
        return

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("title", isChartEx))

    # For the axis title these attributes make MS Word 2019 fail to open the file.
    if isChartEx and (not isAxisTitle):
        if title.side_position != SidePosition.Top:
            builder.write_attribute("pos", dmlchartsenum.side_position_to_dml(title.side_position))
        if title.position_alignment != PositionAlignment.Center:
            builder.write_attribute("align", dmlchartsenum.position_alignment_to_dml(title.position_alignment))

        builder.write_attribute_if_true(dmlchartcommonwriter.__overlay, title.overlay)

    write_tx(title.tx, writer, isChartEx)
    if not isChartEx:
        dmlchartcommonwriter.write_manual_layout(
            dmlchartcommonwriter.get_tag_prefix(isChartEx),
            title.layout,
            writer,
            isChartEx)
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name(dmlchartcommonwriter.__overlay, isChartEx),
            "val",
            title.overlay)
    write_shape_properties(title.sp_pr, writer, isChartEx)
    write_text_properties(title.tx_pr, writer, isChartEx)
    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx),
        title.extensions,
        writer)

    builder.end_element(dmlchartcommonwriter.get_tag_name("title", isChartEx))


def write_trend_lines(trendlines: list[DmlChartTrendline], writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    builder = writer.builder

    for trendline in trendlines:
        builder.start_element(dmlchartcommonwriter.get_tag_name("trendline", isChartEx))
        trendline_pr = trendline.trendline_pr
        write_trendline_arrt(trendline_pr, DmlChartTrendlineAttr.Name, writer, isChartEx)
        write_trendline_arrt(trendline_pr, DmlChartTrendlineAttr.SpPr, writer, isChartEx)
        write_trendline_arrt(trendline_pr, DmlChartTrendlineAttr.TrendlineType, writer, isChartEx)
        write_trendline_arrt(trendline_pr, DmlChartTrendlineAttr.Order, writer, isChartEx)
        write_trendline_arrt(trendline_pr, DmlChartTrendlineAttr.Period, writer, isChartEx)
        write_trendline_arrt(trendline_pr, DmlChartTrendlineAttr.Forward, writer, isChartEx)
        write_trendline_arrt(trendline_pr, DmlChartTrendlineAttr.Backward, writer, isChartEx)
        write_trendline_arrt(trendline_pr, DmlChartTrendlineAttr.Intercept, writer, isChartEx)
        write_trendline_arrt(trendline_pr, DmlChartTrendlineAttr.DispRSqr, writer, isChartEx)
        write_trendline_arrt(trendline_pr, DmlChartTrendlineAttr.DispEq, writer, isChartEx)
        write_trendline_arrt(trendline_pr, DmlChartTrendlineAttr.TrendlineLbl, writer, isChartEx)
        write_trendline_arrt(trendline_pr, DmlChartTrendlineAttr.Extensions, writer, isChartEx)
        builder.end_element(dmlchartcommonwriter.get_tag_name("trendline", isChartEx))


def write_trendline_arrt(pr: DmlChartTrendlinePr, attr: DmlChartTrendlineAttr, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    val = pr.get_direct_property(attr)
    if val is None:
        return

    builder = writer.builder
    if attr == DmlChartTrendlineAttr.Backward:
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("backward", isChartEx), "val", val)
    elif attr == DmlChartTrendlineAttr.DispEq:
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("dispEq", isChartEx), "val", val)
    elif attr == DmlChartTrendlineAttr.DispRSqr:
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("dispRSqr", isChartEx), "val", val)
    elif attr == DmlChartTrendlineAttr.Forward:
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("forward", isChartEx), "val", val)
    elif attr == DmlChartTrendlineAttr.Intercept:
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("intercept", isChartEx), "val", val)
    elif attr == DmlChartTrendlineAttr.Name:
        builder.write_element(dmlchartcommonwriter.get_tag_name("name", isChartEx), val)
    elif attr == DmlChartTrendlineAttr.Order:
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("order", isChartEx), "val", val)
    elif attr == DmlChartTrendlineAttr.Period:
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("period", isChartEx), "val", val)
    elif attr == DmlChartTrendlineAttr.SpPr:
        write_shape_properties(val, writer, isChartEx)
    elif attr == DmlChartTrendlineAttr.TrendlineLbl:
        write_trendline_lbl(val, writer, isChartEx)
    elif attr == DmlChartTrendlineAttr.TrendlineType:
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name("trendlineType", isChartEx),
            "val",
            dmlchartsenum.trendline_type_to_dml(val))
    elif attr == DmlChartTrendlineAttr.Extensions:
        dmlextensionlistwriter.write(dmlchartcommonwriter.get_tag_prefix(isChartEx), val, writer)


def write_trendline_lbl(lbl: DmlChartTrendlineLabel, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if lbl is None:
        return

    builder = writer.builder
    builder.start_element(dmlchartcommonwriter.get_tag_name("trendlineLbl", isChartEx))
    dmlchartcommonwriter.write_manual_layout(
        dmlchartcommonwriter.get_tag_prefix(isChartEx),
        lbl.layout,
        writer,
        isChartEx)
    write_number_format(lbl.num_fmt, builder, isChartEx)
    write_shape_properties(lbl.sp_pr, writer, isChartEx)
    write_tx(lbl.tx, writer, isChartEx)
    write_text_properties(lbl.tx_pr, writer, isChartEx)
    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx),
        lbl.extensions,
        writer)
    builder.end_element(dmlchartcommonwriter.get_tag_name("trendlineLbl", isChartEx))