from __future__ import annotations
from dotnet.drawing import Color
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import doublepal
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing import drknowncolors
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    doublepal = _lazy_import(globals(), 'doublepal', 'aspose.foundation.base', 'doublepal')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    drknowncolors = _lazy_import(globals(), 'drknowncolors', 'aspose.foundation.drawing', 'drknowncolors')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


def hsl_to_rgb(hue: float, saturation: float, luminance: float) -> DrColor:
    # The algorithm was taken from the CSS specification:
    # https://www.w3.org/TR/css-color-3/#hsl-color

    # The algorithm normalizes the hue value to the [0; 1) range. However, the calculations get simpler
    # if hue is normalized to the [0; 6) range.
    h = mathutil.normalize_angle(hue) / 60
    s = mathutil.fit_to_range(saturation, 0.0, 100.0) / 100
    l = mathutil.fit_to_range(luminance, 0.0, 100.0) / 100

    m2 = l * (s + 1) if l <= 0.5 else l + s - l * s
    m1 = l * 2 - m2

    r = hue_to_rgb_byte(m1, m2, h + 2)
    g = hue_to_rgb_byte(m1, m2, h)
    b = hue_to_rgb_byte(m1, m2, h - 2)

    return DrColor(r, g, b)


def hue_to_rgb(m1: float, m2: float, h: float) -> float:
    if h < 0:
        h += 6
    if h > 6:
        h -= 6

    if h < 1:
        return m1 + (m2 - m1) * h
    if h < 3:
        return m2
    if h < 4:
        return m1 + (m2 - m1) * (4 - h)
    return m1


def hue_to_rgb_byte(m1: float, m2: float, h: float) -> int:
    # Calculate a HSL component value and then scale it to the [0; 255] range.
    value = hue_to_rgb(m1, m2, h) * 255
    value = mathutil.fit_to_range(value, 0.0, 255.0)
    return doublepal.round_to_int_up(value)


def parse_color_name(name: str) -> DrColor:
    lower_case_name = stringutil.ascii_lower_case(name)
    color = drknowncolors.from_name(lower_case_name)
    if color.is_empty:
        color = parse_system_color(lower_case_name)

    # If the color name is known, return the corresponding color.
    return color if not color.is_empty else None


def parse_hex_color(value: str) -> DrColor:
    # A non-BMP character is never a hex digit, so code points and UTF-16 units give the same result here.
    if len(value) != 3 and len(value) != 6:
        return None

    # Normally, each hex digit encodes a half-byte of the RGB value. In short hex color values, however, each hex digit
    # encodes one byte. #38B means the same as #3388BB.
    digit_shift = 4
    digit_scale = 1
    if len(value) == 3:
        digit_shift *= 2
        digit_scale = 0x11

    # Decode the value digit by digit.
    rgb_value = 0
    for c in value:
        if '0' <= c <= '9':
            digit = ord(c) - ord('0')
        elif 'A' <= c <= 'F':
            digit = ord(c) - ord('A') + 10
        elif 'a' <= c <= 'f':
            digit = ord(c) - ord('a') + 10
        else:
            # Error. Not a hex digit.
            return None

        rgb_value <<= digit_shift
        rgb_value |= digit * digit_scale

    # The parsed color is fully opaque. Its alpha value is 1.
    # 255 << 24 is 0xFF000000, which as a 32-bit int is -16777216.
    return DrColor(-16777216 + rgb_value)


def parse_hsl_function_color(arguments: CssValueList) -> DrColor:
    # Three values delimeted by two commas.
    # The first parameter (hue) is a unitless number.
    # Other parameters (saturation and luminance) are specified in percents.
    if arguments.count != 5:
        return None
    if ((arguments[0].value_type != CssValueType.Number) or
            (arguments[1].value_type != CssValueType.Comma) or
            (arguments[2].value_type != CssValueType.Percentage) or
            (arguments[3].value_type != CssValueType.Comma) or
            (arguments[4].value_type != CssValueType.Percentage)):
        return None
    return hsl_to_rgb(arguments[0].double_value, arguments[2].double_value, arguments[4].double_value)


def parse_rgb_function_color(arguments: CssValueList) -> DrColor:
    # Three values delimeted by two commas.
    if arguments.count != 5:
        return None
    if ((arguments[1].value_type != CssValueType.Comma) or (arguments[3].value_type != CssValueType.Comma)):
        return None

    rgb_value = 0

    # We remember the first value to make sure all RGB components are of the same type: either numbers or
    # percents.
    first_value_type = arguments[0].value_type

    # Parse the argument list.
    for i in range(0, 5, 2):
        argument = arguments[i]

        # Each argument can be either a number or a percent but types of all arguments must be the same.
        if (((argument.value_type != CssValueType.Number) and (argument.value_type != CssValueType.Percentage)) or
                (argument.value_type != first_value_type)):
            # Parsing error. Unexpected value type.
            return None

        raw_component_value = argument.double_value
        if argument.value_type == CssValueType.Percentage:
            # Value of 100% means 255 gradations.
            raw_component_value *= 2.55
        # Clips out-of-range values as browsers do.
        component_value = mathutil.double_to_int(mathutil.fit_to_range(raw_component_value, 0.0, 255.0))

        # Each component encodes a byte of the RGB value.
        rgb_value <<= 8
        rgb_value |= component_value

    # The parsed color is fully opaque. Its alpha value is 1.
    # 255 << 24 is 0xFF000000, which as a 32-bit int is -16777216.
    return DrColor(-16777216 + rgb_value)


def parse_system_color(value: str) -> DrColor:
    system_colors = {
        "activeborder": -4934476,
        "activecaption": -6703919,
        "captiontext": -6703919,
        "appworkspace": -5526613,
        "background": -986896,
        "buttonface": -986896,
        "threedface": -986896,
        "buttonhighlight": -1,
        "buttonshadow": -6250336,
        "threeddarkshadow": -6250336,
        "threedhighlight": -6250336,
        "threedlightshadow": -6250336,
        "threedshadow": -6250336,
        "buttontext": -986896,
        "graytext": -9605779,
        "highlight": -13395457,
        "highlighttext": -1,
        "inactiveborder": -722948,
        "inactivecaption": -4207141,
        "inactivecaptiontext": -16777216,
        "infobackground": -1842205,
        "infotext": -16777216,
        "menu": -986896,
        "menutext": -16777216,
        "scrollbar": -3618616,
        "window": -1,
        "windowframe": -10197916,
        "windowtext": -16777216,
    }

    key = stringutil.ascii_lower_case(value)
    if key not in system_colors:
        return DrColor.Empty

    color = Color.from_argb(system_colors[key])
    return DrColor.from_native_color(color)