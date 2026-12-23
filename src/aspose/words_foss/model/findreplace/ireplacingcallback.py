from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.findreplace.replaceaction import ReplaceAction
    from aspose.words_foss.model.findreplace.replacingargs import ReplacingArgs


class IReplacingCallback(ABC):
    @abstractmethod
    def replacing(self, args: ReplacingArgs) -> ReplaceAction:
        raise NotImplementedError