from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifier import DmlColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing import scrgbutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolormodifier import IDmlColorModifier
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    scrgbutil = _lazy_import(globals(), 'scrgbutil', 'aspose.foundation.drawing', 'scrgbutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')


class DmlInverseGamma(DmlColorModifier):

    def clone(self) -> IDmlColorModifier:
        return DmlInverseGamma()

    @staticmethod
    def inverse_gamma(comp: int) -> int:
        norm_comp = comp / 255.0
        return mathutil.double_to_int(scrgbutil.linearize(norm_comp) * 255)

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.InverseGamma

    def modify(self, color: DrColor) -> DrColor:
        r = self.inverse_gamma(color.r)
        g = self.inverse_gamma(color.g)
        b = self.inverse_gamma(color.b)
        return DrColor(color.a, r, g, b)

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        text = '' if prefix is None else prefix
        writer.builder.write_empty_element(f"{text}:invGamma")