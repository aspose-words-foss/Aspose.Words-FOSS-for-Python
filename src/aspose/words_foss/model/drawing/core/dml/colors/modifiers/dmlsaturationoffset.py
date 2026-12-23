from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlpercentagebasedcolormodifier import DmlPercentageBasedColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.drawing.hslcolor import HSLColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    HSLColor = _lazy_import(globals(), 'HSLColor', 'aspose.foundation.drawing.hslcolor', 'HSLColor')
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')


class DmlSaturationOffset(DmlPercentageBasedColorModifier):

    def create_empty_object(self) -> DmlPercentageBasedColorModifier:
        return DmlSaturationOffset()

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.SaturationOffset

    def modify(self, color: DrColor) -> DrColor:
        hsl = HSLColor(color)
        result = DrColor(color.a, HSLColor.to_dr_color(hsl.hue, hsl.sat + self.value, hsl.lum))

        if not mathutil.is_zero(hsl.sat):
            return result

        # WORDSNET-20719 Strange behavior of MS Word. If saturation is zero MS Word uses the saturation
        # offset value multiplied by 5 when calculating the blue component. Received by an experimental way.
        blue_component_factor = 5.0
        color_zero_sat = HSLColor.to_dr_color(hsl.hue, self.value * blue_component_factor, hsl.lum)

        return DrColor(result.a, result.r, result.g, color_zero_sat.b)

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        DmlPercentageBasedColorModifier.write_core("satOff", prefix, self.value, writer)