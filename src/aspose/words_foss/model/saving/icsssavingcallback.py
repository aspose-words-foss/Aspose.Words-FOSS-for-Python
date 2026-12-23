from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.csssavingargs import CssSavingArgs


class ICssSavingCallback(ABC):
    @abstractmethod
    def css_saving(self, args: CssSavingArgs) -> None:
        raise NotImplementedError