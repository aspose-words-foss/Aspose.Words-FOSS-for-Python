from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.bidirectionalmaps import bidirectionalmaputil
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
else:
    bidirectionalmaputil = _lazy_import(globals(), 'bidirectionalmaputil', 'aspose.foundation.collections.bidirectionalmaps', 'bidirectionalmaputil')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')


class StringToIntBidirectionalMap:
    __null_substitute: int = -2147483648

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, isCaseSensitive: bool, /) -> None: ...
    def __init__(self, isCaseSensitive: bool = ..., /) -> None:
        if isCaseSensitive is ...:
            isCaseSensitive = True
        self.__first_dictionary: StringToIntDictionary = StringToIntDictionary(isCaseSensitive)
        self.__second_dictionary: IntToObjDictionary[str] = IntToObjDictionary()

    @overload
    def add_entry(self, stringValue: str, int32Value: int, /) -> None: ...
    @overload
    def add_entry(self, int32Value: int, stringValue: str, /) -> None: ...
    def add_entry(self, stringValue: str | int, int32Value: int | str, /) -> None:
        if isinstance(int32Value, int):
            string_value, int32_value = stringValue, int32Value
        else:
            string_value, int32_value = int32Value, stringValue
        self.__first_dictionary.add(string_value, int32_value)
        self.__second_dictionary.add(int32_value, string_value)

    def contains_value(self, value: int) -> bool:
        return self.__first_dictionary.contains_value(value)

    @property
    def count(self) -> int:
        return self.__first_dictionary.count

    @overload
    def get_value(self, key: str, /) -> int: ...
    @overload
    def get_value(self, key: str, defaultValue: int, /) -> int: ...
    @overload
    def get_value(self, key: int, /) -> str: ...
    @overload
    def get_value(self, key: int, defaultValue: str, /) -> str: ...
    def get_value(self, key: str | int, defaultValue: int | str = ..., /) -> int | str:
        if key is None or isinstance(key, str):
            if defaultValue is ...:
                defaultValue = self.__null_substitute
            value = self.try_get_value(key)
            return bidirectionalmaputil.validate_value(value, defaultValue)
        if defaultValue is ...:
            defaultValue = None
        value = self.try_get_value(key)
        return bidirectionalmaputil.validate_value(value, defaultValue)

    @staticmethod
    def is_null_substitute(value: int) -> bool:
        return value == StringToIntBidirectionalMap.__null_substitute

    @overload
    def try_get_value(self, key: str, /) -> int: ...
    @overload
    def try_get_value(self, key: int, /) -> str: ...
    def try_get_value(self, key: str | int, /) -> int | str:
        if key is None or isinstance(key, str):
            if key is None:
                return self.__null_substitute
            value = self.__first_dictionary[key]
            return self.__null_substitute if StringToIntDictionary.is_null_substitute(value) else value
        if self.is_null_substitute(key):
            return None
        if self.__second_dictionary.contains_key(key):
            return self.__second_dictionary[key]
        return None