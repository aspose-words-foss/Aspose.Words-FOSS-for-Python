from __future__ import annotations
from aspose.words_foss.model.saving.pageset.pagesetenumerator import PageSetEnumerator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.pageset.pageparity import PageParity
    from aspose.words_foss.model.saving.pageset.pagerange import PageRange
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
else:
    PageParity = _lazy_import(globals(), 'PageParity', 'aspose.words_foss.model.saving.pageset.pageparity', 'PageParity')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class PageSetOnRangesEnumerator(PageSetEnumerator):
    def __init__(self, parity: PageParity, ranges: list[PageRange], documentPageCount: int) -> None:
        super().__init__()
        self.__current_item: int = -1
        self.__current_offset: int = -1
        self.__parity: PageParity = parity
        self.__ranges: list[PageRange] = [r.initialize(documentPageCount) for r in ranges]

    @property
    def current(self) -> int:
        if not 0 <= self.__current_item < len(self.__ranges):
            raise IndexOutOfRangeException()
        return self.__ranges[self.__current_item].from_ + self.__current_offset

    @property
    def is_current_even(self) -> bool:
        # Only the zero test matters, and it agrees with C# for every int.
        return (self.current % 2) != 0

    def move_next(self) -> bool:
        move_result = self.move_next_unconditional()
        if self.__parity == PageParity.Any:
            pass
        elif self.__parity == PageParity.Even:
            while move_result and not self.is_current_even:
                move_result = self.move_next_unconditional()
        elif self.__parity == PageParity.Odd:
            while move_result and self.is_current_even:
                move_result = self.move_next_unconditional()
        else:
            raise InvalidOperationException("Unknown parity type encountered.")
        return move_result

    def move_next_unconditional(self) -> bool:
        if self.__current_item < 0:
            # Empty set?
            if len(self.__ranges) == 0:
                return False

            # Move iterator to start.
            self.__current_item = 0
            self.__current_offset = 0
            return True
        else:
            # Move to the next page in range if possible.
            if self.__ranges[self.__current_item].from_ + self.__current_offset < self.__ranges[self.__current_item].to:
                self.__current_offset += 1
                return True
            # Otherwise try to switch to the next range.
            elif self.__current_item < len(self.__ranges) - 1:
                self.__current_item += 1
                self.__current_offset = 0
                return True
            else:
                return False

    def reset(self) -> None:
        self.__current_item = -1
        self.__current_offset = -1

    def __iter__(self):
        return self

    def __next__(self) -> int:
        if self.move_next():
            return self.current
        raise StopIteration