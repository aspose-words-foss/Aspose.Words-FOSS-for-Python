from __future__ import annotations
from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_data, write_data_source, write_protection, write_text_properties, write_tx, write_value_collection, write_wrapped_boolean_if_true
from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2 import write_band_formats, write_error_bars, write_gridlines, write_marker, write_picture_options, write_shape_properties, write_surface, write_up_down_bars, write_view_3_d, write_wrapped_sp_pr
from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_3 import write_data_points, write_display_units, write_legend, write_number_format, write_title, write_trend_lines
from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_4 import write_data_label_extension_properties, write_data_labels, write_format_override, write_layout_properties, write_pivot_fmts
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import get_value_collection_tag_name
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import get_value_ref_tag_name
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_chart_value_levels
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_chart_value_point
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_formula
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_rich
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_tx_data
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_value_ref
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2 import write_double_if_not_default
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2 import write_marker_attr
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_2 import write_wrapped_double_if_not_zero
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_3 import write_data_point_attr
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_3 import write_display_units_label
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_3 import write_legend_entry
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_3 import write_trendline_arrt
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_3 import write_trendline_lbl
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_4 import write_data_label
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_4 import write_data_label_attr
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_4 import write_data_label_field_table
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_4 import write_data_label_properties
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_4 import write_data_label_visibility
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_4 import write_subtotals
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.charts.axisbound import AxisBound
    from aspose.words_foss.model.drawing.charts.axisscaletype import AxisScaleType
    from aspose.words_foss.model.drawing.charts.axisscaling import AxisScaling
    from aspose.words_foss.model.drawing.charts.axistickmark import AxisTickMark
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningattr import DmlChartBinningAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningpr import DmlChartBinningPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmanuallayout import DmlChartManualLayout
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpivotsource import DmlChartPivotSource
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecolors import DmlChartValueColors
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic import DoubleOrAutomatic
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.model.drawing.charts.core.simpletypes.intervalclosedside import IntervalClosedSide
    from aspose.words_foss.model.drawing.charts.core.simpletypes.layoutmode import LayoutMode
    from aspose.words_foss.model.drawing.charts.core.simpletypes.layouttarget import LayoutTarget
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.words_foss.rw.dml.writer import dmlcolorwriter
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    AxisScaleType = _lazy_import(globals(), 'AxisScaleType', 'aspose.words_foss.model.drawing.charts.axisscaletype', 'AxisScaleType')
    DmlChartBinningAttr = _lazy_import(globals(), 'DmlChartBinningAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningattr', 'DmlChartBinningAttr')
    IntervalClosedSide = _lazy_import(globals(), 'IntervalClosedSide', 'aspose.words_foss.model.drawing.charts.core.simpletypes.intervalclosedside', 'IntervalClosedSide')
    LayoutMode = _lazy_import(globals(), 'LayoutMode', 'aspose.words_foss.model.drawing.charts.core.simpletypes.layoutmode', 'LayoutMode')
    LayoutTarget = _lazy_import(globals(), 'LayoutTarget', 'aspose.words_foss.model.drawing.charts.core.simpletypes.layouttarget', 'LayoutTarget')
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    dmlcolorwriter = _lazy_import(globals(), 'dmlcolorwriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolorwriter')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')

__overlay: str = "overlay"


@overload
def get_tag_name(localName: str, isChartEx: bool, /) -> str: ...
@overload
def get_tag_name(prefix: str, localName: str, /) -> str: ...
def get_tag_name(localName: str, isChartEx: bool | str, /) -> str:
    if isinstance(isChartEx, str):
        prefix = localName
        local_name = isChartEx
    else:
        prefix = get_tag_prefix(isChartEx)
        local_name = localName
    prefix = '' if prefix is None else prefix
    local_name = '' if local_name is None else local_name
    return f"{prefix}:{local_name}"


def get_tag_prefix(isChartEx: bool) -> str:
    return "cx" if isChartEx else "c"


def write_axis_bound(name: str, value: AxisBound, builder: NrxXmlBuilder) -> None:
    if value.is_auto:
        builder.write_attribute(name, "auto")
    else:
        builder.write_attribute(name, value.value)


def write_binning(binningPr: DmlChartBinningPr, writer: IDmlShapeWriterContext) -> None:
    if binningPr is None or binningPr.count == 0:
        return

    builder = writer.builder

    builder.start_element(get_tag_name("binning", True))

    value = binningPr.get_direct_property(DmlChartBinningAttr.IntervalClosed)
    if value is not None:
        builder.write_attribute(
            "intervalClosed",
            dmlchartsenum.interval_closed_side_to_dml(IntervalClosedSide(value)))
    write_double_or_automatic_attribute(
        "underflow", binningPr.get_direct_property(DmlChartBinningAttr.Underflow), builder)
    write_double_or_automatic_attribute(
        "overflow", binningPr.get_direct_property(DmlChartBinningAttr.Overflow), builder)

    value = binningPr.get_direct_property(DmlChartBinningAttr.BinSize)
    if value is not None:
        builder.write_element_with_attributes(get_tag_name("binSize", True), "val", value)
    else:
        value = binningPr.get_direct_property(DmlChartBinningAttr.BinCount)
        if value is not None:
            builder.write_element_with_attributes(get_tag_name("binCount", True), "val", value)

    builder.end_element(get_tag_name("binning", True))


def write_custom_split(custSplit: list[int], builder: NrxXmlBuilder, isChartEx: bool) -> None:
    builder.start_element(get_tag_name("custSplit", isChartEx))
    for split in custSplit:
        builder.write_element_with_attributes(get_tag_name("secondPiePt", isChartEx), "val", split)
    builder.end_element(get_tag_name("custSplit", isChartEx))


