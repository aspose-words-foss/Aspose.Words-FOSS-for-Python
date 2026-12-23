from __future__ import annotations
from aspose.words_foss.rw.vml.vmlutil_partial_part_1 import calculate_diagram_hash
from aspose.words_foss.rw.vml.vmlutil_partial_part_2 import is_word_art, pack_pict_image, unpack_image, unpack_pict_image

import math
from typing import overload

from aspose.words_foss.model.borders.border import Border
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.vml.vmlutil_partial_part_2 import is_image_packed
    from aspose.words_foss.rw.vml.vmlutil_partial_part_2 import pack_image
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.common import formatterpal
    from dotnet.drawing import Point
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import NumberFormatting
    from aspose.words_foss.model.drawing.core.gradientcolor import GradientColor
    from aspose.words_foss.rw.vml.ivmlshapewritercontext import IVmlShapeWriterContext
    from aspose.words_foss.model.drawing.core.pathpoint import PathPoint
    from aspose.words_foss.model.drawing.core.pathvalue import PathValue
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')

__packed_image_header: list[int] = [0x1f, 0x8b, 0x08, 0x00, 0x00, 0x00, 0x00, 0x00, 0x02, 0x0b]
__perspective_multiplier: float = 16777216.0


@overload
def bool_to_vml(value: object, defaultValue: bool, /) -> str: ...
@overload
def bool_to_vml(value: object, /) -> str: ...
@overload
def bool_to_vml(value: bool, /) -> str: ...
def bool_to_vml(value: object | bool, defaultValue: bool = ..., /) -> str:
    if defaultValue is ...:
        if value is None:
            return None
        return "t" if bool(value) else "f"
    actual_value = bool(value)
    if actual_value != defaultValue:
        return bool_to_vml(actual_value)
    return None


def border_to_vml_color(value: Border, context: IVmlShapeWriterContext) -> str:
    # The image borders are written when the border is visible and has a colour.
    if (value is not None) and value.is_visible:
        color = value.color_internal
        return context.color_to_vml(color)
    return ""


def colors_to_vml(colors: list[GradientColor], context: IVmlShapeWriterContext) -> str:
    sb = StringBuilder()

    for i in range(len(colors)):
        start = colors[i].Start
        color = colors[i].Color
        color_text = context.color_to_vml(color)
        color_text = '' if color_text is None else color_text

        if start == 0:
            sb.append(f"0 {color_text};")
        elif start == len(colors) - 1:
            sb.append(f"1 {color_text};")
        else:
            sb.append(f"{fixed_to_vml(start)} {color_text};")

    if sb.length > 0:
        return sb.to_string(0, sb.length - 1)
    return ""


@overload
def distance_to_vml(value: object, isAbsolute: bool, /) -> str: ...
@overload
def distance_to_vml(value: float, isAbsolute: bool, /) -> str: ...
@overload
def distance_to_vml(value: float, /) -> str: ...
def distance_to_vml(value: object | float, isAbsolute: bool = ..., /) -> str:
    if isAbsolute is not ...:
        if value is None:
            return None
        value = float(value)
        if not isAbsolute:
            # Child shape coordinates are to be written as integers.
            return formatterpal.int_to_xml(mathutil.double_to_int(value))

    # Value may be very small but does not equal to zero. However, it will be written as zero.
    # So, need to compare with rounded value while choosing output format.
    if round(value, 2) == 0:
        return "0"

    if value % 72 == 0:
        return formatterpal.double_to_str_2_decimals(value / 72) + "in"

    return formatterpal.double_to_str_2_decimals(value) + "pt"


def emu_to_vml_millimeters(value: int) -> str:
    return millimeters_to_vml(convertutilcore.emu_to_millimeter(value))


def emu_to_vml_points(value: int) -> str:
    return distance_to_vml(convertutilcore.emu_to_point(value))


def fixed_degrees_to_vml(value: int) -> str:
    degrees = convertutilcore.fixed_to_double(value)
    if degrees == round(degrees):
        # Rotation is a whole number, MS Word writes as a value in degrees, we do the same.
        return formatterpal.int_to_xml(int(degrees))
    # Rotation has a fraction. MS Word writes as fixed value, we do the same.
    return formatterpal.int_to_xml(value) + "fd"


