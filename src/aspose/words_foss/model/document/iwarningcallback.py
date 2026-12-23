from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.document.warninginfo import WarningInfo


class IWarningCallback(ABC):
    @abstractmethod
    def warning(self, info: WarningInfo) -> None:
        raise NotImplementedError