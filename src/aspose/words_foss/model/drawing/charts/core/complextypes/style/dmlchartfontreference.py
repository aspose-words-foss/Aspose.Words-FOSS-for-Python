from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.styles.dmlfontreference import DmlFontReference
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.styles.dmlstylereferencebase import DmlStyleReferenceBase


class DmlChartFontReference(DmlFontReference):
    def __init__(self) -> None:
        super().__init__()
        self.__modifiers: list[str] = None

    def clone(self) -> DmlStyleReferenceBase:
        lhs = super().clone()
        if self.__modifiers is not None:
            lhs.__modifiers = list(self.__modifiers)
        return lhs

    def get_dml_solid_fill(self) -> DmlSolidFill:
        fill = DmlSolidFill()
        fill.color = self.color
        return fill

    @property
    def modifiers(self) -> list[str]:
        return self.__modifiers

    @modifiers.setter
    def modifiers(self, value: list[str]) -> None:
        self.__modifiers = value