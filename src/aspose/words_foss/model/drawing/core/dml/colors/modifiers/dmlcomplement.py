from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifier import DmlColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolormodifier import IDmlColorModifier
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.drawing.hslcolor import HSLColor
else:
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')
    HSLColor = _lazy_import(globals(), 'HSLColor', 'aspose.foundation.drawing.hslcolor', 'HSLColor')


class DmlComplement(DmlColorModifier):
    def clone(self) -> IDmlColorModifier:
        return DmlComplement()

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.Complement

    def modify(self, color: DrColor) -> DrColor:
        # Algorithm description http://serennu.com/colour/rgbtohsl.php
        hsl = HSLColor(color)
        tmp = hsl.hue + 0.5  # To opposite color on the color wheel.
        if tmp > 1.0:
            tmp -= 1.0
        hsl.hue = tmp
        return hsl.to_dr_color()

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        writer.builder.write_empty_element("{}:comp".format("" if prefix is None else prefix))