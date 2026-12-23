from __future__ import annotations

import copy

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.guides.idmlguidevalueprovider import IDmlGuideValueProvider


class DmlFormula:
    def __init__(self) -> None:
        self.__source: str = None

    def calculate(self, guideValueProvider: IDmlGuideValueProvider) -> float:
        raise NotImplementedError

    def clone(self) -> DmlFormula:
        return copy.copy(self)

    @property
    def source(self) -> str:
        return self.__source

    @source.setter
    def source(self, value: str) -> None:
        self.__source = value