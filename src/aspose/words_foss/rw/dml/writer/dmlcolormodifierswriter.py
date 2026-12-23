from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolormodifier import IDmlColorModifier
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext


def write(prefix: str, colorModifiers: list[IDmlColorModifier], writer: IDmlShapeWriterContext) -> None:
    for modifier in colorModifiers:
        modifier.write(prefix, writer)