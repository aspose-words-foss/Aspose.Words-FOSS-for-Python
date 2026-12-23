from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlpercentagebasedcolormodifier import DmlPercentageBasedColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.drawing.hslcolor import HSLColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    HSLColor = _lazy_import(globals(), 'HSLColor', 'aspose.foundation.drawing.hslcolor', 'HSLColor')
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')


class DmlSaturationModulation(DmlPercentageBasedColorModifier):
    def create_empty_object(self) -> DmlPercentageBasedColorModifier:
        return DmlSaturationModulation()

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.SaturationModulation

    def modify(self, color: DrColor) -> DrColor:
        hsl = HSLColor(color)

        # WORDSNET-20638 MS Word does not limit the product of the saturation modulation value and the saturation.
        sat_with_sat_mod = hsl.sat * self.value

        return DrColor(color.a, HSLColor.to_dr_color(hsl.hue, sat_with_sat_mod, hsl.lum))

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        self.write_core("satMod", prefix, self.value, writer)