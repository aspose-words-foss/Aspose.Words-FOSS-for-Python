from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolormodifier import IDmlColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')


class DmlColorModifier(IDmlColorModifier):
    def clone(self) -> IDmlColorModifier:
        raise NotImplementedError

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hash code does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj
        return value.modifier_type == self.modifier_type

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        return int(self.modifier_type)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def modifier_type(self) -> DmlColorModifierType:
        raise NotImplementedError

    def modify(self, color: DrColor) -> DrColor:
        return color  # return the original color.

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        raise NotImplementedError