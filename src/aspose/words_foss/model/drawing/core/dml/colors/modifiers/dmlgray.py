from __future__ import annotations
import math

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

_INT32_MIN = -2147483648
_INT32_MAX = 2147483647


def _double_to_int32(value: float) -> int:
    # C# (int) cast of a double: truncates toward zero, saturates, NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= _INT32_MAX:
        return _INT32_MAX
    if value <= _INT32_MIN:
        return _INT32_MIN
    return math.trunc(value)


class DmlGray(DmlColorModifier):
    def clone(self) -> IDmlColorModifier:
        return DmlGray()

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.Gray

    def modify(self, color: DrColor) -> DrColor:
        # Rec. ITU-R BT.601-4: EY = 0.299 ER + 0.587 EG + 0.114 EB
        ey = 0.299 * color.r + 0.587 * color.g + 0.114 * color.b
        ey_int = _double_to_int32(ey)
        return DrColor(color.a, ey_int, ey_int, ey_int)

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        writer.builder.write_empty_element(
            ('' if prefix is None else prefix) + ":gray"
        )