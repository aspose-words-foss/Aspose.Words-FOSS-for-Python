from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlscrgbcolormodifier import DmlScRgbColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlpercentagebasedcolormodifier import DmlPercentageBasedColorModifier
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')
    DmlPercentageBasedColorModifier = _lazy_import(globals(), 'DmlPercentageBasedColorModifier', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlpercentagebasedcolormodifier', 'DmlPercentageBasedColorModifier')


class DmlShade(DmlScRgbColorModifier):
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
        return DmlShade()

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.Shade

    def modify_component(self, normComp: float, compIndex: int) -> float:
        return mathutil.fit_to_range(normComp * self.value, 0.0, 1.0)

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        DmlPercentageBasedColorModifier.write_core("shade", prefix, self.value, writer)