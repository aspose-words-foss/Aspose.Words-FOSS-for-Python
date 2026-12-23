from __future__ import annotations
from typing import overload

from aspose.words_foss.model.saving.pageset.pagesetbase import PageSetBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intlist import IntList
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.globalization import NumberParsing
    from aspose.words_foss.model.saving.pageset.pagesetenumerator import PageSetEnumerator
    from aspose.words_foss.model.saving.pageset.pagesetonpagesenumerator import PageSetOnPagesEnumerator
else:
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    PageSetOnPagesEnumerator = _lazy_import(globals(), 'PageSetOnPagesEnumerator', 'aspose.words_foss.model.saving.pageset.pagesetonpagesenumerator', 'PageSetOnPagesEnumerator')


class PageSetOnPages(PageSetBase):
    @overload
    def __init__(self, *pages: int) -> None: ...
    @overload
    def __init__(self, pages: str, /) -> None: ...
    def __init__(self, *pages: int | str) -> None:
        if len(pages) == 1 and isinstance(pages[0], str):
            # Build a list of pages.
            page_set = IntList()
            for page_string in pages[0].split(","):
                page = NumberParsing.parse_int32(page_string.strip())
                page_set.add(page)
            values = [0] * page_set.count
            page_set.copy_to(values)
        else:
            values = list(pages)
        self.check_for_negative_indices(values)
        # Protect against external data changes.
        self.__pages: list[int] = values

    @staticmethod
    def check_for_negative_indices(pages: list[int]) -> None:
        for page in pages:
            if page < 0:
                raise ArgumentOutOfRangeException("pages", "Negative page index specified.")

    def get_enumerator(self, documentPageCount: int) -> PageSetEnumerator:
        return PageSetOnPagesEnumerator(self.__pages, documentPageCount)