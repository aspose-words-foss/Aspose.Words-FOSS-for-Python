from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.bidirectionalmaps import bidirectionalmaputil
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
else:
    bidirectionalmaputil = _lazy_import(globals(), 'bidirectionalmaputil', 'aspose.foundation.collections.bidirectionalmaps', 'bidirectionalmaputil')
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')


class IntToIntBidirectionalMap:
    def __init__(self) -> None:
        self.__direct_map: IntToIntDictionary = IntToIntDictionary()
        self.__indirect_map: IntToIntDictionary = IntToIntDictionary()

    def add_entry(self, value1: int, value2: int) -> None:
        self.__direct_map.add(value1, value2)
        self.__indirect_map.add(value2, value1)

    @staticmethod
    def get_value(map: IntToIntDictionary, key: int, defaultValue: int) -> int:
        value = IntToIntBidirectionalMap.try_get_value(map, key)
        return bidirectionalmaputil.validate_value(value, defaultValue)

    @overload
    def get_value_direct(self, key: int, /) -> int: ...
    @overload
    def get_value_direct(self, key: int, defaultValue: int, /) -> int: ...
    def get_value_direct(self, key: int, defaultValue: int = ..., /) -> int:
        if defaultValue is ...:
            defaultValue = -2147483648
        return IntToIntBidirectionalMap.get_value(self.__direct_map, key, defaultValue)

    @overload
    def get_value_indirect(self, key: int, /) -> int: ...
    @overload
    def get_value_indirect(self, key: int, defaultValue: int, /) -> int: ...
    def get_value_indirect(self, key: int, defaultValue: int = ..., /) -> int:
        if defaultValue is ...:
            defaultValue = -2147483648
        return IntToIntBidirectionalMap.get_value(self.__indirect_map, key, defaultValue)

    @staticmethod
    def try_get_value(map: IntToIntDictionary, key: int) -> int:
        if key == -2147483648:
            return -2147483648
        value = map[key]
        return -2147483648 if IntToIntDictionary.is_null_substitute(value) else value

    def try_get_value_direct(self, key: int) -> int:
        return IntToIntBidirectionalMap.try_get_value(self.__direct_map, key)

    def try_get_value_indirect(self, key: int) -> int:
        return IntToIntBidirectionalMap.try_get_value(self.__indirect_map, key)

    def __getitem__(self, key: int) -> int:
        return self.try_get_value_direct(key)

    def __setitem__(self, key: int, value: int) -> None:
        self.__direct_map[key] = value
        self.__indirect_map[value] = key