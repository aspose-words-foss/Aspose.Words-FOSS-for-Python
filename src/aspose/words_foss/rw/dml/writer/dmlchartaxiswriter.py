from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.charts.axiscategorytype import AxisCategoryType
    from aspose.words_foss.model.drawing.charts.axiscrosses import AxisCrosses
    from aspose.words_foss.model.drawing.charts.axisticklabelposition import AxisTickLabelPosition
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartaxistype import ChartAxisType
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs import DmlChartAxisAttrs
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.charts.core.simpletypes.labelalignment import LabelAlignment
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    AxisCategoryType = _lazy_import(globals(), 'AxisCategoryType', 'aspose.words_foss.model.drawing.charts.axiscategorytype', 'AxisCategoryType')
    AxisCrosses = _lazy_import(globals(), 'AxisCrosses', 'aspose.words_foss.model.drawing.charts.axiscrosses', 'AxisCrosses')
    AxisTickLabelPosition = _lazy_import(globals(), 'AxisTickLabelPosition', 'aspose.words_foss.model.drawing.charts.axisticklabelposition', 'AxisTickLabelPosition')
    ChartAxisType = _lazy_import(globals(), 'ChartAxisType', 'aspose.words_foss.model.drawing.charts.chartaxistype', 'ChartAxisType')
    DmlChartAxisAttrs = _lazy_import(globals(), 'DmlChartAxisAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs', 'DmlChartAxisAttrs')
    LabelAlignment = _lazy_import(globals(), 'LabelAlignment', 'aspose.words_foss.model.drawing.charts.core.simpletypes.labelalignment', 'LabelAlignment')
    dmlchartcommonwriter = _lazy_import(globals(), 'dmlchartcommonwriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartcommonwriter')
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')


def get_tag_name(localName: str, isChartEx: bool) -> str:
    return dmlchartcommonwriter.get_tag_name(localName, isChartEx)


def get_tag_prefix(isChartEx: bool) -> str:
    return dmlchartcommonwriter.get_tag_prefix(isChartEx)


def write(axis: ChartAxis, writer: DocxDocumentWriterBase) -> None:
    axis_type = axis.type_
    if axis_type == ChartAxisType.Category:
        if axis.is_date_category_axis:
            write_date_axis(axis, writer)
        else:
            write_category_axis(axis, writer)
    elif axis_type == ChartAxisType.Series:
        write_series_axis(axis, writer)
    elif axis_type == ChartAxisType.Value:
        write_value_axis(axis, writer)
    else:
        raise ArgumentException("Unexpected axis type.")


