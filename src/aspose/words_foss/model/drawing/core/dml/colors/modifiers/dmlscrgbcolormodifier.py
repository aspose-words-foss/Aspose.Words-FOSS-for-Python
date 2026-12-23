from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlpercentagebasedcolormodifier import DmlPercentageBasedColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing import scrgbutil
    from aspose.foundation.drawing.drcolor import DrColor
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    scrgbutil = _lazy_import(globals(), 'scrgbutil', 'aspose.foundation.drawing', 'scrgbutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')


class DmlScRgbColorModifier(DmlPercentageBasedColorModifier):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, value: float, gammaShift: bool, /) -> None: ...
    def __init__(self, value: float = ..., gammaShift: bool = ..., /) -> None:
        super().__init__()
        self.__gamma_shift: bool = False
        if value is not ...:
            self.value = value
            self.__gamma_shift = gammaShift

    @property
    def gamma_shift(self) -> bool:
        return self.__gamma_shift

    @staticmethod
    def get_normalized_component(argb: int, i: int) -> float:
        # () << 3 is an optimized () * 8
        argb = (argb >> ((2 - i) << 3)) & 0xFF
        return argb / 255.0

    def modify(self, color: DrColor) -> DrColor:
        argb_in = color.to_argb()

        # Modify R,G,B color components.
        # Alpha is not changed across the color spaces.
        argb_out = color.a
        for i in range(3):
            argb_out <<= 8

            norm_comp = self.get_normalized_component(argb_in, i)
            norm_comp = self.preprocess(norm_comp)

            # Apply the core modification in scRGB space and move back to sRGB afterwards.
            norm_comp = scrgbutil.linearize(norm_comp)
            norm_comp = self.modify_component(norm_comp, i)
            norm_comp = scrgbutil.de_linearize(norm_comp)

            norm_comp = self.postprocess(norm_comp)
            argb_out |= mathutil.fit_to_range(mathutil.double_to_int(norm_comp * 255.0), 0, 255)

        # C# int arithmetic wraps to a signed 32-bit value.
        argb_out = ((argb_out + 0x80000000) & 0xFFFFFFFF) - 0x80000000
        return DrColor(argb_out)

    def modify_component(self, normComp: float, compIndex: int) -> float:
        raise NotImplementedError

    def postprocess(self, component: float) -> float:
        return scrgbutil.linearize(component) if self.gamma_shift else component

    def preprocess(self, component: float) -> float:
        # At first glance, it seems that calculations should be carried out in the sRGB color space,
        # but in reality MS Word performs unnecessary steps to convert colors between color spaces,
        # leading to calculation errors. So to produce the result similar to MS Word
        # this sequence should be done without color space optimizations.
        return scrgbutil.de_linearize(component) if self.gamma_shift else component