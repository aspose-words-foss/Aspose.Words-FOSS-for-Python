from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlshapepropertieswriter
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_text_properties
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_tx
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2 import write_marker
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2 import write_shape_properties
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2 import write_wrapped_sp_pr
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_3 import write_number_format
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutattr import DmlChartSeriesLayoutAttr
else:
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlshapepropertieswriter = _lazy_import(globals(), 'dmlshapepropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapepropertieswriter')
    write_text_properties = _lazy_import(globals(), 'write_text_properties', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1', 'write_text_properties')
    write_tx = _lazy_import(globals(), 'write_tx', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1', 'write_tx')
    write_marker = _lazy_import(globals(), 'write_marker', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2', 'write_marker')
    write_shape_properties = _lazy_import(globals(), 'write_shape_properties', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2', 'write_shape_properties')
    write_wrapped_sp_pr = _lazy_import(globals(), 'write_wrapped_sp_pr', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2', 'write_wrapped_sp_pr')
    write_number_format = _lazy_import(globals(), 'write_number_format', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_3', 'write_number_format')
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartSeriesLayoutAttr = _lazy_import(globals(), 'DmlChartSeriesLayoutAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutattr', 'DmlChartSeriesLayoutAttr')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartdatalabel import ChartDataLabel
    from aspose.words_foss.model.drawing.charts.chartdatalabelcollection import ChartDataLabelCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr import DmlChartDataLabelPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartformatoverride import DmlChartFormatOverride
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpivotformats import DmlChartPivotFormats
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutpr import DmlChartSeriesLayoutPr
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder


def write_data_label(label: ChartDataLabel, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if label is None or (isChartEx and label.is_hidden):
        return

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("dataLabel" if isChartEx else "dLbl", isChartEx))

    if isChartEx:
        builder.write_attribute("idx", label.index)
        position = label.label_pr.get_direct_property(DmlChartDataLabelAttrs.DLblPos)
        if position is not None:
            builder.write_attribute("pos", dmlchartsenum.data_label_position_to_dml(position))

    write_data_label_properties(dmlchartcommonwriter.get_tag_prefix(isChartEx), label.label_pr, writer, isChartEx, label.is_hidden)

    builder.end_element(dmlchartcommonwriter.get_tag_name("dataLabel" if isChartEx else "dLbl", isChartEx))


def write_data_label_attr(prefix: str, labelPr: DmlChartDataLabelPr, attr: DmlChartDataLabelAttrs, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    builder = writer.builder
    value = labelPr.get_direct_property(attr)
    if value is None:
        return

    if attr == DmlChartDataLabelAttrs.Delete:
        builder.write_element_with_attributes(f"{prefix}:delete", "val", value)
    elif attr == DmlChartDataLabelAttrs.DLblPos:
        builder.write_element_with_attributes(f"{prefix}:dLblPos", "val", dmlchartsenum.data_label_position_to_dml(value))
    elif attr == DmlChartDataLabelAttrs.Idx:
        builder.write_element_with_attributes(f"{prefix}:idx", "val", value)
    elif attr == DmlChartDataLabelAttrs.Layout:
        dmlchartcommonwriter.write_manual_layout(prefix, value, writer, isChartEx)
    elif attr == DmlChartDataLabelAttrs.NumFmt:
        write_number_format(value, builder, isChartEx)
    elif attr == DmlChartDataLabelAttrs.Separator:
        builder.write_element(f"{prefix}:separator", value)
    elif attr == DmlChartDataLabelAttrs.ShowBubbleSize:
        builder.write_element_with_attributes(f"{prefix}:showBubbleSize", "val", value)
    elif attr == DmlChartDataLabelAttrs.ShowCatName:
        builder.write_element_with_attributes(f"{prefix}:showCatName", "val", value)
    elif attr == DmlChartDataLabelAttrs.ShowLegendKey:
        builder.write_element_with_attributes(f"{prefix}:showLegendKey", "val", value)
    elif attr == DmlChartDataLabelAttrs.ShowPercent:
        builder.write_element_with_attributes(f"{prefix}:showPercent", "val", value)
    elif attr == DmlChartDataLabelAttrs.ShowSerName:
        builder.write_element_with_attributes(f"{prefix}:showSerName", "val", value)
    elif attr == DmlChartDataLabelAttrs.ShowVal:
        builder.write_element_with_attributes(f"{prefix}:showVal", "val", value)
    elif attr == DmlChartDataLabelAttrs.ShowLeaderLines:
        builder.write_element_with_attributes(f"{prefix}:showLeaderLines", "val", value)
    elif attr == DmlChartDataLabelAttrs.ShowDataLabelsRange:
        builder.write_element_with_attributes(f"{prefix}:showDataLabelsRange", "val", value)
    elif attr == DmlChartDataLabelAttrs.SpPr:
        write_shape_properties(value, writer, isChartEx, prefix)
    elif attr == DmlChartDataLabelAttrs.ShapePr:
        dmlshapepropertieswriter.write(prefix, value, writer)
    elif attr == DmlChartDataLabelAttrs.Tx:
        write_tx(value, writer, isChartEx)
    elif attr == DmlChartDataLabelAttrs.TxPr:
        write_text_properties(value, writer, isChartEx)
    elif attr == DmlChartDataLabelAttrs.LeaderLines:
        write_wrapped_sp_pr(f"{prefix}:leaderLines", value, writer, False, isChartEx)
    elif attr == DmlChartDataLabelAttrs.XForSave:
        builder.write_element_with_attributes(f"{prefix}:xForSave", "val", value)
    elif attr == DmlChartDataLabelAttrs.FieldTable:
        # The property value is currently represented as list of raw-XML entries.
        entries = value
        write_data_label_field_table(prefix, entries, writer.builder)
    elif attr == DmlChartDataLabelAttrs.Extensions:
        dmlextensionlistwriter.write(dmlchartcommonwriter.get_tag_prefix(isChartEx), value, writer)


def write_data_label_extension_properties(prefix: str, labelPr: DmlChartDataLabelPr, writer: IDmlShapeWriterContext) -> None:
    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.Layout, writer, False)

    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.ShapePr, writer, False)
    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.TxPr, writer, False)

    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.FieldTable, writer, False)
    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.ShowDataLabelsRange, writer, False)
    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.ShowLeaderLines, writer, False)
    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.LeaderLines, writer, False)
    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.XForSave, writer, False)


