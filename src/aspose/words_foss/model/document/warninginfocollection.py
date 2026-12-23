from __future__ import annotations
from typing import Iterator

from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.document.warninginfo import WarningInfo
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class WarningInfoCollection(IWarningCallback):
    def __init__(self) -> None:
        super().__init__()
        self.__items: list[WarningInfo] = []

    def clear(self) -> None:
        self.__items.clear()

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator[WarningInfo]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[WarningInfo]:
        return iter(self.get_enumerator())

    def warning(self, info: WarningInfo) -> None:
        self.__items.append(info)

    def __getitem__(self, index: int) -> WarningInfo:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException(
                "index",
                "Index was out of range. Must be non-negative and less than the size of the collection.",
            )
        return self.__items[index]