from dotnet.drawing import Color

from aspose.foundation.skia.system.drawing import systemcolors
from aspose.foundation.drawing.drcolor import DrColor


def from_native_color(nativeColor: Color) -> DrColor:
    return DrColor(nativeColor.to_argb())


def get_system_color(colorName: str) -> DrColor:
    color = Color.empty

    key = colorName.lower()
    if key == "window":
        color = systemcolors.Window
    elif key == "windowtext":
        color = systemcolors.WindowText
    # Ignore all other.

    return DrColor(color.to_argb())


def to_native_color(drColor: DrColor) -> Color:
    if drColor.is_empty:
        return Color.empty

    # check for system color "window"
    if DrColor.op_equality(drColor, DrColor.Window):
        return systemcolors.Window

    return Color.from_argb(drColor.to_argb())