from __future__ import annotations

import math
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')


def _int_div(a: int, b: int) -> int:
    # C# integer division: the quotient truncates toward zero, Python's // floors
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def _double_to_int32(value: float) -> int:
    # C# (int) of a double: truncates toward zero and saturates; NaN gives 0
    if value != value:
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return math.trunc(value)


class HSLColor:
    __hsl_max: int = 240
    __rgb_max: int = 255
    __undefined_hue: int = (__hsl_max * 2) // 3

    @overload
    def __init__(self, hue: float, sat: float, lum: float, /) -> None: ...
    @overload
    def __init__(self, rgb: DrColor, /) -> None: ...
    def __init__(self, hue: float | DrColor, sat: float = ..., lum: float = ..., /) -> None:
        self.__hue: float = 0.0
        self.__sat: float = 0.0
        self.__lum: float = 0.0
        if not isinstance(hue, DrColor):
            # HSLColor(hue, sat, lum): each value goes through its property
            self.hue = hue
            self.sat = sat
            self.lum = lum
            return

        rgb = hue
        r = rgb.r / 255.0
        g = rgb.g / 255.0
        b = rgb.b / 255.0

        max_ = max(max(r, g), b)
        min_ = min(min(r, g), b)

        mid = (max_ + min_) / 2.0
        self.__lum = mid
        self.__hue = mid
        self.__sat = mid

        if max_ == min_:
            self.__hue = 0.0  # achromatic
            self.__sat = 0.0
        else:
            d = max_ - min_
            self.__sat = d / (2.0 - max_ - min_) if self.__lum > 0.5 else d / (max_ + min_)

            if r == max_:
                self.__hue = (g - b) / d + (6 if g < b else 0)
            elif g == max_:
                self.__hue = (b - r) / d + 2
            elif b == max_:
                self.__hue = (r - g) / d + 4
        self.__hue /= 6.0

    @property
    def hue(self) -> float:
        return self.__hue

    @hue.setter
    def hue(self, value: float) -> None:
        self.__hue = mathutil.fit_to_range(value, 0.0, 1.0)

    @property
    def sat(self) -> float:
        return self.__sat

    @sat.setter
    def sat(self, value: float) -> None:
        self.__sat = mathutil.fit_to_range(value, 0.0, 1.0)

    @property
    def lum(self) -> float:
        return self.__lum

    @lum.setter
    def lum(self, value: float) -> None:
        self.__lum = mathutil.fit_to_range(value, 0.0, 1.0)

    @staticmethod
    def color_diff(colorA: int, colorB: int) -> float:
        ar = colorA & 0x000000FF
        ag = (colorA & 0x0000FF00) >> 8
        ab = (colorA & 0x00FF0000) >> 16

        br = colorB & 0x000000FF
        bg = (colorB & 0x0000FF00) >> 8
        bb = (colorB & 0x00FF0000) >> 16

        hsla = HSLColor(DrColor.from_argb(ar, ag, ab))
        hslb = HSLColor(DrColor.from_argb(br, bg, bb))

        diff = abs(hsla.sat - hslb.sat) + abs(hsla.lum - hslb.lum)

        # Hue is undefined for achromatic color so skip component from calculation.
        if not (HSLColor.is_achromatic(ar, ag, ab) or HSLColor.is_achromatic(br, bg, bb)):
            diff += abs(hsla.hue - hslb.hue)

        return diff

    @staticmethod
    def hue_to_rgb(p: float, q: float, t: float) -> float:
        if t < 0.0:
            t += 1.0

        if t > 1.0:
            t -= 1.0

        if t < 1.0 / 6.0:
            return p + (q - p) * 6.0 * t

        if t < 1.0 / 2.0:
            return q

        if t < 2.0 / 3.0:
            return p + (q - p) * (2 / 3.0 - t) * 6.0

        return p

    @staticmethod
    def is_achromatic(r: int, g: int, b: int) -> bool:
        return (r == g) and (g == b)

    @staticmethod
    def office_from_dr_color(rgbColor: DrColor) -> HSLColor:
        hsl_max = HSLColor.__hsl_max
        rgb_max = HSLColor.__rgb_max
        undefined_hue = HSLColor.__undefined_hue

        # intermediate value: % of spread from max
        r = rgbColor.r
        g = rgbColor.g
        b = rgbColor.b

        # calculate lightness
        # max and min RGB values
        c_max = max(max(r, g), b)
        c_min = min(min(r, g), b)

        l = _int_div((c_max + c_min) * hsl_max + rgb_max, 2 * rgb_max)

        if c_max == c_min:
            # r=g=b --> achromatic case
            s = 0  # saturation
            h = undefined_hue  # hue
        else:
            # chromatic case

            # saturation
            if l <= hsl_max // 2:
                s = _int_div((c_max - c_min) * hsl_max + _int_div(c_max + c_min, 2), c_max + c_min)
            else:
                s = _int_div(
                    (c_max - c_min) * hsl_max + _int_div(2 * rgb_max - c_max - c_min, 2),
                    2 * rgb_max - c_max - c_min,
                )

            # hue
            delta_r = _int_div((c_max - r) * (hsl_max // 6) + _int_div(c_max - c_min, 2), c_max - c_min)
            delta_g = _int_div((c_max - g) * (hsl_max // 6) + _int_div(c_max - c_min, 2), c_max - c_min)
            delta_b = _int_div((c_max - b) * (hsl_max // 6) + _int_div(c_max - c_min, 2), c_max - c_min)

            if r == c_max:
                h = delta_b - delta_g
            elif g == c_max:
                h = (hsl_max // 3) + delta_r - delta_b
            else:  # B == cMax
                h = _int_div(2 * hsl_max, 3) + delta_g - delta_r

            if h < 0:
                h += hsl_max

            if h > hsl_max:
                h -= hsl_max

        return HSLColor(h / float(hsl_max), s / float(hsl_max), l / float(hsl_max))

    @staticmethod
    def office_hue_to_rgb(n1: int, n2: int, hue: int) -> int:
        hsl_max = HSLColor.__hsl_max

        # Range check: note values passed add/subtract thirds of range
        if hue < 0:
            hue += hsl_max

        if hue > hsl_max:
            hue -= hsl_max

        # Return the r, g or b value of this part of the hue range
        if hue < hsl_max // 6:
            return n1 + _int_div((n2 - n1) * hue + hsl_max // 12, hsl_max // 6)
        if hue < hsl_max // 2:
            return n2
        if hue < (hsl_max * 2) // 3:
            return n1 + _int_div((n2 - n1) * ((hsl_max * 2) // 3 - hue) + hsl_max // 12, hsl_max // 6)
        return n1

    def office_to_dr_color(self) -> DrColor:
        hsl_max = HSLColor.__hsl_max
        rgb_max = HSLColor.__rgb_max

        hue = _double_to_int32(self.hue * hsl_max)
        lum = _double_to_int32(self.lum * hsl_max)
        sat = _double_to_int32(self.sat * hsl_max)

        if sat == 0:
            # achromatic case; the C# checks hue against UndefinedHue here and does nothing
            r = g = b = _int_div(lum * rgb_max, hsl_max)
        else:
            # chromatic case: set up magic numbers
            if lum <= hsl_max // 2:
                magic2 = _int_div(lum * (hsl_max + sat) + hsl_max // 2, hsl_max)
            else:
                magic2 = lum + sat - _int_div(lum * sat + hsl_max // 2, hsl_max)
            magic1 = 2 * lum - magic2

            # get RGB, change units from HLSMAX to RGBMAX
            r = _int_div(
                HSLColor.office_hue_to_rgb(magic1, magic2, hue + hsl_max // 3) * rgb_max + hsl_max // 2,
                hsl_max,
            )
            g = _int_div(
                HSLColor.office_hue_to_rgb(magic1, magic2, hue) * rgb_max + hsl_max // 2,
                hsl_max,
            )
            b = _int_div(
                HSLColor.office_hue_to_rgb(magic1, magic2, hue - hsl_max // 3) * rgb_max + hsl_max // 2,
                hsl_max,
            )

        return DrColor.from_argb(r, g, b)

    @overload
    def to_dr_color(self) -> DrColor: ...
    @overload
    def to_dr_color(hue: float, sat: float, lum: float, /) -> DrColor: ...
    def to_dr_color(self, hue: float = ..., sat: float = ..., lum: float = ..., /) -> DrColor:
        if isinstance(self, HSLColor):
            # ToDrColor(): this color's own Hue, Sat and Lum
            hv, sv, lv = self.hue, self.sat, self.lum
        else:
            # HSLColor.ToDrColor(hue, sat, lum): the three arguments arrive one place to the left
            hv, sv, lv = self, hue, sat

        if lv == 0:
            r = g = b = 0.0
        elif sv == 0:
            r = g = b = lv
        else:
            q = lv * (1.0 + sv) if lv < 0.5 else lv + sv - lv * sv
            p = 2.0 * lv - q
            r = HSLColor.hue_to_rgb(p, q, hv + 1 / 3.0)
            g = HSLColor.hue_to_rgb(p, q, hv)
            b = HSLColor.hue_to_rgb(p, q, hv - 1 / 3.0)

        return DrColor.from_argb(
            _double_to_int32(255 * r),
            _double_to_int32(255 * g),
            _double_to_int32(255 * b),
        )