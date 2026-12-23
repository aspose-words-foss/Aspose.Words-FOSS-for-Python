from __future__ import annotations
from aspose.foundation.collections.bidirectionalmaps.stringtoobjbidirectionalmap import StringToObjBidirectionalMap
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')

__color_map: StringToObjBidirectionalMap[DrColor] = StringToObjBidirectionalMap()


def _static_init() -> None:
    # Section 6.1.3.1 ST_ColorType (Color Type) of ECMA-376 documentation.
    __color_map.add_entry("none", DrColor.Transparent)
    __color_map.add_entry("maroon", DrColor.Maroon)
    __color_map.add_entry("red", DrColor.Red)
    __color_map.add_entry("yellow", DrColor.Yellow)
    __color_map.add_entry("olive", DrColor.Olive)
    __color_map.add_entry("purple", DrColor.Purple)
    __color_map.add_entry("fuchsia", DrColor.Fuchsia)
    __color_map.add_entry("white", DrColor.White)
    __color_map.add_entry("lime", DrColor.Lime)
    __color_map.add_entry("green", DrColor.Green)
    __color_map.add_entry("navy", DrColor.Navy)
    __color_map.add_entry("blue", DrColor.Blue)
    __color_map.add_entry("aqua", DrColor.Aqua)
    __color_map.add_entry("teal", DrColor.Teal)
    __color_map.add_entry("black", DrColor.Black)
    __color_map.add_entry("silver", DrColor.Silver)
    __color_map.add_entry("gray", DrColor.Gray)


def pal_color_to_vml(value: DrColor) -> str:
    return __color_map.get_key(value, "")


def vml_to_pal_color(value: str) -> DrColor:
    return __color_map.get_value(value, DrColor.Empty)


_static_init()