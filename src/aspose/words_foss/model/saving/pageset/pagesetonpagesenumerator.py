from __future__ import annotations
from aspose.words_foss.model.saving.pageset.pagesetenumerator import PageSetEnumerator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


class PageSetOnPagesEnumerator(PageSetEnumerator):
    def __init__(self, pages: list[int], documentPageCount: int) -> None:
        super().__init__()
        self.__current_item: int = -1
        max_page_index = documentPageCount - 1
        self.__pages: list[int] = [0] * len(pages)
        for i in range(len(pages)):
            value = pages[i]
            if value == 2147483647:
                value = max_page_index
            elif value >= documentPageCount:
                raise ArgumentOutOfRangeException(
                    "pageIndex",
                    "Page index " + str(value)
                    + " exceeds the index of the last page "
                    + str(documentPageCount - 1) + " in the document.")
            self.__pages[i] = value

    @property
    def current(self) -> int:
        if not (0 <= self.__current_item < len(self.__pages)):
            raise IndexOutOfRangeException()
        return self.__pages[self.__current_item]

    def move_next(self) -> bool:
        self.__current_item += 1
        return self.__current_item < len(self.__pages)

    def reset(self) -> None:
        self.__current_item = -1

    def __iter__(self):
        return self

    def __next__(self):
        if self.move_next():
            return self.current
        raise StopIteration