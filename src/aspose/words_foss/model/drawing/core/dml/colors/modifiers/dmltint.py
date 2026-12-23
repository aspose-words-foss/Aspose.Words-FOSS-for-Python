from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlscrgbcolormodifier import DmlScRgbColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlpercentagebasedcolormodifier import DmlPercentageBasedColorModifier
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')
    DmlPercentageBasedColorModifier = _lazy_import(globals(), 'DmlPercentageBasedColorModifier', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlpercentagebasedcolormodifier', 'DmlPercentageBasedColorModifier')


class DmlTint(DmlScRgbColorModifier):
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, value: float, /) -> None: ...

    @overload
    def __init__(self, value: float, gammaShift: bool, /) -> None: ...

    def __init__(self, value: float = ..., gammaShift: bool = ..., /) -> None:
        if value is ...:
            super().__init__()
        elif gammaShift is ...:
            super().__init__(value, False)
        else:
            super().__init__(value, gammaShift)

    def create_empty_object(self) -> DmlPercentageBasedColorModifier:
        return DmlTint()

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.Tint

    def modify_component(self, normComp: float, compIndex: int) -> float:
        value = self.value
        if value >= 0.0:
            return normComp * value + (1 - value)
        return normComp * (1 + value)

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        DmlPercentageBasedColorModifier.write_core("tint", prefix, self.value, writer)