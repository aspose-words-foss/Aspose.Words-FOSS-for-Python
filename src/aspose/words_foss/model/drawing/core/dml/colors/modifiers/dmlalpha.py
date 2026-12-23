from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlpercentagebasedcolormodifier import DmlPercentageBasedColorModifier
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolorivertablemodifier import IDmlColorIvertableModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')


class DmlAlpha(DmlPercentageBasedColorModifier, IDmlColorIvertableModifier):
    def create_empty_object(self) -> DmlPercentageBasedColorModifier:
        return DmlAlpha()

    def invert(self) -> None:
        self.value = 1 - self.value

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.Alpha

    def modify(self, color: DrColor) -> DrColor:
        return DrColor(mathutil.double_to_int(255.0 * self.value), color)

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
        alpha_val = dmlpercentageutil.to_dml_percent_precision(self.value)
        self.write_core("alpha", prefix, alpha_val, writer)