from __future__ import annotations
from typing import overload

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


class DmlLuminanceOffset(DmlPercentageBasedColorModifier):

    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, value: float, /) -> None: ...

    def __init__(self, value: float = ..., /) -> None:
        super().__init__()
        if value is not ...:
            self.value = value

    def create_empty_object(self) -> DmlPercentageBasedColorModifier:
        return DmlLuminanceOffset()

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.LuminanceOffset

    def modify(self, color: DrColor) -> DrColor:
        hsl = HSLColor(color)
        hsl.lum += self.value
        return DrColor(color.a, hsl.to_dr_color())

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        self.write_core("lumOff", prefix, self.value, writer)