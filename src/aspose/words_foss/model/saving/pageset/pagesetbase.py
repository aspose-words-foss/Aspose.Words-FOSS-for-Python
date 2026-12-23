from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.pageset.pagesetenumerator import PageSetEnumerator


class PageSetBase(ABC):

    @abstractmethod
    def get_enumerator(self, documentPageCount: int) -> PageSetEnumerator:
        raise NotImplementedError

    def __iter__(self):
        return iter(self.get_enumerator())

    def get_page_count(self, documentPageCount: int) -> int:
        page_count = 0
        for unused in self.get_enumerator(documentPageCount):
            page_count += 1

        return page_count

    def get_start_index(self, documentPageCount: int) -> int:
        enumerator = self.get_enumerator(documentPageCount)
        enumerator.move_next()
        return enumerator.current