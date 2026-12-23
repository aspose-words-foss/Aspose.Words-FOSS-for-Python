from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.styles.dmleffectreference import DmlEffectReference
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.styles.dmlstylereferencebase import DmlStyleReferenceBase


class DmlChartStyleReference(DmlEffectReference):
    def __init__(self) -> None:
        super().__init__()
        self.__modifiers = None

    def clone(self) -> DmlStyleReferenceBase:
        lhs = super().clone()
        if self.__modifiers is not None:
            lhs.__modifiers = list(self.__modifiers)
        return lhs

    @property
    def modifiers(self) -> list[str]:
        return self.__modifiers

    @modifiers.setter
    def modifiers(self, value: list[str]) -> None:
        self.__modifiers = value