from __future__ import annotations
from typing import overload




from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.charts.chartmarker import ChartMarker
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbandformats import DmlChartBandFormats
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharterrorbars import DmlChartErrorBars
    from aspose.words_foss.model.drawing.charts.core.dmlchartformat import DmlChartFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartgridlines import DmlChartGridlines
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerattr import DmlChartMarkerAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerpr import DmlChartMarkerPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpictureoptions import DmlChartPictureOptions
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsurface import DmlChartSurface
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartupdownbars import DmlChartUpDownBars
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartview3d import DmlChartView3D
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.errorbardirection import ErrorBarDirection
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_data_source
    from aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1 import write_wrapped_boolean_if_true
    from aspose.words_foss.rw.dml.writer import dml3dpropertieswriter
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.rw.dml.writer import dmloutlinewriter
    from aspose.words_foss.rw.dml.writer import dmlshapeeffectswriter
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DmlChartMarkerAttr = _lazy_import(globals(), 'DmlChartMarkerAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerattr', 'DmlChartMarkerAttr')
    DmlChartView3D = _lazy_import(globals(), 'DmlChartView3D', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartview3d', 'DmlChartView3D')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    ErrorBarDirection = _lazy_import(globals(), 'ErrorBarDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.errorbardirection', 'ErrorBarDirection')
    write_data_source = _lazy_import(globals(), 'write_data_source', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1', 'write_data_source')
    write_wrapped_boolean_if_true = _lazy_import(globals(), 'write_wrapped_boolean_if_true', 'aspose.words_foss.rw.dml.writer.dmlchartcommonwriter_partial_part_1', 'write_wrapped_boolean_if_true')
    dml3dpropertieswriter = _lazy_import(globals(), 'dml3dpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dml3dpropertieswriter')
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    dmloutlinewriter = _lazy_import(globals(), 'dmloutlinewriter', 'aspose.words_foss.rw.dml.writer', 'dmloutlinewriter')
    dmlshapeeffectswriter = _lazy_import(globals(), 'dmlshapeeffectswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapeeffectswriter')


def write_band_formats(bandFmts: DmlChartBandFormats, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if bandFmts is None or bandFmts.count == 0:
        return

    builder = writer.builder
    builder.start_element(dmlchartcommonwriter.get_tag_name("bandFmts", isChartEx))
    for band_format in bandFmts.formats:
        builder.start_element(dmlchartcommonwriter.get_tag_name("bandFmt", isChartEx))
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name("idx", isChartEx), "val", band_format.index)
        write_shape_properties(band_format.sp_pr, writer, isChartEx)
        builder.end_element(dmlchartcommonwriter.get_tag_name("bandFmt", isChartEx))
    builder.end_element(dmlchartcommonwriter.get_tag_name("bandFmts", isChartEx))


def write_double_if_not_default(tagName: str, value: float, defaultValue: float, builder: NrxXmlBuilder) -> None:
    if not mathutil.are_equal(value, defaultValue):
        builder.write_element_with_attributes(tagName, "val", value)


def write_error_bars(errorBars: DmlChartErrorBars, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if errorBars is None:
        return

    builder = writer.builder
    builder.start_element(dmlchartcommonwriter.get_tag_name("errBars", isChartEx))
    if errorBars.err_dir != ErrorBarDirection.Y:
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name("errDir", isChartEx), "val",
            dmlchartsenum.error_bar_direction_to_dml(errorBars.err_dir))
    builder.write_element_with_attributes(
        dmlchartcommonwriter.get_tag_name("errBarType", isChartEx), "val",
        dmlchartsenum.error_bar_type_to_dml(errorBars.err_bar_type))
    builder.write_element_with_attributes(
        dmlchartcommonwriter.get_tag_name("errValType", isChartEx), "val",
        dmlchartsenum.error_value_type_to_dml(errorBars.err_val_type))
    builder.write_element_with_attributes(
        dmlchartcommonwriter.get_tag_name("noEndCap", isChartEx), "val", errorBars.no_end_cap)
    write_data_source(dmlchartcommonwriter.get_tag_name("plus", isChartEx),
                      errorBars.plus.data_source, writer, isChartEx)
    write_data_source(dmlchartcommonwriter.get_tag_name("minus", isChartEx),
                      errorBars.minus.data_source, writer, isChartEx)
    if not mathutil.is_zero(errorBars.val):
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name("val", isChartEx), "val", errorBars.val)
    write_shape_properties(errorBars.sp_pr, writer, isChartEx)
    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx), errorBars.extensions, writer)
    builder.end_element(dmlchartcommonwriter.get_tag_name("errBars", isChartEx))