def write_data_label_field_table(prefix: str, entries: list[str], builder: NrxXmlBuilder) -> None:
    if entries is None or len(entries) == 0:
        return

    elementName = f"{prefix}:dlblFieldTable"
    builder.start_element(elementName)

    # The entries are currently represented as raw-XML strings.
    for entry in entries:
        builder.write_raw(entry)

    builder.end_element(elementName)


def write_data_label_properties(prefix: str, labelPr: DmlChartDataLabelPr, writer: IDmlShapeWriterContext, isChartEx: bool, isHidden: bool) -> None:
    if not isChartEx:
        write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.Idx, writer, isChartEx)
        write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.Delete, writer, isChartEx)
        write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.Layout, writer, isChartEx)
        # WORDSNET-20461 If the data label is hidden we must not write this node,
        # otherwise Word will notify that file is corrupted.
        # I didnt found anything related in the specs, and found the solution comparing Word's and AW's output.
        # Libre Office have no that problem, looks like it's a bug in the Word.
        if not isHidden:
            write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.Tx, writer, isChartEx)
    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.NumFmt, writer, isChartEx)
    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.SpPr, writer, isChartEx)
    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.TxPr, writer, isChartEx)
    if isChartEx:
        write_data_label_visibility(prefix, labelPr, writer)
    # WORDSNET-20461 The description is above.
    elif not isHidden:
        write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.DLblPos, writer, isChartEx)
        write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.ShowLegendKey, writer, isChartEx)
        write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.ShowVal, writer, isChartEx)
        write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.ShowCatName, writer, isChartEx)
        write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.ShowSerName, writer, isChartEx)
        write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.ShowPercent, writer, isChartEx)
        write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.ShowBubbleSize, writer, isChartEx)
    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.Separator, writer, isChartEx)
    if not isChartEx:
        write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.ShowLeaderLines, writer, isChartEx)
        write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.LeaderLines, writer, isChartEx)
    write_data_label_attr(prefix, labelPr, DmlChartDataLabelAttrs.Extensions, writer, isChartEx)


def write_data_label_visibility(prefix: str, labelPr: DmlChartDataLabelPr, writer: IDmlShapeWriterContext) -> None:
    showSeries = labelPr.get_direct_property(DmlChartDataLabelAttrs.ShowSerName)
    showCategory = labelPr.get_direct_property(DmlChartDataLabelAttrs.ShowCatName)
    showValue = labelPr.get_direct_property(DmlChartDataLabelAttrs.ShowVal)

    if showSeries is not None or showCategory is not None or showValue is not None:
        writer.builder.write_element_with_attributes(
            f"{prefix}:visibility",
            "seriesName", showSeries,
            "categoryName", showCategory,
            "value", showValue)