def write_axis_common(axis: ChartAxis, writer: DocxDocumentWriterBase, isChartEx: bool) -> None:
    builder = writer.current_builder

    if not isChartEx:
        builder.write_element_with_attributes(get_tag_name("axId", isChartEx), "val", axis.ax_id)
        dmlchartcommonwriter.write_scaling(axis.scaling, writer, isChartEx)
        builder.write_element_with_attributes(get_tag_name("delete", isChartEx), "val", axis.hidden)
        builder.write_element_with_attributes(
            get_tag_name("axPos", isChartEx),
            "val",
            dmlchartsenum.axis_position_to_dml(axis.ax_pos),
        )
    dmlchartcommonwriter.write_gridlines("majorGridlines", axis.major_gridlines, writer, isChartEx)
    dmlchartcommonwriter.write_gridlines("minorGridlines", axis.minor_gridlines, writer, isChartEx)
    dmlchartcommonwriter.write_title(
        axis.title_internal, writer, axis.title_deleted, isChartEx, True
    )
    dmlchartcommonwriter.write_number_format(axis.num_fmt, builder, isChartEx)

    dmlchartcommonwriter.write_tick_marks(
        "majorTickMarks" if isChartEx else "majorTickMark",
        axis.major_tick_mark,
        axis.major_tick_mark_extensions,
        writer,
        isChartEx,
    )
    dmlchartcommonwriter.write_tick_marks(
        "minorTickMarks" if isChartEx else "minorTickMark",
        axis.minor_tick_mark,
        axis.minor_tick_mark_extensions,
        writer,
        isChartEx,
    )

    if isChartEx:
        if axis.are_tick_labels_visible or (
            axis.tick_label_extensions is not None and axis.tick_label_extensions.count > 0
        ):
            builder.start_element(get_tag_name("tickLabels", isChartEx))
            dmlextensionlistwriter.write(
                get_tag_prefix(isChartEx), axis.tick_label_extensions, writer
            )
            builder.end_element(get_tag_name("tickLabels", isChartEx))
    else:
        tick_lbl_pos = axis.chart_axis_pr.get_direct_property(DmlChartAxisAttrs.TickLblPos)
        if tick_lbl_pos is not None:
            builder.write_element_with_attributes(
                get_tag_name("tickLblPos", isChartEx),
                "val",
                dmlchartsenum.tick_label_position_to_dml(
                    AxisTickLabelPosition(tick_lbl_pos)
                ),
            )

    dmlchartcommonwriter.write_shape_properties(axis.sp_pr, writer, isChartEx)
    axis_tx_pr = axis.chart_axis_pr.get_property(DmlChartAxisAttrs.TxPr)
    dmlchartcommonwriter.write_text_properties(axis_tx_pr, writer, isChartEx)

    if not isChartEx:
        builder.write_element_with_attributes(get_tag_name("crossAx", isChartEx), "val", axis.cross_ax)

        if axis.crosses == AxisCrosses.Custom:
            builder.write_element_with_attributes(
                get_tag_name("crossesAt", isChartEx),
                "val",
                formatterpal.double_to_str(axis.crosses_at),
            )
        else:
            builder.write_element_with_attributes(
                get_tag_name("crosses", isChartEx),
                "val",
                dmlchartsenum.crosses_to_dml(axis.crosses),
            )


