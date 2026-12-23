from __future__ import annotations
import re
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import CompareOptions
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import NumberParsing
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.rw.vml import vmlcolorenum
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    CompareOptions = _lazy_import(globals(), 'CompareOptions', 'dotnet.globalization', 'CompareOptions')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    vmlcolorenum = _lazy_import(globals(), 'vmlcolorenum', 'aspose.words_foss.rw.vml', 'vmlcolorenum')

__action_group: int = 2
__action_1_group: int = 3
__action_2_group: int = 4
__action_code_group: int = 5
__code_six_group: int = 6
__name_group: int = 8
__code_hash_six_group: int = 10
__code_hash_three_group: int = 12
__code_hash_one_group: int = 13

__regex_color: re.Pattern[str] = re.compile(
    r"^("
    r"(([a-z]+) ([a-z]+)\((\d+)\))|"  # Groups: Action1 Action2(ActionCode). The whole thing is the "action" group.
    r"([0-9a-f]{6})|"  # Group: CodeSix
    r"(([a-z]+).*)|"  # Group: Name
    r"(#([0-9a-f]{6}).*)|"  # Group: CodeHashSix
    r"(#([0-9a-f]{3}).*)|"  # Group: CodeHashThree
    r"(#[0-9a-f])"  # Group: CodeHashOne
    r")$",
    re.IGNORECASE,
)
__regex_base_color: re.Pattern[str] = re.compile(r"(rgb\(|,)(\b[\d]+)", re.IGNORECASE)
__regex_modifier: re.Pattern[str] = re.compile(r"(darken\(|lighten\()(\b[\d]+)", re.IGNORECASE)


def _cs_div(a: int, b: int) -> int:
    # C# integer division truncates toward zero.
    quotient = abs(a) // abs(b)
    return quotient if (a < 0) == (b < 0) else -quotient


def _cs_mod(a: int, b: int) -> int:
    # C# remainder takes the sign of the dividend.
    return a - b * _cs_div(a, b)


def _group_value(match: re.Match[str] | None, index: int) -> str:
    # Groups[n].Value is "" for a failed match or an unmatched group.
    if match is None:
        return ""
    value = match.group(index)
    return "" if value is None else value


def color_component_to_short_vml(colorComponent: int) -> str:
    return formatterpal.int_to_str_x_lower(_cs_mod(colorComponent, 16))


def color_component_to_vml(colorComponent: int) -> str:
    return formatterpal.int_to_str_x_2_lower(colorComponent)


@overload
def color_to_vml(color: DrColor, /) -> str: ...
@overload
def color_to_vml(color: DrColor, isShortNotationAllowed: bool, isDigitalNotationUpper: bool, /) -> str: ...
def color_to_vml(color: DrColor, isShortNotationAllowed: bool = ..., isDigitalNotationUpper: bool = ..., /) -> str:
    if isShortNotationAllowed is ...:
        isShortNotationAllowed = True
    if isDigitalNotationUpper is ...:
        isDigitalNotationUpper = False

    if color.is_empty:
        return "this"

    # 0xef in transparency means that this color is actually a coloring action definition.
    if color.a == 0xef:
        sb = StringBuilder()

        if color.r >= 0xf0:
            if color.r == 0xf0:
                sb.append("fill ")
            elif color.r == 0xf1:
                sb.append("lineOrFill ")
            elif color.r == 0xf2:
                sb.append("line ")
            elif color.r == 0xf3:
                sb.append("shadow ")
            else:
                return None

            if color.g == 0x01:
                sb.append("darken")
            elif color.g == 0x02:
                sb.append("lighten")
            elif color.g == 0x03:
                sb.append("add")
            else:
                return None

            sb.append_format("({0})", color.b)
        else:
            if color.r == 0x11:
                sb.append("window")
            else:
                return None

        return sb.to_string()

    # Known colors are output in human readable form, e.g. 'yellow'.
    known_color_name = vmlcolorenum.pal_color_to_vml(color)

    if known_color_name != "":
        return known_color_name

    if isShortNotationAllowed:
        if (
            color.a == 0xff
            and is_short_color_component(color.r)
            and is_short_color_component(color.g)
            and is_short_color_component(color.b)
        ):
            return (
                "#"
                + color_component_to_short_vml(color.r)
                + color_component_to_short_vml(color.g)
                + color_component_to_short_vml(color.b)
            )

    digital_notation = (
        "#"
        + color_component_to_vml(color.r)
        + color_component_to_vml(color.g)
        + color_component_to_vml(color.b)
    )

    if isDigitalNotationUpper:
        return CultureInfo.current_culture.text_info.to_upper(digital_notation)

    return digital_notation


