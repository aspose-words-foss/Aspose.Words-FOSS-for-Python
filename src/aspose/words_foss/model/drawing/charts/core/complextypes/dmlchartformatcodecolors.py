from __future__ import annotations
import re

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.charts.core import dmlchartrenderingutil
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    dmlchartrenderingutil = _lazy_import(globals(), 'dmlchartrenderingutil', 'aspose.words_foss.model.drawing.charts.core', 'dmlchartrenderingutil')

__square_brackets_code_regex: re.Pattern[str] = re.compile(r"\[\w*\s*\d*\]")
__format_code_colors: StringToObjDictionary[DrColor]
__argb_color_17: int = 0xff9999ff - 2**32
__argb_color_18: int = 0xff993366 - 2**32
__argb_color_19: int = 0xffffffcc - 2**32
__argb_color_20: int = 0xffccffff - 2**32
__argb_color_21: int = 0xff660066 - 2**32
__argb_color_22: int = 0xffff8080 - 2**32
__argb_color_23: int = 0xff0066CC - 2**32
__argb_color_24: int = 0xffccccff - 2**32
__argb_color_25: int = 0xff000080 - 2**32
__argb_color_33: int = 0xff00ccff - 2**32
__argb_color_34: int = 0xffccffff - 2**32
__argb_color_35: int = 0xffccffcc - 2**32
__argb_color_36: int = 0xffffff99 - 2**32
__argb_color_37: int = 0xff99ccff - 2**32
__argb_color_38: int = 0xffff99cc - 2**32
__argb_color_39: int = 0xffcc99ff - 2**32
__argb_color_40: int = 0xffffcc99 - 2**32
__argb_color_41: int = 0xff3366ff - 2**32
__argb_color_42: int = 0xff33cccc - 2**32
__argb_color_43: int = 0xff99cc00 - 2**32
__argb_color_44: int = 0xffffcc00 - 2**32
__argb_color_45: int = 0xffff9900 - 2**32
__argb_color_46: int = 0xffff6600 - 2**32
__argb_color_47: int = 0xff666699 - 2**32
__argb_color_48: int = 0xff969696 - 2**32
__argb_color_49: int = 0xff003366 - 2**32
__argb_color_50: int = 0xff339966 - 2**32
__argb_color_51: int = 0xff003300 - 2**32
__argb_color_52: int = 0xff333300 - 2**32
__argb_color_53: int = 0xff993300 - 2**32
__argb_color_54: int = 0xff993366 - 2**32
__argb_color_55: int = 0xff333399 - 2**32
__argb_color_56: int = 0xff333333 - 2**32


