from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlscrgbcolormodifier import DmlScRgbColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlpercentagebasedcolormodifier import DmlPercentageBasedColorModifier
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')


class DmlBlue(DmlScRgbColorModifier):
    def create_empty_object(self) -> DmlPercentageBasedColorModifier:
        return DmlBlue()

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.Blue

    def modify_component(self, normComp: float, compIndex: int) -> float:
        # Change only the blue component.
        return self.value if compIndex == 2 else normComp

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        self.write_core("blue", prefix, self.value, writer)