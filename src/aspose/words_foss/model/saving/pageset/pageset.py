from __future__ import annotations

from typing import Iterator, overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.pageset.pagerange import PageRange
    from aspose.words_foss.model.saving.pageset.pageparity import PageParity
    from aspose.words_foss.model.saving.pageset.pagesetbase import PageSetBase
    from aspose.words_foss.model.saving.pageset.pagesetonpages import PageSetOnPages
    from aspose.words_foss.model.saving.pageset.pagesetonranges import PageSetOnRanges
else:
    PageRange = _lazy_import(globals(), 'PageRange', 'aspose.words_foss.model.saving.pageset.pagerange', 'PageRange')
    PageParity = _lazy_import(globals(), 'PageParity', 'aspose.words_foss.model.saving.pageset.pageparity', 'PageParity')
    PageSetOnPages = _lazy_import(globals(), 'PageSetOnPages', 'aspose.words_foss.model.saving.pageset.pagesetonpages', 'PageSetOnPages')
    PageSetOnRanges = _lazy_import(globals(), 'PageSetOnRanges', 'aspose.words_foss.model.saving.pageset.pagesetonranges', 'PageSetOnRanges')


class PageSet:
    @overload
    def __init__(self, page: int, /) -> None: ...

    @overload
    def __init__(self, *pages: int) -> None: ...

    @overload
    def __init__(self, *ranges: PageRange) -> None: ...

    @overload
    def __init__(self, pages: str, /) -> None: ...

    @overload
    def __init__(self, parity: PageParity, /, *ranges: PageRange) -> None: ...

    def __init__(self, *pages: int | PageRange | str | PageParity) -> None:
        if pages and isinstance(pages[0], PageParity):
            page_set = PageSetOnRanges(pages[0], *pages[1:])
        elif len(pages) == 1 and isinstance(pages[0], str):
            if "-" in pages[0]:
                page_set = PageSetOnRanges(pages[0])
            else:
                page_set = PageSetOnPages(pages[0])
        elif pages and all(isinstance(page, PageRange) for page in pages):
            page_set = PageSetOnRanges(PageParity.Any, *pages)
        else:
            page_set = PageSetOnPages(*pages)
        self.__set: PageSetBase = page_set

    @staticmethod
    def all() -> PageSet:
        return PageSet(PageParity.Any, PageRange(0, 2147483647))

    @property
    def core(self) -> PageSetBase:
        return self.__set

    @staticmethod
    def even() -> PageSet:
        return PageSet(PageParity.Even, PageRange(0, 2147483647))

    def get_enumerator(self) -> Iterator[int]:
        return self.__set.get_enumerator(2147483646)

    def __iter__(self) -> Iterator[int]:
        return iter(self.get_enumerator())

    @staticmethod
    def odd() -> PageSet:
        return PageSet(PageParity.Odd, PageRange(0, 2147483647))

    all = _api.static_property(all)
    even = _api.static_property(even)
    odd = _api.static_property(odd)


from inspect import getattr_static as _static

PageSet.__init__ = _api.keywords(_static(PageSet, '__init__'), False, [['page'], [], [], ['pages'], ['parity']])