def write_data_labels(dataLabels: ChartDataLabelCollection, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    labelPr = dataLabels.label_pr

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("dataLabels" if isChartEx else "dLbls", isChartEx))

    if isChartEx:
        position = labelPr.get_direct_property(DmlChartDataLabelAttrs.DLblPos)
        if position is not None:
            builder.write_attribute("pos", dmlchartsenum.data_label_position_to_dml(position))

    labels = dataLabels.get_labels_to_write()
    for label in labels:
        write_data_label(label, writer, isChartEx)

    write_data_label_properties(dmlchartcommonwriter.get_tag_prefix(isChartEx), dataLabels.label_pr, writer, isChartEx, False)

    if isChartEx:
        for label in labels:
            if label.is_hidden:
                builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("dataLabelHidden", True), "idx", label.index)

    builder.end_element(dmlchartcommonwriter.get_tag_name("dataLabels" if isChartEx else "dLbls", isChartEx))


def write_format_override(formatOverride: DmlChartFormatOverride, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("fmtOvr", isChartEx))
    builder.write_attribute("idx", formatOverride.index)

    if formatOverride.sp_pr is not None:
        write_shape_properties(formatOverride.sp_pr, writer, isChartEx)

    dmlextensionlistwriter.write(dmlchartcommonwriter.get_tag_prefix(isChartEx), formatOverride.extensions, writer)

    builder.end_element(dmlchartcommonwriter.get_tag_name("fmtOvr", isChartEx))


def write_layout_properties(layoutPr: DmlChartSeriesLayoutPr, writer: IDmlShapeWriterContext) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if layoutPr.count == 0:
        return

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("layoutPr", True))

    value = layoutPr.get_direct_property(DmlChartSeriesLayoutAttr.ParentLabelLayout)
    if value is not None:
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name("parentLabelLayout", True),
            "val", dmlchartsenum.parent_label_layout_to_dml(value))
    value = layoutPr.get_direct_property(DmlChartSeriesLayoutAttr.RegionLabelLayout)
    if value is not None:
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name("regionLabelLayout", True),
            "val", dmlchartsenum.region_label_layout_to_dml(value))
    builder.write_element_with_attributes(
        dmlchartcommonwriter.get_tag_name("visibility", True),
        "connectorLines", layoutPr.get_direct_property(DmlChartSeriesLayoutAttr.IsConnectorLinesVisible),
        "meanLine", layoutPr.get_direct_property(DmlChartSeriesLayoutAttr.IsMeanLineVisible),
        "meanMarker", layoutPr.get_direct_property(DmlChartSeriesLayoutAttr.IsMeanMarkerVisible),
        "nonoutliers", layoutPr.get_direct_property(DmlChartSeriesLayoutAttr.IsNonOutliersVisible),
        "outliers", layoutPr.get_direct_property(DmlChartSeriesLayoutAttr.IsOutliersVisible))
    value = layoutPr.get_direct_property(DmlChartSeriesLayoutAttr.IsAggregation)
    if value is not None:
        builder.write_empty_element(dmlchartcommonwriter.get_tag_name("aggregation", True))
    dmlchartcommonwriter.write_binning(layoutPr.get_direct_property(DmlChartSeriesLayoutAttr.Binning), writer)
    value = layoutPr.get_direct_property(DmlChartSeriesLayoutAttr.QuartileMethod)
    if value is not None:
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name("statistics", True),
            "quartileMethod", dmlchartsenum.quartile_method_to_dml(value))
    write_subtotals(layoutPr.get_direct_property(DmlChartSeriesLayoutAttr.Subtotals), builder)
    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(True),
        layoutPr.get_direct_property(DmlChartSeriesLayoutAttr.Extensions),
        writer)

    builder.end_element(dmlchartcommonwriter.get_tag_name("layoutPr", True))


def write_pivot_fmts(pivotFmts: DmlChartPivotFormats, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if pivotFmts is None:
        return

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("pivotFmts", isChartEx))

    for fmt in pivotFmts.fmts.values:
        builder.start_element(dmlchartcommonwriter.get_tag_name("pivotFmt", isChartEx))
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("idx", isChartEx), "val", fmt.index)
        write_shape_properties(fmt.sp_pr, writer, isChartEx)
        write_text_properties(fmt.tx_pr, writer, isChartEx)
        write_marker(fmt.marker, writer, isChartEx)
        write_data_label(fmt.d_lbl, writer, isChartEx)
        dmlextensionlistwriter.write(dmlchartcommonwriter.get_tag_prefix(isChartEx), fmt.extensions, writer)
        builder.end_element(dmlchartcommonwriter.get_tag_name("pivotFmt", isChartEx))

    builder.end_element(dmlchartcommonwriter.get_tag_name("pivotFmts", isChartEx))


def write_subtotals(subtotals: list[int], builder: NrxXmlBuilder) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if subtotals is None or len(subtotals) == 0:
        return

    builder.start_element(dmlchartcommonwriter.get_tag_name("subtotals", True))

    for index in subtotals:
        builder.write_element_with_attributes(dmlchartcommonwriter.get_tag_name("idx", True), "val", index)

    builder.end_element(dmlchartcommonwriter.get_tag_name("subtotals", True))