@overload
def fixed_to_vml(value: object, /) -> str: ...
@overload
def fixed_to_vml(value: int, /) -> str: ...
@overload
def fixed_to_vml(value: int, includeSuffix: bool, /) -> str: ...
def fixed_to_vml(value: object | int, includeSuffix: bool = ..., /) -> str:
    if includeSuffix is ...:
        if value is None:
            return None
        value = int(value)
        includeSuffix = True

    if value == 0:
        return "0"

    if value % 0x4000 == 0:
        return formatterpal.double_to_str_2_decimals(float(value) / 0x10000)

    if includeSuffix:
        return NumberFormatting.int32(value) + "f"

    return NumberFormatting.int32(value)


def get_adjust_key(index: int) -> int:
    adj_key = shapeattr.GeometryAdjust1 + index - 1
    return adj_key


def get_inset(props: IntToObjDictionary[object]) -> str:
    sb = StringBuilder()

    for i in range(shapeattr.TextboxLeft, shapeattr.TextboxBottom + 1):
        value = props[i]
        if value is not None:
            sb.append(distance_to_vml(convertutilcore.emu_to_point(int(value))))

        sb.append(',')

    return sb.to_string().rstrip(',')


def get_line_vertices(shape: ShapeBase, t: float, l: float, w: float, h: float) -> list[float]:

    vertices = shape.fetch_shape_attr_internal(shapeattr.GeometryVertices)

    # Expected two PathPoint to process.
    if (vertices is None) or (len(vertices) < 2):
        return []

    return [
        (l + w) if vertices[0].x.value > 0 else l,
        (t + h) if vertices[0].y.value > 0 else t,
        (l + w) if vertices[1].x.value > 0 else l,
        (t + h) if vertices[1].y.value > 0 else t,
    ]


def get_ole_object_shape_id(shape: ShapeBase) -> str:
    from aspose.words_foss.model.nrx import nrxxmlutil

    return shape.name if stringutil.has_chars(shape.name) else nrxxmlutil.get_shape_id(shape)


def millimeters_to_vml(value: float) -> str:
    if value == 0:
        return "0"
    return formatterpal.double_to_str_9_decimals(value) + "mm"


def path_points_to_vml(pathPointArrey: list[PathPoint], coordDelimiter: str, pairDelimiter: str) -> str:
    sb = StringBuilder()

    for i in range(len(pathPointArrey)):
        loc = pathPointArrey[i]
        sb.append(path_value_to_vml(loc.x))
        sb.append(coordDelimiter)
        sb.append(path_value_to_vml(loc.y))
        sb.append(pairDelimiter)

    sb.remove(sb.length - 1, 1)
    return sb.to_string()


def path_value_to_vml(value: PathValue) -> str:
    if value.is_formula:
        return "@" + formatterpal.int_to_xml(value.value)
    return formatterpal.int_to_xml(value.value)


def percents_to_vml(value: int) -> str:
    if value == 0:
        return "0"
    return formatterpal.int_to_xml(value) + "%"


def perspective_to_vml(value: int) -> str:
    perspective = value / __perspective_multiplier
    return formatterpal.double_to_str_11_hashes_e_zero(perspective)


@overload
def point_to_vml(point: Point, /) -> str: ...
@overload
def point_to_vml(x: float, y: float, isAbsolute: bool, /) -> str: ...
def point_to_vml(point: Point | float, y: float = ..., isAbsolute: bool = ..., /) -> str:
    if y is ...:
        return formatterpal.int_to_xml(point.x) + "," + formatterpal.int_to_xml(point.y)
    return distance_to_vml(point, isAbsolute) + "," + distance_to_vml(y, isAbsolute)


def vml_base_color(value: object) -> str:
    base_color = value
    if base_color.is_empty:
        return ""
    return f"rgb({base_color.r},{base_color.g},{base_color.b})"


def vml_modifier(value: object) -> str:
    modifier = int(value)
    if modifier == 0:
        return ""

    modifier_format = "lighten({0})" if modifier > 0 else "darken({0})"
    return modifier_format.format(abs(modifier))


def vml_to_int_array(value: str) -> list[int]:
    strings = value.split(',')
    ints = [0] * len(strings)

    for i in range(len(strings)):
        s = strings[i]
        # Resiliency Jira 6808 - sometimes we get comma delimited string of doubles.
        d = formatterpal.parse_double(s)
        if math.isnan(d):
            ints[i] = 0
        elif math.isinf(d):
            ints[i] = 2147483647 if d > 0 else -2147483648
        else:
            ints[i] = max(-2147483648, min(2147483647, round(d)))

    return ints


def vml_to_perspective(value: str) -> int:
    return mathutil.double_to_int(formatterpal.parse_double(value) * __perspective_multiplier)