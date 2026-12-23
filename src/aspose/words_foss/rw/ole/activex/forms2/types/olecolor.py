from __future__ import annotations

from typing import overload

from dotnet.drawing import Color
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.system.drawing import systemcolors
    from aspose.words_foss.rw.ole.activex.forms2.types.olecolortype import OleColorType
else:
    systemcolors = _lazy_import(globals(), 'systemcolors', 'aspose.foundation.skia.system.drawing', 'systemcolors')
    OleColorType = _lazy_import(globals(), 'OleColorType', 'aspose.words_foss.rw.ole.activex.forms2.types.olecolortype', 'OleColorType')


class OleColor:
    def __init__(self, red: int, green: int, blue: int, type: OleColorType) -> None:
        self.__red: int = red
        self.__green: int = green
        self.__blue: int = blue
        self.__ole_color_type: OleColorType = type

    @property
    def color(self) -> Color:
        if self.__ole_color_type == OleColorType.SystemPalette:
            return OleColor.get_system_palette_color(self.__red | (self.__green << 8))
        return Color.from_argb(self.__red, self.__green, self.__blue)

    @overload
    def equals(self, obj: object, /) -> bool: ...

    @overload
    def equals(self, other: OleColor, /) -> bool: ...

    def equals(self, obj: object | OleColor, /) -> bool:
        if obj is None:
            return False

        if obj is self:
            return True

        if type(obj) is not type(self):
            return False

        other = obj

        return (
            self.__ole_color_type == other.__ole_color_type
            and self.__red == other.__red
            and self.__green == other.__green
            and self.__blue == other.__blue
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def __str__(self) -> str:
        return self.to_string()

    @staticmethod
    def from_color(color: Color) -> OleColor:
        return OleColor(
            color.r & 0xFF,
            color.g & 0xFF,
            color.b & 0xFF,
            OleColorType.Default,
        )

    @staticmethod
    def from_raw(raw: int) -> OleColor:
        return OleColor(
            raw & 0x000000FF,
            (raw & 0x0000FF00) >> 8,
            (raw & 0x00FF0000) >> 16,
            OleColorType((raw & 0xFF000000) >> 24),
        )

    def get_hash_code(self) -> int:
        hash_code = int(self.__ole_color_type)
        hash_code = (hash_code * 397) ^ self.__red
        hash_code = (hash_code * 397) ^ self.__green
        hash_code = (hash_code * 397) ^ self.__blue
        return ((hash_code + 0x80000000) & 0xFFFFFFFF) - 0x80000000

    @staticmethod
    def get_system_palette_color(paletteIndex: int) -> Color:
        colors = (
            systemcolors.ScrollBar,            # 0
            systemcolors.Desktop,              # 1
            systemcolors.ActiveCaption,        # 2
            systemcolors.InactiveCaption,      # 3
            systemcolors.MenuBar,              # 4
            systemcolors.Window,               # 5
            systemcolors.WindowFrame,          # 6
            systemcolors.MenuText,             # 7
            systemcolors.WindowText,           # 8
            systemcolors.ActiveCaptionText,    # 9
            systemcolors.ActiveBorder,         # 10
            systemcolors.InactiveBorder,       # 11
            systemcolors.AppWorkspace,         # 12
            systemcolors.Highlight,            # 13
            systemcolors.HighlightText,        # 14
            systemcolors.ButtonFace,           # 15
            systemcolors.ButtonShadow,         # 16
            systemcolors.GrayText,             # 17
            systemcolors.ControlText,          # 18
            systemcolors.InactiveCaptionText,  # 19
            systemcolors.ButtonHighlight,      # 20
            systemcolors.ControlDark,          # 21
            systemcolors.ControlLight,         # 22
            systemcolors.InfoText,             # 23
            systemcolors.Info,                 # 24
        )
        if 0 <= paletteIndex < len(colors):
            return colors[paletteIndex]
        return systemcolors.Desktop

    def to_raw(self) -> int:
        raw = (
            self.__red
            | (self.__green << 8)
            | (self.__blue << 16)
            | ((int(self.__ole_color_type) & 0xFF) << 24)
        )
        return raw

    def to_string(self) -> str:
        raw = self.to_raw()
        type_name = self.__ole_color_type.name
        red = self.__red & 0xFF
        green = self.__green & 0xFF
        blue = self.__blue & 0xFF
        return (
            f"Raw:0x{raw & 0xFFFFFFFF:08X}, RGB:({type_name}, "
            f"R:0x{red:02x}, G:0x{green:02x}, B:0x{blue:02x})"
        )