def write_category_axis(axis: ChartAxis, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element(get_tag_name("catAx", False))

    write_axis_common(axis, writer, False)

    builder.write_element_with_attributes(
        get_tag_name("auto", False),
        "val",
        axis.category_type == AxisCategoryType.Automatic,
    )
    if axis.lbl_algn != LabelAlignment.Default:
        builder.write_element_with_attributes(
            get_tag_name("lblAlgn", False),
            "val",
            dmlchartsenum.label_alignment_to_dml(axis.lbl_algn),
        )
    builder.write_element_with_attributes(
        get_tag_name("lblOffset", False), "val", axis.tick_labels.offset
    )
    if not axis.tick_labels.is_auto_spacing:
        builder.write_element_with_attributes(
            get_tag_name("tickLblSkip", False), "val", axis.tick_labels.spacing
        )
    if not axis.tick_mark_spacing_is_auto:
        builder.write_element_with_attributes(
            get_tag_name("tickMarkSkip", False), "val", axis.tick_mark_spacing
        )
    builder.write_element_with_attributes(
        get_tag_name("noMultiLvlLbl", False), "val", axis.no_multi_lvl_lbl
    )

    dmlextensionlistwriter.write(get_tag_prefix(False), axis.extensions, writer)

    builder.end_element(get_tag_name("catAx", False))


def write_category_scaling(axis: ChartAxis, builder: DocxBuilder) -> None:
    builder.start_element(get_tag_name("catScaling", True))

    dmlchartcommonwriter.write_double_or_automatic_attribute(
        "gapWidth", axis.scaling.gap_width, builder
    )

    builder.end_element(get_tag_name("catScaling", True))


def write_chart_ex_axis(axis: ChartAxis, writer: DocxDocumentWriterBase) -> None:
    chart_ex = axis.chart

    if chart_ex.is_stub_axis(axis.ax_id):
        return

    builder = writer.current_builder

    builder.start_element(get_tag_name("axis", True))

    builder.write_attribute("id", axis.ax_id)
    if axis.hidden:
        builder.write_attribute("hidden", axis.hidden)

    if axis.is_category:
        write_category_scaling(axis, builder)
    else:
        write_value_scaling(axis, builder)

    dmlchartcommonwriter.write_display_units(axis.display_unit, writer, True)

    write_axis_common(axis, writer, True)

    dmlextensionlistwriter.write(get_tag_prefix(True), axis.extensions, writer)

    builder.end_element(get_tag_name("axis", True))


def write_date_axis(axis: ChartAxis, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element(get_tag_name("dateAx", False))

    write_axis_common(axis, writer, False)

    dmlchartcommonwriter.write_wrapped_boolean_if_true(
        get_tag_name("auto", False),
        axis.category_type == AxisCategoryType.Automatic,
        builder,
    )
    builder.write_element_with_attributes(
        get_tag_name("lblOffset", False), "val", axis.tick_labels.offset
    )
    builder.write_element_with_attributes(
        get_tag_name("baseTimeUnit", False),
        "val",
        dmlchartsenum.time_unit_to_dml(axis.base_time_unit),
    )
    if not axis.major_unit_is_auto:
        builder.write_element_with_attributes(
            get_tag_name("majorUnit", False),
            "val",
            formatterpal.double_to_str_roundtrip(axis.major_unit),
        )
    builder.write_element_with_attributes(
        get_tag_name("majorTimeUnit", False),
        "val",
        dmlchartsenum.time_unit_to_dml(axis.major_unit_scale),
    )
    if not axis.minor_unit_is_auto:
        builder.write_element_with_attributes(
            get_tag_name("minorUnit", False),
            "val",
            formatterpal.double_to_str_roundtrip(axis.minor_unit),
        )
    builder.write_element_with_attributes(
        get_tag_name("minorTimeUnit", False),
        "val",
        dmlchartsenum.time_unit_to_dml(axis.minor_unit_scale),
    )

    dmlextensionlistwriter.write(get_tag_prefix(False), axis.extensions, writer)

    builder.end_element(get_tag_name("dateAx", False))


def write_series_axis(axis: ChartAxis, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element(get_tag_name("serAx", False))

    write_axis_common(axis, writer, False)

    if not axis.tick_labels.is_auto_spacing:
        builder.write_element_with_attributes(
            get_tag_name("tickLblSkip", False), "val", axis.tick_labels.spacing
        )
    if not axis.tick_mark_spacing_is_auto:
        builder.write_element_with_attributes(
            get_tag_name("tickMarkSkip", False), "val", axis.tick_mark_spacing
        )

    dmlextensionlistwriter.write(get_tag_prefix(False), axis.extensions, writer)

    builder.end_element(get_tag_name("serAx", False))


def write_value_axis(axis: ChartAxis, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element(get_tag_name("valAx", False))

    write_axis_common(axis, writer, False)

    builder.write_element_with_attributes(
        get_tag_name("crossBetween", False),
        "val",
        dmlchartsenum.cross_between_to_dml(axis.cross_between),
    )

    if not axis.major_unit_is_auto:
        builder.write_element_with_attributes(
            get_tag_name("majorUnit", False),
            "val",
            formatterpal.double_to_str_roundtrip(axis.major_unit),
        )

    if not axis.minor_unit_is_auto:
        builder.write_element_with_attributes(
            get_tag_name("minorUnit", False),
            "val",
            formatterpal.double_to_str_roundtrip(axis.minor_unit),
        )

    dmlchartcommonwriter.write_display_units(axis.display_unit, writer, False)

    dmlextensionlistwriter.write(get_tag_prefix(False), axis.extensions, writer)

    builder.end_element(get_tag_name("valAx", False))


def write_value_scaling(axis: ChartAxis, builder: DocxBuilder) -> None:
    builder.start_element(get_tag_name("valScaling", True))

    if axis.scaling.maximum_is_defined:
        dmlchartcommonwriter.write_axis_bound("max", axis.scaling.maximum, builder)
    if axis.scaling.minimum_is_defined:
        dmlchartcommonwriter.write_axis_bound("min", axis.scaling.minimum, builder)
    dmlchartcommonwriter.write_double_or_automatic_attribute(
        "majorUnit", axis.major_unit_pr, builder
    )
    dmlchartcommonwriter.write_double_or_automatic_attribute(
        "minorUnit", axis.minor_unit_pr, builder
    )

    builder.end_element(get_tag_name("valScaling", True))