from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.pagesavingargs import PageSavingArgs


class IPageSavingCallback(ABC):
    @abstractmethod
    def page_saving(self, args: PageSavingArgs) -> None:
        raise NotImplementedError