def write_gridlines(tagName: str, gridlines: DmlChartGridlines, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if gridlines is None:
        return

    writer.builder.start_element(dmlchartcommonwriter.get_tag_name(tagName, isChartEx))

    write_shape_properties(gridlines.sp_pr, writer, isChartEx)
    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx), gridlines.extensions, writer)

    writer.builder.end_element(dmlchartcommonwriter.get_tag_name(tagName, isChartEx))


def write_marker(marker: ChartMarker, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    marker_pr = marker.marker_pr
    if marker_pr.count == 0:
        return

    writer.builder.start_element(dmlchartcommonwriter.get_tag_name("marker", isChartEx))
    write_marker_attr(marker_pr, DmlChartMarkerAttr.Symbol, writer, isChartEx)
    write_marker_attr(marker_pr, DmlChartMarkerAttr.Size, writer, isChartEx)
    write_marker_attr(marker_pr, DmlChartMarkerAttr.SpPr, writer, isChartEx)
    write_marker_attr(marker_pr, DmlChartMarkerAttr.Extensions, writer, isChartEx)
    writer.builder.end_element(dmlchartcommonwriter.get_tag_name("marker", isChartEx))


def write_marker_attr(pr: DmlChartMarkerPr, attr: DmlChartMarkerAttr, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    val = pr.get_direct_property(attr)
    if val is None:
        return

    builder = writer.builder
    if attr == DmlChartMarkerAttr.Symbol:
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name("symbol", isChartEx), "val",
            dmlchartsenum.marker_style_to_dml(val))
    elif attr == DmlChartMarkerAttr.Size:
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name("size", isChartEx), "val", val)
    elif attr == DmlChartMarkerAttr.SpPr:
        write_shape_properties(val, writer, isChartEx)
    elif attr == DmlChartMarkerAttr.Extensions:
        dmlextensionlistwriter.write(
            dmlchartcommonwriter.get_tag_prefix(isChartEx), val, writer)


def write_picture_options(pictOpt: DmlChartPictureOptions, builder: NrxXmlBuilder, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if pictOpt is None:
        return

    builder.start_element(dmlchartcommonwriter.get_tag_name("pictureOptions", isChartEx))
    write_wrapped_boolean_if_true(
        dmlchartcommonwriter.get_tag_name("applyToEnd", isChartEx), pictOpt.apply_to_end, builder)
    write_wrapped_boolean_if_true(
        dmlchartcommonwriter.get_tag_name("applyToFront", isChartEx), pictOpt.apply_to_front, builder)
    write_wrapped_boolean_if_true(
        dmlchartcommonwriter.get_tag_name("applyToSides", isChartEx), pictOpt.apply_to_sides, builder)
    builder.write_element_with_attributes(
        dmlchartcommonwriter.get_tag_name("pictureFormat", isChartEx), "val",
        dmlchartsenum.picture_format_to_dml(pictOpt.picture_format))
    if not mathutil.is_zero(pictOpt.picture_stack_unit):
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name("pictureStackUnit", isChartEx), "val",
            pictOpt.picture_stack_unit)
    builder.end_element(dmlchartcommonwriter.get_tag_name("pictureOptions", isChartEx))


@overload
def write_shape_properties(spPr: DmlChartSpPr, writer: IDmlShapeWriterContext, isChartEx: bool, /) -> None: ...
@overload
def write_shape_properties(spPr: DmlChartSpPr, writer: IDmlShapeWriterContext, isChartEx: bool, prefix: str, /) -> None: ...
def write_shape_properties(spPr: DmlChartSpPr, writer: IDmlShapeWriterContext, isChartEx: bool, prefix: str = ..., /) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if spPr is None or spPr.is_empty:
        return

    if prefix is ... or prefix is None or not stringutil.has_chars(prefix):
        prefix = dmlchartcommonwriter.get_tag_prefix(isChartEx)

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name(prefix, "spPr"))

    # In chart blip fill must have 'a' prefix.
    if spPr.direct_fill is not None and spPr.direct_fill.dml_fill_type == DmlFillType.BlipFill:
        dmlfillwriter.write_dml_blip_fill("a", spPr.direct_fill, writer)
    else:
        dmlfillwriter.write(spPr.direct_fill, writer, False)

    dmloutlinewriter.write("a:ln", spPr.direct_outline, writer)
    dmlshapeeffectswriter.write(spPr.effects, writer, False)
    dml3dpropertieswriter.write_scene_3_d(spPr.scene_3_d_prop, writer, False)
    dml3dpropertieswriter.write_shape_3_d(spPr.shape_3_d_prop, writer, False)
    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx), spPr.extensions, writer)

    builder.end_element(dmlchartcommonwriter.get_tag_name(prefix, "spPr"))


