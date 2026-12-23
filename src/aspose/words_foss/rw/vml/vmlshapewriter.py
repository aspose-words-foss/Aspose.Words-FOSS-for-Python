from __future__ import annotations
from aspose.words_foss.rw.vml.vmlshapewriter_partial_part_1 import write

import math

from aspose.words_foss.model.styles import styleconvertutil
from aspose.foundation.base import debug
from aspose.words_foss.model.borders.border import Border
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.common import formatterpal
    from dotnet.drawing import Point
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.core.pathpoint import PathPoint
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.rw.vml.vmlbuilder import VmlBuilder
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    Point = _lazy_import(globals(), 'Point', 'dotnet.drawing', 'Point')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    VmlBuilder = _lazy_import(globals(), 'VmlBuilder', 'aspose.words_foss.rw.vml.vmlbuilder', 'VmlBuilder')


def adj_1_to_arc_size(shape: ShapeBase) -> int:
    adj1_obj = shape.get_direct_shape_attr_internal(shapeattr.GeometryAdjust1)
    if adj1_obj is not None:
        # In the model arcsize is stored in adj1. In VML it is stored as percentage.
        adj1 = int(adj1_obj)
        width = shape.coord_size_width
        if width != 0:
            percent = adj1 / width
        elif adj1 == 0:
            percent = math.nan
        else:
            percent = math.copysign(math.inf, adj1)
        return convertutilcore.double_to_fixed(percent)
    default_arc_size = 10923
    return default_arc_size


def is_supported_property(value: str) -> bool:
    return (value == "margin") or (value == "page") or (value == "text")


def is_supported_property_and_not_default(value: str) -> bool:
    return is_supported_property(value) and (value != "page")


def write_line_coordinates(shape: ShapeBase, builder: VmlBuilder) -> None:

    vertices = vmlutil.get_line_vertices(shape, shape.top, shape.left, shape.width, shape.height)

    from_x = vertices[0] if len(vertices) > 0 else shape.left
    from_y = vertices[1] if len(vertices) > 0 else shape.top
    to_x = vertices[2] if len(vertices) > 0 else shape.left + shape.width
    to_y = vertices[3] if len(vertices) > 0 else shape.top + shape.height

    builder.write_vml_attribute("from", vmlutil.point_to_vml(from_x, from_y, shape.is_top_level))
    builder.write_vml_attribute("to", vmlutil.point_to_vml(to_x, to_y, shape.is_top_level))


def write_point(builder: NrxXmlBuilder, props: IntToObjDictionary[object], keyX: int, keyY: int, attrName: str) -> None:
    x = props[keyX]
    y = props[keyY]
    if (x is not None) and (y is not None):
        vml_builder = VmlBuilder(builder)
        vml_builder.write_vml_attribute(attrName, vmlutil.point_to_vml(Point(int(x), int(y))))


def write_w_10_border(borderName: str, borderAttr: object, builder: NrxXmlBuilder) -> None:
    if isinstance(borderAttr, Border):
        border = borderAttr

        if border.line_style != LineStyle.None_:
            builder.start_element(borderName)
            builder.write_attribute("type", vmlenum.line_style_to_vml(border.line_style))
            builder.write_attribute("width", formatterpal.double_to_str_2_decimals(border.line_width * 8))
            builder.write_attribute("shadow", vmlutil.bool_to_vml(border.shadow, False))
            builder.end_element()


def write_wrap_and_anchor_lock(shape: ShapeBase, builder: NrxXmlBuilder) -> None:
    shape_pr = shape.shape_pr

    wrap_type = vmlenum.wrap_type_to_vml(shape.wrap_type) if shape_pr.contains(shapeattr.WrapType) else ""

    if shape.shape_pr.contains(shapeattr.WrapType):
        vml_builder = VmlBuilder(builder)
        relative_horizontal_position = styleconvertutil.relative_horizontal_position_to_xml(shape.relative_horizontal_position)

        if relative_horizontal_position == "text":
            relative_horizontal_position = ""

        relative_vertical_position = styleconvertutil.relative_vertical_position_to_xml(shape.relative_vertical_position)

        if relative_vertical_position == "text":
            relative_vertical_position = ""

        wrap_side = vmlenum.wrap_side_to_vml(shape.wrap_side) if shape_pr.contains(shapeattr.WrapSide) else ""

        if shape.is_inline:
            if (relative_horizontal_position == "char") and (relative_vertical_position == "line") and stringutil.has_chars(wrap_type):
                builder.start_element("w10:wrap")
                vml_builder.write_vml_attribute("type", wrap_type)
                builder.end_element()  # w10:wrap
        elif stringutil.has_chars(wrap_type):
            builder.start_element("w10:wrap")
            vml_builder.write_vml_attribute("type", wrap_type)
            vml_builder.write_vml_attribute("side", wrap_side)
            builder.end_element()  # w10:wrap
        elif stringutil.has_chars(relative_horizontal_position) or stringutil.has_chars(relative_vertical_position):
            write_wrap_side = stringutil.has_chars(wrap_side)
            write_anchor_x = is_supported_property_and_not_default(relative_horizontal_position)
            write_anchor_y = is_supported_property_and_not_default(relative_vertical_position)

            # Skip writing an empty element.
            if write_wrap_side or write_anchor_x or write_anchor_y:
                builder.start_element("w10:wrap")
                vml_builder.write_vml_attribute("side", wrap_side)

                # Do not write not supported and default values.
                if write_anchor_x:
                    vml_builder.write_vml_attribute("anchorx", relative_horizontal_position)
                if write_anchor_y:
                    vml_builder.write_vml_attribute("anchory", relative_vertical_position)
                builder.end_element()  # w10:wrap

    if shape.anchor_locked:
        builder.write_empty_element("w10:anchorlock")


def write_wrap_polygon(builder: NrxXmlBuilder, wrapCoords: list[PathPoint]) -> None:
    if (wrapCoords is not None) and (len(wrapCoords) > 0):
        builder.write_attribute("wrapcoords", vmlutil.path_points_to_vml(wrapCoords, ' ', ' '))