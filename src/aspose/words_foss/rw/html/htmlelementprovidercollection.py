from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class HtmlElementProviderCollection:
    def __init__(self) -> None:
        self.__list: list[IHtmlElementProvider] = []

    def add(self, item: IHtmlElementProvider) -> int:
        self.__list.append(item)
        return len(self.__list) - 1

    @property
    def count(self) -> int:
        return len(self.__list)

    def get_enumerator(self) -> Iterator[IHtmlElementProvider]:
        return iter(self.__list)

    def __iter__(self) -> Iterator[IHtmlElementProvider]:
        return iter(self.get_enumerator())

    def insert(self, index: int, item: IHtmlElementProvider) -> None:
        if not 0 <= index <= len(self.__list):
            raise ArgumentOutOfRangeException()
        self.__list.insert(index, item)

    def to_array(self) -> list[IHtmlElementProvider]:
        return list(self.__list)

    def __getitem__(self, index: int) -> IHtmlElementProvider:
        if not 0 <= index < len(self.__list):
            raise ArgumentOutOfRangeException()
        return self.__list[index]