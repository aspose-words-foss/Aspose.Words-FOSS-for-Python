from __future__ import annotations
from typing import Generic, TypeVar, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')

TValue = TypeVar("TValue")


class StringToObjBidirectionalMap(Generic[TValue]):
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, isCaseSensitive: bool, /) -> None: ...

    def __init__(self, isCaseSensitive: bool = ..., /) -> None:
        if isCaseSensitive is ...:
            isCaseSensitive = True
        self.__key_to_value_dictionary: StringToObjDictionary[TValue] = StringToObjDictionary(isCaseSensitive)
        self.__value_to_key_dictionary: dict[TValue, str] = {}

    def add_entry(self, key: str, value: TValue) -> None:
        self.__key_to_value_dictionary.add(key, value)
        if value is None:
            raise ArgumentNullException("key")
        if value in self.__value_to_key_dictionary:
            raise ArgumentException("An item with the same key has already been added. Key: " + str(value))
        self.__value_to_key_dictionary[value] = key

    @overload
    def get_key(self, value: TValue, /) -> str: ...

    @overload
    def get_key(self, value: TValue, defaultKey: str, /) -> str: ...

    def get_key(self, value: TValue, defaultKey: str = ..., /) -> str:
        found, key = self.try_get_key(value)
        if found:
            return key
        if defaultKey is ...:
            raise InvalidOperationException("A key for the specified value is missed.")
        if defaultKey is None:
            raise InvalidOperationException(
                "A key for the specified value is missed and the default key value is not provided.")
        return defaultKey

    @overload
    def get_value(self, key: str, /) -> TValue: ...

    @overload
    def get_value(self, key: str, defaultValue: TValue, /) -> TValue: ...

    def get_value(self, key: str, defaultValue: TValue = ..., /) -> TValue:
        found, value = self.try_get_value(key)
        if found:
            return value
        if defaultValue is ...:
            raise InvalidOperationException("A value for the specified key is missed.")
        if defaultValue is None:
            raise InvalidOperationException(
                "A value for the specified key is missed and the default value is not provided.")
        return defaultValue

    def try_get_key(self, value: TValue) -> tuple[bool, str]:
        key = None
        if value is not None:
            key = dictionaryextension.get_value_or_null(self.__value_to_key_dictionary, value)
        return (key is not None, key)

    def try_get_value(self, key: str) -> tuple[bool, TValue]:
        if key is not None and self.__key_to_value_dictionary.contains_key(key):
            return (True, self.__key_to_value_dictionary[key])
        return (False, None)