def get_base_color(vmlColor: str) -> DrColor:
    match_col = list(__regex_base_color.finditer(vmlColor))

    if len(match_col) != 3 or "rgb" not in _group_value(match_col[0], 1):
        return None

    r = NumberParsing.parse_int32(_group_value(match_col[0], 2))
    g = NumberParsing.parse_int32(_group_value(match_col[1], 2))
    b = NumberParsing.parse_int32(_group_value(match_col[2], 2))

    return DrColor.from_argb(r, g, b)


def get_color_import_exception_message(color: str) -> str:
    text = "" if color is None else str(color)
    return "Unknown color type encountered during WordML import - " + text + "."


def get_color_modifier(vmlColor: str) -> int:
    match = __regex_modifier.search(vmlColor)

    if CultureInfo.invariant_culture.compare_info.is_prefix(
        _group_value(match, 1), "lighten", CompareOptions.None_
    ):
        return NumberParsing.parse_int32(_group_value(match, 2))

    if CultureInfo.invariant_culture.compare_info.is_prefix(
        _group_value(match, 1), "darken", CompareOptions.None_
    ):
        return -NumberParsing.parse_int32(_group_value(match, 2))

    return 0


def is_short_color_component(colorComponent: int) -> bool:
    return _cs_div(colorComponent, 16) == _cs_mod(colorComponent, 16)


def vml_to_color(color: str) -> DrColor:
    match = __regex_color.search(color)

    action = _group_value(match, __action_group)
    name = _group_value(match, __name_group)
    code_six = _group_value(match, __code_six_group)
    code_hash_six = _group_value(match, __code_hash_six_group)
    code_hash_three = _group_value(match, __code_hash_three_group)
    code_hash_one = _group_value(match, __code_hash_one_group)

    if stringutil.has_chars(action):
        a = 0xef

        action_1 = _group_value(match, __action_1_group)
        if action_1 == "fill":
            r = 0xf0
        elif action_1 == "lineOrFill":
            r = 0xf1
        elif action_1 == "line":
            r = 0xf2
        elif action_1 == "shadow":
            r = 0xf3
        else:
            raise InvalidOperationException(get_color_import_exception_message(color))

        action_2 = _group_value(match, __action_2_group)
        if action_2 == "darken":
            g = 0x01
        elif action_2 == "lighten":
            g = 0x02
        elif action_2 == "add":
            g = 0x03
        else:
            raise InvalidOperationException(get_color_import_exception_message(color))

        b = formatterpal.parse_int(_group_value(match, __action_code_group))

        return DrColor(a, r, g, b)

    elif stringutil.has_chars(name):
        # A known CSS2 color name, or a special name such as 'this' or 'window'.
        if name == "window":
            return DrColor.Window
        elif name == "windowText":
            return DrColor.Black
        elif name == "this":
            return DrColor.Empty
        else:
            return vmlcolorenum.vml_to_pal_color(name)

    elif stringutil.has_chars(code_six):
        return nrxxmlutil.xml_to_color(code_six)

    elif stringutil.has_chars(code_hash_six):
        return nrxxmlutil.xml_to_color(code_hash_six)

    elif stringutil.has_chars(code_hash_three):
        # Expand '#38B' to '3388BB'.
        full_color_code_builder = StringBuilder(6)
        for ch in code_hash_three:
            full_color_code_builder.append(ch)
            full_color_code_builder.append(ch)

        return nrxxmlutil.xml_to_color(full_color_code_builder.to_string())

    elif stringutil.has_chars(code_hash_one):
        # Expand '#f' to '0000ff'.
        full_color_code_builder = StringBuilder(6)
        full_color_code_builder.append("0000")
        full_color_code_builder.append(code_hash_one[1])
        full_color_code_builder.append(code_hash_one[1])

        return nrxxmlutil.xml_to_color(full_color_code_builder.to_string())

    else:
        raise InvalidOperationException(get_color_import_exception_message(color))