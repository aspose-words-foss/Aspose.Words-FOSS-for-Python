from __future__ import annotations
import math
import struct

from aspose.foundation.skia.images.pal.graphics.brush.nativebrushpal import NativeBrushPal
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')


def _float32(value: float) -> float:
    # Round to the nearest float32: every C# float operation yields one.
    try:
        return struct.unpack("<f", struct.pack("<f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


def _float_to_int32(value: float) -> int:
    # C# (int) of a float: truncates toward zero, saturates, NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return math.trunc(value)


class GradientBrushPal(NativeBrushPal):
    __empty_blend_positions: list[float] = [0.0, 1.0]
    __empty_blend_factors: list[float] = [0.0, 1.0]

    @staticmethod
    def blend_start_end_colors(startColor: DrColor, endColor: DrColor, blendPositions: list[float], blendFactors: list[float]) -> list[DrColor]:
        if blendPositions is None:
            blendPositions = GradientBrushPal.__empty_blend_positions

        if blendFactors is None:
            blendFactors = GradientBrushPal.__empty_blend_factors

        n_samples = len(blendPositions)

        result_colors: list[DrColor] = [None] * n_samples

        sr = float(startColor.r)
        sg = float(startColor.g)
        sb = float(startColor.b)
        sa = float(startColor.a)

        er = float(endColor.r)
        eg = float(endColor.g)
        eb = float(endColor.b)
        ea = float(endColor.a)

        for i_sample in range(n_samples):
            if not 0 <= i_sample < len(blendFactors):
                raise IndexError("Index was outside the bounds of the array.")

            f = _float32(blendFactors[i_sample])
            one_minus_f = _float32(1.0 - f)

            # Blend alpha.
            ba = _float32(_float32(f * ea) + _float32(one_minus_f * sa))

            # Blend color.
            br = _float32(_float32(f * er) + _float32(one_minus_f * sr))
            bg = _float32(_float32(f * eg) + _float32(one_minus_f * sg))
            bb = _float32(_float32(f * eb) + _float32(one_minus_f * sb))

            result_colors[i_sample] = DrColor.from_argb(
                _float_to_int32(ba),
                _float_to_int32(br),
                _float_to_int32(bg),
                _float_to_int32(bb),
            )

        return result_colors