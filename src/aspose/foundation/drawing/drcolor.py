from __future__ import annotations

from typing import overload

from aspose.foundation.drawing.drcolor_partial_part_1 import DrColor_partial_part_1
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing import drargb
else:
    drargb = _lazy_import(globals(), 'drargb', 'aspose.foundation.drawing', 'drargb')


def _int32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


class DrColor(DrColor_partial_part_1):
    RIndex: int = 2
    GIndex: int = 1
    BIndex: int = 0
    AIndex: int = 3
    AliceBlue: DrColor
    AntiqueWhite: DrColor
    Aqua: DrColor
    Aquamarine: DrColor
    Azure: DrColor
    Beige: DrColor
    Bisque: DrColor
    Black: DrColor
    BlanchedAlmond: DrColor
    Blue: DrColor
    BlueViolet: DrColor
    Brown: DrColor
    BurlyWood: DrColor
    CadetBlue: DrColor
    Chartreuse: DrColor
    Chocolate: DrColor
    Coral: DrColor
    CornflowerBlue: DrColor
    Cornsilk: DrColor
    Crimson: DrColor
    Cyan: DrColor
    DarkBlue: DrColor
    DarkCyan: DrColor
    DarkGoldenrod: DrColor
    DarkGray: DrColor
    DarkGreen: DrColor
    DarkKhaki: DrColor
    DarkMagenta: DrColor
    DarkOliveGreen: DrColor
    DarkOrange: DrColor
    DarkOrchid: DrColor
    DarkRed: DrColor
    DarkSalmon: DrColor
    DarkSeaGreen: DrColor
    DarkSlateBlue: DrColor
    DarkSlateGray: DrColor
    DarkTurquoise: DrColor
    DarkViolet: DrColor
    DeepPink: DrColor
    DeepSkyBlue: DrColor
    DimGray: DrColor
    DodgerBlue: DrColor
    Firebrick: DrColor
    FloralWhite: DrColor
    ForestGreen: DrColor
    Fuchsia: DrColor
    Gainsboro: DrColor
    GhostWhite: DrColor
    Gold: DrColor
    Gray: DrColor
    Green: DrColor
    GreenYellow: DrColor
    Goldenrod: DrColor
    Honeydew: DrColor
    HotPink: DrColor
    IndianRed: DrColor
    Indigo: DrColor
    Ivory: DrColor
    Khaki: DrColor
    Lavender: DrColor
    LavenderBlush: DrColor
    LawnGreen: DrColor
    LemonChiffon: DrColor
    LightBlue: DrColor
    LightCoral: DrColor
    LightCyan: DrColor
    LightGoldenrodYellow: DrColor
    LightGray: DrColor
    LightGreen: DrColor
    LightPink: DrColor
    LightSalmon: DrColor
    LightSeaGreen: DrColor
    LightSkyBlue: DrColor
    LightSlateGray: DrColor
    LightSteelBlue: DrColor
    LightYellow: DrColor
    Lime: DrColor
    LimeGreen: DrColor
    Linen: DrColor
    Magenta: DrColor
    Maroon: DrColor
    MediumAquamarine: DrColor
    MediumBlue: DrColor
    MediumOrchid: DrColor
    MediumPurple: DrColor
    MediumSeaGreen: DrColor
    MediumSlateBlue: DrColor
    MediumSpringGreen: DrColor
    MediumTurquoise: DrColor
    MediumVioletRed: DrColor
    MidnightBlue: DrColor
    MintCream: DrColor
    MistyRose: DrColor
    Moccasin: DrColor
    NavajoWhite: DrColor
    Navy: DrColor
    OldLace: DrColor
    Olive: DrColor
    OliveDrab: DrColor
    Orange: DrColor
    OrangeRed: DrColor
    Orchid: DrColor
    PaleGoldenrod: DrColor
    PaleGreen: DrColor
    PaleTurquoise: DrColor
    PaleVioletRed: DrColor
    PapayaWhip: DrColor
    PeachPuff: DrColor
    Peru: DrColor
    Pink: DrColor
    Plum: DrColor
    PowderBlue: DrColor
    Purple: DrColor
    Red: DrColor
    RosyBrown: DrColor
    RoyalBlue: DrColor
    SaddleBrown: DrColor
    Salmon: DrColor
    SandyBrown: DrColor
    SeaGreen: DrColor
    SeaShell: DrColor
    Sienna: DrColor
    Silver: DrColor
    SkyBlue: DrColor
    SlateBlue: DrColor
    SlateGray: DrColor
    Snow: DrColor
    SpringGreen: DrColor
    SteelBlue: DrColor
    Tan: DrColor
    Teal: DrColor
    Thistle: DrColor
    Tomato: DrColor
    Turquoise: DrColor
    Violet: DrColor
    Wheat: DrColor
    White: DrColor
    WhiteSmoke: DrColor
    Yellow: DrColor
    YellowGreen: DrColor
    Window: DrColor
    Transparent: DrColor
    Empty: DrColor
    __shift_a: int = 24
    __shift_r: int = 16
    __shift_g: int = 8
    __shift_b: int = 0
    __standard_color_names: dict[DrColor, str]

    @classmethod
    def _static_init(cls) -> None:
        cls.AliceBlue = cls(drargb.AliceBlue)
        cls.AntiqueWhite = cls(drargb.AntiqueWhite)
        cls.Aqua = cls(drargb.Aqua)
        cls.Aquamarine = cls(drargb.Aquamarine)
        cls.Azure = cls(drargb.Azure)
        cls.Beige = cls(drargb.Beige)
        cls.Bisque = cls(drargb.Bisque)
        cls.Black = cls(drargb.Black)
        cls.BlanchedAlmond = cls(drargb.BlanchedAlmond)
        cls.Blue = cls(drargb.Blue)
        cls.BlueViolet = cls(drargb.BlueViolet)
        cls.Brown = cls(drargb.Brown)
        cls.BurlyWood = cls(drargb.BurlyWood)
        cls.CadetBlue = cls(drargb.CadetBlue)
        cls.Chartreuse = cls(drargb.Chartreuse)
        cls.Chocolate = cls(drargb.Chocolate)
        cls.Coral = cls(drargb.Coral)
        cls.CornflowerBlue = cls(drargb.CornflowerBlue)
        cls.Cornsilk = cls(drargb.Cornsilk)
        cls.Crimson = cls(drargb.Crimson)
        cls.Cyan = cls(drargb.Cyan)
        cls.DarkBlue = cls(drargb.DarkBlue)
        cls.DarkCyan = cls(drargb.DarkCyan)
        cls.DarkGoldenrod = cls(drargb.DarkGoldenrod)
        cls.DarkGray = cls(drargb.DarkGray)
        cls.DarkGreen = cls(drargb.DarkGreen)
        cls.DarkKhaki = cls(drargb.DarkKhaki)
        cls.DarkMagenta = cls(drargb.DarkMagenta)
        cls.DarkOliveGreen = cls(drargb.DarkOliveGreen)
        cls.DarkOrange = cls(drargb.DarkOrange)
        cls.DarkOrchid = cls(drargb.DarkOrchid)
        cls.DarkRed = cls(drargb.DarkRed)
        cls.DarkSalmon = cls(drargb.DarkSalmon)
        cls.DarkSeaGreen = cls(drargb.DarkSeaGreen)
        cls.DarkSlateBlue = cls(drargb.DarkSlateBlue)
        cls.DarkSlateGray = cls(drargb.DarkSlateGray)
        cls.DarkTurquoise = cls(drargb.DarkTurquoise)
        cls.DarkViolet = cls(drargb.DarkViolet)
        cls.DeepPink = cls(drargb.DeepPink)
        cls.DeepSkyBlue = cls(drargb.DeepSkyBlue)
        cls.DimGray = cls(drargb.DimGray)
        cls.DodgerBlue = cls(drargb.DodgerBlue)
        cls.Firebrick = cls(drargb.Firebrick)
        cls.FloralWhite = cls(drargb.FloralWhite)
        cls.ForestGreen = cls(drargb.ForestGreen)
        cls.Fuchsia = cls(drargb.Fuchsia)
        cls.Gainsboro = cls(drargb.Gainsboro)
        cls.GhostWhite = cls(drargb.GhostWhite)
        cls.Gold = cls(drargb.Gold)
        cls.Gray = cls(drargb.Gray)
        cls.Green = cls(drargb.Green)
        cls.GreenYellow = cls(drargb.GreenYellow)
        cls.Goldenrod = cls(drargb.Goldenrod)
        cls.Honeydew = cls(drargb.Honeydew)
        cls.HotPink = cls(drargb.HotPink)
        cls.IndianRed = cls(drargb.IndianRed)
        cls.Indigo = cls(drargb.Indigo)
        cls.Ivory = cls(drargb.Ivory)
        cls.Khaki = cls(drargb.Khaki)
        cls.Lavender = cls(drargb.Lavender)
        cls.LavenderBlush = cls(drargb.LavenderBlush)
        cls.LawnGreen = cls(drargb.LawnGreen)
        cls.LemonChiffon = cls(drargb.LemonChiffon)
        cls.LightBlue = cls(drargb.LightBlue)
        cls.LightCoral = cls(drargb.LightCoral)
        cls.LightCyan = cls(drargb.LightCyan)
        cls.LightGoldenrodYellow = cls(drargb.LightGoldenrodYellow)
        cls.LightGray = cls(drargb.LightGray)
        cls.LightGreen = cls(drargb.LightGreen)
        cls.LightPink = cls(drargb.LightPink)
        cls.LightSalmon = cls(drargb.LightSalmon)
        cls.LightSeaGreen = cls(drargb.LightSeaGreen)
        cls.LightSkyBlue = cls(drargb.LightSkyBlue)
        cls.LightSlateGray = cls(drargb.LightSlateGray)
        cls.LightSteelBlue = cls(drargb.LightSteelBlue)
        cls.LightYellow = cls(drargb.LightYellow)
        cls.Lime = cls(drargb.Lime)
        cls.LimeGreen = cls(drargb.LimeGreen)
        cls.Linen = cls(drargb.Linen)
        cls.Magenta = cls(drargb.Magenta)
        cls.Maroon = cls(drargb.Maroon)
        cls.MediumAquamarine = cls(drargb.MediumAquamarine)
        cls.MediumBlue = cls(drargb.MediumBlue)
        cls.MediumOrchid = cls(drargb.MediumOrchid)
        cls.MediumPurple = cls(drargb.MediumPurple)
        cls.MediumSeaGreen = cls(drargb.MediumSeaGreen)
        cls.MediumSlateBlue = cls(drargb.MediumSlateBlue)
        cls.MediumSpringGreen = cls(drargb.MediumSpringGreen)
        cls.MediumTurquoise = cls(drargb.MediumTurquoise)
        cls.MediumVioletRed = cls(drargb.MediumVioletRed)
        cls.MidnightBlue = cls(drargb.MidnightBlue)
        cls.MintCream = cls(drargb.MintCream)
        cls.MistyRose = cls(drargb.MistyRose)
        cls.Moccasin = cls(drargb.Moccasin)
        cls.NavajoWhite = cls(drargb.NavajoWhite)
        cls.Navy = cls(drargb.Navy)
        cls.OldLace = cls(drargb.OldLace)
        cls.Olive = cls(drargb.Olive)
        cls.OliveDrab = cls(drargb.OliveDrab)
        cls.Orange = cls(drargb.Orange)
        cls.OrangeRed = cls(drargb.OrangeRed)
        cls.Orchid = cls(drargb.Orchid)
        cls.PaleGoldenrod = cls(drargb.PaleGoldenrod)
        cls.PaleGreen = cls(drargb.PaleGreen)
        cls.PaleTurquoise = cls(drargb.PaleTurquoise)
        cls.PaleVioletRed = cls(drargb.PaleVioletRed)
        cls.PapayaWhip = cls(drargb.PapayaWhip)
        cls.PeachPuff = cls(drargb.PeachPuff)
        cls.Peru = cls(drargb.Peru)
        cls.Pink = cls(drargb.Pink)
        cls.Plum = cls(drargb.Plum)
        cls.PowderBlue = cls(drargb.PowderBlue)
        cls.Purple = cls(drargb.Purple)
        cls.Red = cls(drargb.Red)
        cls.RosyBrown = cls(drargb.RosyBrown)
        cls.RoyalBlue = cls(drargb.RoyalBlue)
        cls.SaddleBrown = cls(drargb.SaddleBrown)
        cls.Salmon = cls(drargb.Salmon)
        cls.SandyBrown = cls(drargb.SandyBrown)
        cls.SeaGreen = cls(drargb.SeaGreen)
        cls.SeaShell = cls(drargb.SeaShell)
        cls.Sienna = cls(drargb.Sienna)
        cls.Silver = cls(drargb.Silver)
        cls.SkyBlue = cls(drargb.SkyBlue)
        cls.SlateBlue = cls(drargb.SlateBlue)
        cls.SlateGray = cls(drargb.SlateGray)
        cls.Snow = cls(drargb.Snow)
        cls.SpringGreen = cls(drargb.SpringGreen)
        cls.SteelBlue = cls(drargb.SteelBlue)
        cls.Tan = cls(drargb.Tan)
        cls.Teal = cls(drargb.Teal)
        cls.Thistle = cls(drargb.Thistle)
        cls.Tomato = cls(drargb.Tomato)
        cls.Turquoise = cls(drargb.Turquoise)
        cls.Violet = cls(drargb.Violet)
        cls.Wheat = cls(drargb.Wheat)
        cls.White = cls(drargb.White)
        cls.WhiteSmoke = cls(drargb.WhiteSmoke)
        cls.Yellow = cls(drargb.Yellow)
        cls.YellowGreen = cls(drargb.YellowGreen)
        # System color "Window" that should be resolved elsewhere.
        cls.Window = cls(0xEF, 0x11, 0x00, 0x00)
        cls.Transparent = cls(drargb.Transparent)
        cls.Empty = cls(drargb.Empty)
        cls.__standard_color_names = cls.build_standard_color_names()

    @staticmethod
    def build_standard_color_names() -> dict[DrColor, str]:
        result: dict[DrColor, str] = {}
        for name, value in vars(DrColor).items():
            if name.startswith("_") or not isinstance(value, DrColor):
                continue
            result[value] = name
        return result

    @staticmethod
    def correct_color_component(color: int) -> int:
        if color > 0xFF:
            color = 0xFF
        elif color < 0x0:
            color = 0x0
        return color

    @overload
    def __init__(self, argb: int, /) -> None: ...
    @overload
    def __init__(self, a: int, r: int, g: int, b: int, /) -> None: ...
    @overload
    def __init__(self, newAlpha: int, color: DrColor, /) -> None: ...
    @overload
    def __init__(self, r: int, g: int, b: int, /) -> None: ...
    def __init__(self, argb: int, r: int | DrColor = ..., g: int = ..., b: int = ..., /) -> None:
        if r is ...:
            # DrColor(argb): mArgb = argb
            self.__argb: int = _int32(argb)
            return
        if isinstance(r, DrColor):
            # DrColor(newAlpha, color): this(newAlpha, color.R, color.G, color.B)
            alpha, red, green, blue = argb, r.r, r.g, r.b
        elif b is ...:
            # DrColor(r, g, b): this(0xff, r, g, b)
            alpha, red, green, blue = 0xFF, argb, r, g
        else:
            # DrColor(a, r, g, b)
            alpha, red, green, blue = argb, r, g, b
        alpha = (DrColor.correct_color_component(alpha) & 0xFF) << DrColor.__shift_a
        red = (DrColor.correct_color_component(red) & 0xFF) << DrColor.__shift_r
        green = (DrColor.correct_color_component(green) & 0xFF) << DrColor.__shift_g
        blue = (DrColor.correct_color_component(blue) & 0xFF) << DrColor.__shift_b
        self.__argb: int = _int32(alpha | red | green | blue)

    @property
    def b(self) -> int:
        return (self.__argb >> DrColor.__shift_b) & 0xFF

    @property
    def g(self) -> int:
        return (self.__argb >> DrColor.__shift_g) & 0xFF

    @property
    def r(self) -> int:
        return (self.__argb >> DrColor.__shift_r) & 0xFF

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(a: DrColor, b: DrColor, /) -> bool: ...
    def equals(self, obj: object | DrColor, b: DrColor = ..., /) -> bool:
        if not isinstance(self, DrColor):
            # static Equals(a, b) with a null: equal only when b is null too
            return obj is None
        # instance Equals(obj), and static Equals(a, b) with a not null
        if not isinstance(obj, DrColor):
            return False
        return self.__argb == obj.__argb

    @staticmethod
    def op_equality(a: DrColor, b: DrColor) -> bool:
        return DrColor.equals(a, b)

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()


DrColor._static_init()