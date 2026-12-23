from __future__ import annotations
from typing import Generic, TypeVar

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.collections import KeyValuePair
else:
    KeyValuePair = _lazy_import(globals(), 'KeyValuePair', 'dotnet.collections', 'KeyValuePair')

TValue = TypeVar("TValue")


class StringListEnumerator(Generic[TValue]):
    def __init__(self, list: "StringListGeneric[TValue]") -> None:
        self.__list: "StringListGeneric[TValue]" = list
        self.__cur_index: int = -1
        self.__cur_item: KeyValuePair[str, TValue] = KeyValuePair(None, None)

    def __iter__(self):
        return self

    def __next__(self):
        if self.move_next():
            return self.current
        raise StopIteration

    @property
    def current(self) -> object | KeyValuePair[str, TValue]:
        return self.__cur_item

    def dispose(self) -> None:
        pass

    def move_next(self) -> bool:
        self.__cur_index += 1
        if self.__cur_index >= self.__list.count:
            return False
        self.__cur_item = KeyValuePair(
            self.__list.get_key(self.__cur_index),
            self.__list.get_by_index(self.__cur_index),
        )
        return True

    def reset(self) -> None:
        self.__cur_index = -1

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