def write_surface(tagName: str, surface: DmlChartSurface, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if surface is None:
        return

    builder = writer.builder

    builder.start_element(tagName)

    if not isChartEx:
        builder.write_element_with_attributes(
            dmlchartcommonwriter.get_tag_name("thickness", isChartEx), "val", surface.thickness)
    write_shape_properties(surface.sp_pr, writer, isChartEx)
    if not isChartEx:
        write_picture_options(surface.picture_options, builder, isChartEx)
    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx), surface.extensions, writer)

    builder.end_element(tagName)


def write_up_down_bars(upDownBars: DmlChartUpDownBars, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if upDownBars is None or upDownBars.is_empty:
        return

    writer.builder.start_element(dmlchartcommonwriter.get_tag_name("upDownBars", isChartEx))
    writer.builder.write_element_with_attributes(
        dmlchartcommonwriter.get_tag_name("gapWidth", isChartEx), "val", upDownBars.gap_width)
    write_wrapped_sp_pr(dmlchartcommonwriter.get_tag_name("upBars", isChartEx),
                        upDownBars.up_bars, writer, upDownBars.has_up_bars, isChartEx)
    write_wrapped_sp_pr(dmlchartcommonwriter.get_tag_name("downBars", isChartEx),
                        upDownBars.down_bars, writer, upDownBars.has_down_bars, isChartEx)
    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx), upDownBars.extensions, writer)
    writer.builder.end_element(dmlchartcommonwriter.get_tag_name("upDownBars", isChartEx))


def write_view_3_d(chartFormat: DmlChartFormat, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    view3D = chartFormat.view_3_d

    if view3D is None:
        return

    builder = writer.builder
    builder.start_element(dmlchartcommonwriter.get_tag_name("view3D", isChartEx))

    builder.write_element_with_attributes(
        dmlchartcommonwriter.get_tag_name("rotX", isChartEx), "val", view3D.rot_x)
    write_double_if_not_default(
        dmlchartcommonwriter.get_tag_name("hPercent", isChartEx),
        view3D.h_percent, DmlChartView3D.DefaultHPercent, builder)

    # By specification default RotY is zero, however in MS Word if RotY is omitted,
    # it uses value 20 degrees as default for all charts except Pie3DChart, for Pie3DChart the default value is zero.
    rot_y = view3D.rot_y
    if chartFormat.plot_area.first_chart.chart_type == DmlChartType.Pie3DChart and not view3D.has_rot_y:
        rot_y = 0

    builder.write_element_with_attributes(
        dmlchartcommonwriter.get_tag_name("rotY", isChartEx), "val", rot_y)

    write_double_if_not_default(
        dmlchartcommonwriter.get_tag_name("depthPercent", isChartEx),
        view3D.depth_percent, DmlChartView3D.DefaultDepthPercent, builder)
    builder.write_element_with_attributes(
        dmlchartcommonwriter.get_tag_name("rAngAx", isChartEx), "val", view3D.r_ang_ax)

    write_double_if_not_default(
        dmlchartcommonwriter.get_tag_name("perspective", isChartEx),
        view3D.perspective, DmlChartView3D.DefaultPerspective, builder)
    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx), view3D.extensions, writer)

    builder.end_element(dmlchartcommonwriter.get_tag_name("view3D", isChartEx))


def write_wrapped_double_if_not_zero(tagName: str, value: float, builder: NrxXmlBuilder) -> None:
    if not mathutil.is_zero(value):
        builder.write_element_with_attributes(
            tagName, "val", formatterpal.double_to_str_9_decimals(value))


def write_wrapped_sp_pr(wrapperTagName: str, spPr: DmlChartSpPr, writer: IDmlShapeWriterContext, allowEmpty: bool, isChartEx: bool) -> None:
    if spPr is None or (spPr.is_empty and not allowEmpty):
        return

    writer.builder.start_element(wrapperTagName)
    write_shape_properties(spPr, writer, isChartEx)
    writer.builder.end_element(wrapperTagName)