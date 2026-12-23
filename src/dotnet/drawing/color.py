from __future__ import annotations

import operator

from dotnet.drawing._known import KNOWN
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.drawing._values import hash_key
    from dotnet.drawing._values import int32
    from dotnet.exceptions import ArgumentException
else:
    hash_key = _lazy_import(globals(), 'hash_key', 'dotnet.drawing._values', 'hash_key')
    int32 = _lazy_import(globals(), 'int32', 'dotnet.drawing._values', 'int32')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')

_KNOWN_VALID = 0x0001
_ARGB_VALID = 0x0002
_NAMES = {k: name for k, name, _argb, _system, _static in KNOWN}
_ARGB = {k: argb for k, _name, argb, _system, _static in KNOWN}
_SYSTEM = {k for k, _name, _argb, system, _static in KNOWN if system}


def _byte(value: int, name: str) -> int:
    value = operator.index(value)
    if not 0 <= value <= 0xFF:
        raise ArgumentException(f"Value of '{value}' is not valid for '{name}'. '{name}' should be greater than or "
                                f"equal to 0 and less than or equal to 255.")
    return value


class Color:

    __slots__ = ("_value", "_state", "_known")

    empty: Color
    transparent: Color
    alice_blue: Color
    antique_white: Color
    aqua: Color
    aquamarine: Color
    azure: Color
    beige: Color
    bisque: Color
    black: Color
    blanched_almond: Color
    blue: Color
    blue_violet: Color
    brown: Color
    burly_wood: Color
    cadet_blue: Color
    chartreuse: Color
    chocolate: Color
    coral: Color
    cornflower_blue: Color
    cornsilk: Color
    crimson: Color
    cyan: Color
    dark_blue: Color
    dark_cyan: Color
    dark_goldenrod: Color
    dark_gray: Color
    dark_green: Color
    dark_khaki: Color
    dark_magenta: Color
    dark_olive_green: Color
    dark_orange: Color
    dark_orchid: Color
    dark_red: Color
    dark_salmon: Color
    dark_sea_green: Color
    dark_slate_blue: Color
    dark_slate_gray: Color
    dark_turquoise: Color
    dark_violet: Color
    deep_pink: Color
    deep_sky_blue: Color
    dim_gray: Color
    dodger_blue: Color
    firebrick: Color
    floral_white: Color
    forest_green: Color
    fuchsia: Color
    gainsboro: Color
    ghost_white: Color
    gold: Color
    goldenrod: Color
    gray: Color
    green: Color
    green_yellow: Color
    honeydew: Color
    hot_pink: Color
    indian_red: Color
    indigo: Color
    ivory: Color
    khaki: Color
    lavender: Color
    lavender_blush: Color
    lawn_green: Color
    lemon_chiffon: Color
    light_blue: Color
    light_coral: Color
    light_cyan: Color
    light_goldenrod_yellow: Color
    light_gray: Color
    light_green: Color
    light_pink: Color
    light_salmon: Color
    light_sea_green: Color
    light_sky_blue: Color
    light_slate_gray: Color
    light_steel_blue: Color
    light_yellow: Color
    lime: Color
    lime_green: Color
    linen: Color
    magenta: Color
    maroon: Color
    medium_aquamarine: Color
    medium_blue: Color
    medium_orchid: Color
    medium_purple: Color
    medium_sea_green: Color
    medium_slate_blue: Color
    medium_spring_green: Color
    medium_turquoise: Color
    medium_violet_red: Color
    midnight_blue: Color
    mint_cream: Color
    misty_rose: Color
    moccasin: Color
    navajo_white: Color
    navy: Color
    old_lace: Color
    olive: Color
    olive_drab: Color
    orange: Color
    orange_red: Color
    orchid: Color
    pale_goldenrod: Color
    pale_green: Color
    pale_turquoise: Color
    pale_violet_red: Color
    papaya_whip: Color
    peach_puff: Color
    peru: Color
    pink: Color
    plum: Color
    powder_blue: Color
    purple: Color
    red: Color
    rosy_brown: Color
    royal_blue: Color
    saddle_brown: Color
    salmon: Color
    sandy_brown: Color
    sea_green: Color
    sea_shell: Color
    sienna: Color
    silver: Color
    sky_blue: Color
    slate_blue: Color
    slate_gray: Color
    snow: Color
    spring_green: Color
    steel_blue: Color
    tan: Color
    teal: Color
    thistle: Color
    tomato: Color
    turquoise: Color
    violet: Color
    wheat: Color
    white: Color
    white_smoke: Color
    yellow: Color
    yellow_green: Color
    rebecca_purple: Color

    def __init__(self) -> None:
        self._value = 0
        self._state = 0
        self._known = 0

    @staticmethod
    def _of(argb: int) -> Color:
        color = Color()
        color._value = operator.index(argb) & 0xFFFFFFFF
        color._state = _ARGB_VALID
        return color

    @staticmethod
    def _known_of(known: int) -> Color:
        color = Color()
        color._state = _KNOWN_VALID
        color._known = known
        return color

    @property
    def _argb(self) -> int:
        return _ARGB[self._known] if self._state & _KNOWN_VALID else self._value

    @staticmethod
    def from_argb(*args) -> Color:
        if len(args) == 1:
            return Color._of(args[0])
        if len(args) == 2:
            alpha, base = args
            return Color._of(_byte(alpha, "alpha") << 24 | base._argb & 0x00FFFFFF)
        if len(args) == 3:
            red, green, blue = args
            return Color._of(0xFF000000 | _byte(red, "red") << 16 | _byte(green, "green") << 8 | _byte(blue, "blue"))
        alpha, red, green, blue = args
        alpha, red, green, blue = (_byte(alpha, "alpha"), _byte(red, "red"), _byte(green, "green"),
                                   _byte(blue, "blue"))
        return Color._of(alpha << 24 | red << 16 | green << 8 | blue)

    @property
    def a(self) -> int:
        return self._argb >> 24 & 0xFF

    @property
    def r(self) -> int:
        return self._argb >> 16 & 0xFF

    @property
    def g(self) -> int:
        return self._argb >> 8 & 0xFF

    @property
    def b(self) -> int:
        return self._argb & 0xFF

    @property
    def is_empty(self) -> bool:
        return self._state == 0

    def to_argb(self) -> int:
        return int32(self._argb)

    @property
    def is_known_color(self) -> bool:
        return bool(self._state & _KNOWN_VALID)

    @property
    def is_named_color(self) -> bool:
        return bool(self._state & _KNOWN_VALID)

    @property
    def is_system_color(self) -> bool:
        return bool(self._state & _KNOWN_VALID) and self._known in _SYSTEM

    @property
    def name(self) -> str:
        if self._state & _KNOWN_VALID:
            return _NAMES[self._known]
        if self._state & _ARGB_VALID:
            return format(self._value, "x")
        return "0"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Color):
            return NotImplemented
        return self._value == other._value and self._state == other._state and self._known == other._known

    def __hash__(self) -> int:
        return hash_key(self._value, self._state, self._known)

    def equals(self, obj: object) -> bool:
        return isinstance(obj, Color) and self == obj

    def get_hash_code(self) -> int:
        return hash(self)

    def to_string(self) -> str:
        if self._state == 0:
            return "Color [Empty]"
        if self._state & _KNOWN_VALID:
            return f"Color [{_NAMES[self._known]}]"
        return f"Color [A={self.a}, R={self.r}, G={self.g}, B={self.b}]"

    def __str__(self) -> str:
        return self.to_string()

    def __repr__(self) -> str:
        return self.to_string()


Color.empty = Color()
for _k, _name, _argb_value, _system, _static in KNOWN:
    if _static is not None:
        setattr(Color, _static, Color._known_of(_k))
