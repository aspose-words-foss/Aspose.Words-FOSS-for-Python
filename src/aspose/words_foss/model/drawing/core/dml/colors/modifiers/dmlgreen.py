from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlscrgbcolormodifier import DmlScRgbColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlpercentagebasedcolormodifier import DmlPercentageBasedColorModifier
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    DmlPercentageBasedColorModifier = _lazy_import(globals(), 'DmlPercentageBasedColorModifier', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlpercentagebasedcolormodifier', 'DmlPercentageBasedColorModifier')
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')


class DmlGreen(DmlScRgbColorModifier):

    def create_empty_object(self) -> DmlPercentageBasedColorModifier:
        return DmlGreen()

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.Green

    def modify_component(self, normComp: float, compIndex: int) -> float:
        # Change only the green component.
        return self.value if compIndex == 1 else normComp

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        DmlPercentageBasedColorModifier.write_core("green", prefix, self.value, writer)