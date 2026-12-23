from __future__ import annotations

from typing import overload

from aspose.words_foss.model.saving.pageset.pagesetbase import PageSetBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import NumberParsing
    from dotnet.globalization import NumberStyles
    from aspose.words_foss.model.saving.pageset.pagerange import PageRange
    from aspose.words_foss.model.saving.pageset.pageparity import PageParity
    from aspose.words_foss.model.saving.pageset.pagesetenumerator import PageSetEnumerator
    from aspose.words_foss.model.saving.pageset.pagesetonrangesenumerator import PageSetOnRangesEnumerator
else:
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    NumberStyles = _lazy_import(globals(), 'NumberStyles', 'dotnet.globalization', 'NumberStyles')
    PageRange = _lazy_import(globals(), 'PageRange', 'aspose.words_foss.model.saving.pageset.pagerange', 'PageRange')
    PageParity = _lazy_import(globals(), 'PageParity', 'aspose.words_foss.model.saving.pageset.pageparity', 'PageParity')
    PageSetOnRangesEnumerator = _lazy_import(globals(), 'PageSetOnRangesEnumerator', 'aspose.words_foss.model.saving.pageset.pagesetonrangesenumerator', 'PageSetOnRangesEnumerator')


class PageSetOnRanges(PageSetBase):
    @overload
    def __init__(self, parity: PageParity, /, *ranges: PageRange) -> None: ...
    @overload
    def __init__(self, pages: str, /) -> None: ...
    def __init__(self, parity: PageParity | str, /, *ranges: PageRange) -> None:
        super().__init__()
        self.__parity = PageParity.Any
        if isinstance(parity, str):
            page_set: list[PageRange] = []
            for page_range_string in parity.split(","):
                page_range_parts = page_range_string.split("-")
                from_ = NumberParsing.parse_int32(
                    page_range_parts[0].strip(), NumberStyles.Integer, None
                )
                to = (
                    NumberParsing.parse_int32(
                        page_range_parts[1].strip(), NumberStyles.Integer, None
                    )
                    if len(page_range_parts) > 1
                    else from_
                )
                page_range = PageRange(from_, to)
                page_set.append(page_range)
            self.__ranges = page_set
        else:
            self.__parity = parity
            self.__ranges = PageSetOnRanges.copy_ranges(list(ranges))

    @staticmethod
    def copy_ranges(ranges: list[PageRange]) -> list[PageRange]:
        return list(ranges)

    def get_enumerator(self, documentPageCount: int) -> PageSetEnumerator:
        return PageSetOnRangesEnumerator(self.__parity, self.__ranges, documentPageCount)

    def __iter__(self):
        return iter(self.get_enumerator())