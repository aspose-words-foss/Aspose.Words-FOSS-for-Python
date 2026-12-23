from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.objtointdictionary import ObjToIntDictionary
else:
    ObjToIntDictionary = _lazy_import(globals(), 'ObjToIntDictionary', 'aspose.foundation.collections.auto.objtointdictionary', 'ObjToIntDictionary')


class ReferenceCounter:
    def __init__(self) -> None:
        self.__storage: ObjToIntDictionary[object] = ObjToIntDictionary()

    def __set_count(self, obj: object, number: int) -> None:
        # The written ObjToIntDictionary offers no item assignment, so an
        # existing entry is replaced by remove and add.
        self.__storage.remove(obj)
        self.__storage.add(obj, number)

    def decrement_reference(self, obj: object) -> None:
        number = self.__storage[obj]
        if not ObjToIntDictionary.is_null_substitute(number):
            if number > 0:
                number -= 1
            if number == 0:
                self.__storage.remove(obj)
            else:
                self.__set_count(obj, number)

    def increment_reference(self, obj: object) -> None:
        number = self.__storage[obj]
        if not ObjToIntDictionary.is_null_substitute(number):
            number += 1
            self.__set_count(obj, number)
        else:
            self.__storage.add(obj, 1)

    def is_referenced(self, obj: object) -> bool:
        return self.__storage.contains_key(obj)

    @property
    def referenced_objects(self) -> list[object]:
        return self.__storage.keys

    def reset(self) -> None:
        self.__storage.clear()