def _static_init() -> None:
    global __format_code_colors
    __format_code_colors = StringToObjDictionary(False)

    # Colors by Name.
    __format_code_colors.add("Black", DrColor.Black)
    __format_code_colors.add("Green", DrColor.Green)
    __format_code_colors.add("White", DrColor.White)
    __format_code_colors.add("Blue", DrColor.Blue)
    __format_code_colors.add("Magenta", DrColor.Magenta)
    __format_code_colors.add("Yellow", DrColor.Yellow)
    __format_code_colors.add("Cyan", DrColor.Cyan)
    __format_code_colors.add("Red", DrColor.Red)

    # Colors by index.
    __format_code_colors.add("Color1", DrColor.Black)
    __format_code_colors.add("Color2", DrColor.White)
    __format_code_colors.add("Color3", DrColor.Red)
    __format_code_colors.add("Color4", DrColor.Lime)
    __format_code_colors.add("Color5", DrColor.Blue)
    __format_code_colors.add("Color6", DrColor.Yellow)
    __format_code_colors.add("Color7", DrColor.Magenta)
    __format_code_colors.add("Color8", DrColor.Cyan)
    __format_code_colors.add("Color9", DrColor.Maroon)
    __format_code_colors.add("Color10", DrColor.Green)
    __format_code_colors.add("Color11", DrColor.Navy)
    __format_code_colors.add("Color12", DrColor.Olive)
    __format_code_colors.add("Color13", DrColor.Purple)
    __format_code_colors.add("Color14", DrColor.Teal)
    __format_code_colors.add("Color15", DrColor.Silver)
    __format_code_colors.add("Color16", DrColor.Gray)
    __format_code_colors.add("Color17", DrColor(__argb_color_17))
    __format_code_colors.add("Color18", DrColor(__argb_color_18))
    __format_code_colors.add("Color19", DrColor(__argb_color_19))
    __format_code_colors.add("Color20", DrColor(__argb_color_20))
    __format_code_colors.add("Color21", DrColor(__argb_color_21))
    __format_code_colors.add("Color22", DrColor(__argb_color_22))
    __format_code_colors.add("Color23", DrColor(__argb_color_23))
    __format_code_colors.add("Color24", DrColor(__argb_color_24))
    __format_code_colors.add("Color25", DrColor(__argb_color_25))
    __format_code_colors.add("Color26", DrColor.Magenta)
    __format_code_colors.add("Color27", DrColor.Yellow)
    __format_code_colors.add("Color28", DrColor.Cyan)
    __format_code_colors.add("Color29", DrColor.Purple)
    __format_code_colors.add("Color30", DrColor.Maroon)
    __format_code_colors.add("Color31", DrColor.Teal)
    __format_code_colors.add("Color32", DrColor.Blue)
    __format_code_colors.add("Color33", DrColor(__argb_color_33))
    __format_code_colors.add("Color34", DrColor(__argb_color_34))
    __format_code_colors.add("Color35", DrColor(__argb_color_35))
    __format_code_colors.add("Color36", DrColor(__argb_color_36))
    __format_code_colors.add("Color37", DrColor(__argb_color_37))
    __format_code_colors.add("Color38", DrColor(__argb_color_38))
    __format_code_colors.add("Color39", DrColor(__argb_color_39))
    __format_code_colors.add("Color40", DrColor(__argb_color_40))
    __format_code_colors.add("Color41", DrColor(__argb_color_41))
    __format_code_colors.add("Color42", DrColor(__argb_color_42))
    __format_code_colors.add("Color43", DrColor(__argb_color_43))
    __format_code_colors.add("Color44", DrColor(__argb_color_44))
    __format_code_colors.add("Color45", DrColor(__argb_color_45))
    __format_code_colors.add("Color46", DrColor(__argb_color_46))
    __format_code_colors.add("Color47", DrColor(__argb_color_47))
    __format_code_colors.add("Color48", DrColor(__argb_color_48))
    __format_code_colors.add("Color49", DrColor(__argb_color_49))
    __format_code_colors.add("Color50", DrColor(__argb_color_50))
    __format_code_colors.add("Color51", DrColor(__argb_color_51))
    __format_code_colors.add("Color52", DrColor(__argb_color_52))
    __format_code_colors.add("Color53", DrColor(__argb_color_53))
    __format_code_colors.add("Color54", DrColor(__argb_color_54))
    __format_code_colors.add("Color55", DrColor(__argb_color_55))
    __format_code_colors.add("Color56", DrColor(__argb_color_56))


def get_color(formatCode: str) -> DrColor:
    match = __square_brackets_code_regex.search(formatCode)
    string_with_color = "" if match is None else match.group(0).lstrip("[").rstrip("]")
    string_with_color = dmlchartrenderingutil.SpaceRegex.sub("", string_with_color)

    color = __format_code_colors[string_with_color]
    return color if color is not None else DrColor.Empty


def get_value_color(value: float, formatCode: str) -> DrColor:
    formats = formatCode.split(dmlchartrenderingutil.SectionSeparator)

    if mathutil.is_zero(value):
        color = get_color(formats[2]) if len(formats) > 2 else get_color(formats[0])
    elif value > 0:
        color = get_color(formats[0])
    else:
        color = get_color(formats[1]) if len(formats) > 1 else get_color(formatCode)

    return color


_static_init()