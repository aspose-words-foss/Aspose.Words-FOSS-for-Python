from __future__ import annotations

from typing import Generic, Iterator, TypeVar, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections.generic import stringlistenumerator
    from dotnet.collections import KeyValuePair
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringlistenumerator = _lazy_import(globals(), 'stringlistenumerator', 'aspose.foundation.collections.generic', 'stringlistenumerator')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')

TValue = TypeVar("TValue")
T = TypeVar("T")


def _check_key(key: object) -> None:
    # A C# Dictionary throws ArgumentNullException for a null key.
    argumentutil.check_not_null(key, "key")


def _check_index(items: list, index: int) -> None:
    # A C# List throws ArgumentOutOfRangeException outside 0..Count-1, negative indices included.
    if not 0 <= index < len(items):
        raise ArgumentOutOfRangeException(
            "index", "Index was out of range. Must be non-negative and less than the size of the collection.")


def _index_of(items: list, value: object) -> int:
    for i, item in enumerate(items):
        if item == value:
            return i
    return -1


def _last_index_of(items: list, value: object) -> int:
    for i in range(len(items) - 1, -1, -1):
        if items[i] == value:
            return i
    return -1


def _compare_ordinal(a: str | None, b: str | None) -> int:
    # string.Compare(a, b, StringComparison.Ordinal): compares UTF-16 code units, null first.
    if a is None or b is None:
        return (a is not None) - (b is not None)
    x = a.encode("utf-16-be", "surrogatepass")
    y = b.encode("utf-16-be", "surrogatepass")
    return (x > y) - (x < y)


class StringListGeneric(Generic[TValue]):

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, keys: list[str], values: list[TValue], /) -> None: ...
    @overload
    def __init__(self, other: StringListGeneric[TValue], /) -> None: ...
    def __init__(self, keys: list[str] | StringListGeneric[TValue] = ..., values: list[TValue] = ..., /) -> None:
        self.__string_list: list[str] = []
        self.__values_list: list[TValue] = []
        self.__cache: dict[str, TValue] = {}
        if keys is ...:
            return
        if values is ...:
            # The copy constructor: other arrives as keys.
            argumentutil.check_not_null(keys, "other")
            for key, value in zip(keys.__string_list, keys.__values_list):
                self.__string_list.append(key)
                self.__values_list.append(value)
                _check_key(key)
                self.__cache[key] = value
            return
        argumentutil.check_not_null(keys, "keys")
        argumentutil.check_not_null(values, "values")
        if len(keys) != len(values):
            raise ArgumentException("Keys length does not equal to values length.")
        for key, value in zip(keys, values):
            self.__string_list.append(key)
            self.__values_list.append(value)
            _check_key(key)
            self.__cache[key] = value

    def __iter__(self):
        return iter(self.get_enumerator())

    @property
    def count(self) -> int:
        return len(self.__string_list)

    @property
    def is_valid_cache(self) -> bool:
        return len(self.__cache) == len(self.__string_list)

    def add(self, key: str, value: TValue) -> None:
        self.__string_list.append(key)
        self.__values_list.append(value)
        _check_key(key)
        self.__cache[key] = value

    def contains_key(self, key: str) -> bool:
        if self.is_valid_cache:
            _check_key(key)
            return key in self.__cache
        return _index_of(self.__string_list, key) != -1

    def get_by_index(self, index: int) -> TValue:
        _check_index(self.__values_list, index)
        return self.__values_list[index]

    def get_enumerator(self) -> Iterator[KeyValuePair[str, TValue]]:
        return stringlistenumerator.StringListEnumerator(self)

    def get_key(self, index: int) -> str:
        _check_index(self.__string_list, index)
        return self.__string_list[index]

    def get_value_safe(self, key: str, defaultValue: TValue) -> TValue:
        _check_key(key)
        if key in self.__cache:
            return self.__cache[key]
        # The cache is valid and the value is not found: return the default value.
        if self.is_valid_cache:
            return defaultValue
        # The cache is invalid: look in the unsorted list.
        index = _last_index_of(self.__string_list, key)
        if index == -1:
            return defaultValue
        return self.__values_list[index]

    def index_of_key(self, key: str) -> int:
        return _index_of(self.__string_list, key)

    def remove(self, key: str) -> None:
        # Fast check: all keys are unique and the key is absent.
        if self.is_valid_cache:
            _check_key(key)
            if key not in self.__cache:
                return
        index = _last_index_of(self.__string_list, key)
        if index == -1:
            return
        del self.__string_list[index]
        del self.__values_list[index]
        _check_key(key)
        self.__cache.pop(key, None)

    def remove_at(self, index: int) -> None:
        key = self.get_key(index)
        del self.__string_list[index]
        del self.__values_list[index]
        _check_key(key)
        self.__cache.pop(key, None)

    def sort(self) -> StringListGeneric[TValue]:
        for i in range(len(self.__string_list) - 1):
            for j in range(i + 1, len(self.__string_list)):
                if _compare_ordinal(self.__string_list[i], self.__string_list[j]) > 0:
                    self.swap(self.__string_list, i, j)
                    self.swap(self.__values_list, i, j)
        return self

    @staticmethod
    def swap(list: list[T], indexA: int, indexB: int) -> None:
        tmp = list[indexA]
        list[indexA] = list[indexB]
        list[indexB] = tmp

    def __getitem__(self, key: str) -> object:
        return self.get_value_safe(key, None)

    def __setitem__(self, key: str, value: object) -> None:
        index = -1
        if self.is_valid_cache:
            _check_key(key)
            if key in self.__cache:
                index = _last_index_of(self.__string_list, key)
        else:
            index = _last_index_of(self.__string_list, key)
        if index == -1:
            self.__string_list.append(key)
            self.__values_list.append(value)
        else:
            self.__values_list[index] = value
        _check_key(key)
        self.__cache[key] = value