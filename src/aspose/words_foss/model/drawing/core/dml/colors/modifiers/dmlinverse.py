from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifier import DmlColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolormodifier import IDmlColorModifier
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')


class DmlInverse(DmlColorModifier):
    def clone(self) -> IDmlColorModifier:
        return DmlInverse()

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.Inverse

    def modify(self, color: DrColor) -> DrColor:
        return DrColor(color.a, 255 - color.r, 255 - color.g, 255 - color.b)

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        prefix_text = "" if prefix is None else prefix
        writer.builder.write_empty_element(prefix_text + ":inv")