def write_double_or_automatic_attribute(name: str, value: DoubleOrAutomatic, builder: NrxXmlBuilder) -> None:
    if value is not None and not value.is_null:
        if value.is_auto:
            builder.write_attribute(name, "auto")
        else:
            builder.write_attribute(name, value.value)


def write_layout_mode(layoutMode: LayoutMode, builder: NrxXmlBuilder, tagName: str) -> None:
    # Factor is default mode so do not write it.
    if layoutMode == LayoutMode.Factor:
        return

    builder.write_element_with_attributes(tagName, "val", dmlchartsenum.layout_mode_to_dml(layoutMode))


def write_manual_layout(prefix: str, layout: DmlChartManualLayout, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    builder = writer.builder
    prefix_text = '' if prefix is None else prefix
    layout_tag = f"{prefix_text}:layout"

    if layout is None:
        builder.write_empty_element(layout_tag)
        return

    builder.start_element(layout_tag)
    builder.start_element(get_tag_name("manualLayout", isChartEx))

    if layout.layout_target == LayoutTarget.Inner:
        builder.write_element_with_attributes(
            get_tag_name("layoutTarget", isChartEx), "val",
            dmlchartsenum.layout_target_to_dml(layout.layout_target))

    write_layout_mode(layout.left_mode, builder, get_tag_name("xMode", isChartEx))
    write_layout_mode(layout.top_mode, builder, get_tag_name("yMode", isChartEx))
    write_layout_mode(layout.width_mode, builder, get_tag_name("wMode", isChartEx))
    write_layout_mode(layout.height_mode, builder, get_tag_name("hMode", isChartEx))

    if layout.is_x_set or layout.is_y_set:
        builder.write_element_with_attributes(
            get_tag_name("x", isChartEx), "val",
            formatterpal.double_to_str_roundtrip(layout.left))
        builder.write_element_with_attributes(
            get_tag_name("y", isChartEx), "val",
            formatterpal.double_to_str_roundtrip(layout.top))

    if layout.is_width_set:
        builder.write_element_with_attributes(
            get_tag_name("w", isChartEx), "val",
            formatterpal.double_to_str_roundtrip(layout.width))

    if layout.is_height_set:
        builder.write_element_with_attributes(
            get_tag_name("h", isChartEx), "val",
            formatterpal.double_to_str_roundtrip(layout.height))

    dmlextensionlistwriter.write(get_tag_prefix(isChartEx), layout.extensions, writer)

    builder.end_element(get_tag_name("manualLayout", isChartEx))
    builder.end_element(layout_tag)


def write_pivot_source(pivotSource: DmlChartPivotSource, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    if pivotSource is None:
        return

    builder = writer.builder

    builder.start_element(get_tag_name("pivotSource", isChartEx))
    builder.write_element(get_tag_name("name", isChartEx), pivotSource.name)
    builder.write_element_with_attributes(get_tag_name("fmtId", isChartEx), "val", pivotSource.fmt_id)
    dmlextensionlistwriter.write(get_tag_prefix(isChartEx), pivotSource.extensions, writer)
    builder.end_element(get_tag_name("pivotSource", isChartEx))


def write_scaling(scaling: AxisScaling, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    builder = writer.builder

    builder.start_element(get_tag_name("scaling", isChartEx))

    if scaling.type_ == AxisScaleType.Logarithmic:
        builder.write_element_with_attributes(
            get_tag_name("logBase", isChartEx), "val",
            formatterpal.double_to_str_roundtrip(scaling.log_base))

    builder.write_element_with_attributes(
        get_tag_name("orientation", isChartEx), "val",
        dmlchartsenum.axis_orientation_to_dml(scaling.orientation))

    if not scaling.maximum.is_auto:
        builder.write_element_with_attributes(
            get_tag_name("max", isChartEx), "val",
            formatterpal.double_to_str_roundtrip(scaling.maximum.value))

    if not scaling.minimum.is_auto:
        builder.write_element_with_attributes(
            get_tag_name("min", isChartEx), "val",
            formatterpal.double_to_str_roundtrip(scaling.minimum.value))

    dmlextensionlistwriter.write(get_tag_prefix(isChartEx), scaling.extensions, writer)

    builder.end_element(get_tag_name("scaling", isChartEx))


def write_tick_marks(tagName: str, tickMark: AxisTickMark, extensions: StringToObjDictionary[DmlExtension], writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    builder = writer.builder

    builder.start_element(get_tag_name(tagName, isChartEx))

    builder.write_attribute("type" if isChartEx else "val", dmlchartsenum.tick_mark_to_dml(tickMark))
    if isChartEx:
        dmlextensionlistwriter.write(get_tag_prefix(isChartEx), extensions, writer)

    builder.end_element(get_tag_name(tagName, isChartEx))


def write_value_color(tagName: str, color: DmlColor, writer: IDmlShapeWriterContext) -> None:
    if color is None:
        return

    writer.builder.start_element(get_tag_name(tagName, True))
    dmlcolorwriter.write(color, writer)
    writer.builder.end_element(get_tag_name(tagName, True))


def write_value_colors(colors: DmlChartValueColors, writer: IDmlShapeWriterContext) -> None:
    if colors is None or colors.is_empty:
        return

    builder = writer.builder

    builder.start_element(get_tag_name("valueColors", True))

    write_value_color("minColor", colors.minimum_color, writer)
    write_value_color("midColor", colors.middle_color, writer)
    write_value_color("maxColor", colors.maximum_color, writer)

    builder.end_element(get_tag_name("valueColors", True))