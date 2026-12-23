from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.guides.dmlformula import DmlFormula


class IDmlFormulaFactory(ABC):
    @abstractmethod
    def create(self, formula: str) -> DmlFormula:
        raise NotImplementedError