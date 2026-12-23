from __future__ import annotations
from typing import Iterator, overload

from aspose.foundation.collections.generic.isetgeneric import ISetGeneric
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
else:
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')


class CaseInsensitiveHashSet(ISetGeneric):
    __null_key: str = "{62C5CE33-64E0-4EEC-9E16-1CA57A484BD2}"

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, *items: str) -> None: ...
    def __init__(self, capacity: int | list[str] = ..., /) -> None:
        if capacity is ...:
            self.__dictionary: StringToObjDictionary[str] = StringToObjDictionary(False)
        elif isinstance(capacity, int):
            self.__dictionary = StringToObjDictionary(capacity, False)
        else:
            items = capacity
            self.__dictionary = StringToObjDictionary(len(items), False)
            for item in items:
                self.add(item)

    def add(self, item: str) -> bool:
        key = CaseInsensitiveHashSet.get_dictionary_key(item)
        if self.__dictionary.contains_key(key):
            return False

        # Value of a dictionary is used to make possible to iterate over the dictionary
        # returning null (not NullKey string) where appropriate.
        self.__dictionary.add(key, item)
        return True

    def clear(self) -> None:
        self.__dictionary.clear()

    def contains(self, item: str) -> bool:
        return self.__dictionary.contains_key(CaseInsensitiveHashSet.get_dictionary_key(item))

    @property
    def count(self) -> int:
        return self.__dictionary.count

    @staticmethod
    def get_dictionary_key(item: object) -> str:
        return item if item is not None else CaseInsensitiveHashSet.__null_key

    def get_enumerator(self) -> Iterator[str]:
        return iter(self.__dictionary.values)

    def __iter__(self) -> Iterator[str]:
        return iter(self.get_enumerator())

    def remove(self, item: str) -> bool:
        return self.__dictionary.remove(CaseInsensitiveHashSet.get_dictionary_key(item))