from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.guides.dmlguide import DmlGuide


class IDmlGuideFactory(ABC):
    @abstractmethod
    def create_common_guides(self) -> list[DmlGuide]:
        raise NotImplementedError

    @abstractmethod
    def create_guide(self, formula: str, name: str, isPreset: bool) -> DmlGuide:
        raise NotImplementedError