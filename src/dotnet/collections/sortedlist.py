from __future__ import annotations

import operator
from typing import Generic, Iterator, TypeVar

from dotnet.collections._text import text
from dotnet.collections.icomparer import IComparer
from dotnet.collections import _fast_sorted
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.collections.keyvaluepair import KeyValuePair
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import KeyNotFoundException
    from dotnet.exceptions import NotSupportedException
    from dotnet.globalization import CultureInfo
else:
    KeyValuePair = _lazy_import(globals(), 'KeyValuePair', 'dotnet.collections.keyvaluepair', 'KeyValuePair')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    KeyNotFoundException = _lazy_import(globals(), 'KeyNotFoundException', 'dotnet.exceptions', 'KeyNotFoundException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')

TKey = TypeVar("TKey")
TValue = TypeVar("TValue")

_COMPARER_FAILED = "Failed to compare two elements in the array."
_NOT_COMPARABLE = "At least one object must implement IComparable."
_MODIFIED = "Collection was modified after the enumerator was instantiated."
_INDEX = "Index was out of range. Must be non-negative and less than the size of the collection."
_KEY_SET = "Mutating a key collection derived from a dictionary is not allowed."
_NESTED_WRITE = ("This operation is not supported on SortedList nested types because they require modifying the "
                 "original SortedList.")


class _DefaultComparer(IComparer):

    def compare(self, x, y) -> int:
        if isinstance(x, str) and isinstance(y, str):
            return CultureInfo.current_culture.compare_info.compare(x, y)
        compare_to = getattr(x, "compare_to", None)
        if callable(compare_to):
            return compare_to(y)
        try:
            if x < y:
                return -1
            if x > y:
                return 1
        except TypeError:
            raise ArgumentException(_NOT_COMPARABLE) from None
        if x == y:
            return 0
        if x != x:
            return 0 if y != y else -1
        return 1


_DEFAULT = _DefaultComparer()


class _View:

    __slots__ = ("_list",)

    def __init__(self, owner: SortedList) -> None:
        self._list = owner

    def _items(self) -> list:
        raise NotImplementedError

    def __getitem__(self, index: int):
        items = self._items()
        index = operator.index(index)
        if not 0 <= index < len(items):
            raise ArgumentOutOfRangeException("index", index, _INDEX)
        return items[index]

    def __len__(self) -> int:
        return len(self._items())

    @property
    def count(self) -> int:
        return len(self._items())

    def __iter__(self) -> Iterator:
        owner = self._list
        version, index = owner._version, 0
        while True:
            if version != owner._version:
                raise InvalidOperationException(_MODIFIED)
            items = self._items()
            if index >= len(items):
                return
            yield items[index]
            index += 1


class _KeyList(_View, Generic[TKey]):

    __slots__ = ()

    def _items(self) -> list:
        return self._list._keys

    def __setitem__(self, index: int, value: TKey) -> None:
        raise NotSupportedException(_KEY_SET)


class _ValueList(_View, Generic[TValue]):

    __slots__ = ()

    def _items(self) -> list:
        return self._list._values

    def __setitem__(self, index: int, value: TValue) -> None:
        raise NotSupportedException(_NESTED_WRITE)


class SortedList(Generic[TKey, TValue]):

    def __new__(cls, *args, **kwargs) -> SortedList[TKey, TValue]:
        self = super().__new__(cls)
        self._keys = []
        self._values = []
        self._comparer = _DEFAULT
        self._version = 0
        self._key_list = _KeyList(self)
        self._value_list = _ValueList(self)
        return self

    def __init__(self, comparer: IComparer[TKey] | None = None) -> None:
        if comparer is not None:
            self._comparer = comparer

    def _search(self, key: TKey) -> int:
        i = _fast_sorted.search(self, key)
        if i is not None:
            return i
        return self._search_port(key)

    def _search_port(self, key: TKey) -> int:
        keys, compare = self._keys, self._comparer.compare
        lo, hi = 0, len(keys) - 1
        try:
            while lo <= hi:
                i = lo + ((hi - lo) >> 1)
                order = compare(keys[i], key)
                if order == 0:
                    return i
                if order < 0:
                    lo = i + 1
                else:
                    hi = i - 1
        except Exception as e:
            raise InvalidOperationException(_COMPARER_FAILED, e)
        return ~lo

    def _index_of_key(self, key: TKey) -> int:
        if key is None:
            raise ArgumentNullException("key")
        i = self._search(key)
        return i if i >= 0 else -1

    def _insert(self, index: int, key: TKey, value: TValue) -> None:
        self._keys.insert(index, key)
        self._values.insert(index, value)
        self._version += 1

    def add(self, key: TKey, value: TValue) -> None:
        if key is None:
            raise ArgumentNullException("key")
        i = self._search(key)
        if i >= 0:
            raise ArgumentException(f"An item with the same key has already been added. Key: {text(key)}", "key")
        self._insert(~i, key, value)

    def contains_key(self, key: TKey) -> bool:
        return self._index_of_key(key) >= 0

    def index_of_key(self, key: TKey) -> int:
        return self._index_of_key(key)

    def remove(self, key: TKey) -> bool:
        i = self._index_of_key(key)
        if i < 0:
            return False
        del self._keys[i]
        del self._values[i]
        self._version += 1
        return True

    @property
    def count(self) -> int:
        return len(self._keys)

    @property
    def keys(self) -> _KeyList[TKey]:
        return self._key_list

    @property
    def values(self) -> _ValueList[TValue]:
        return self._value_list

    def __getitem__(self, key: TKey) -> TValue:
        i = self._index_of_key(key)
        if i < 0:
            raise KeyNotFoundException(f"The given key '{text(key)}' was not present in the dictionary.")
        return self._values[i]

    def __setitem__(self, key: TKey, value: TValue) -> None:
        if key is None:
            raise ArgumentNullException("key")
        i = self._search(key)
        if i >= 0:
            self._values[i] = value
            self._version += 1
        else:
            self._insert(~i, key, value)

    def __contains__(self, key: TKey) -> bool:
        return self.contains_key(key)

    def __len__(self) -> int:
        return len(self._keys)

    def __iter__(self) -> Iterator[KeyValuePair[TKey, TValue]]:
        version, index = self._version, 0
        while True:
            if version != self._version:
                raise InvalidOperationException(_MODIFIED)
            if index >= len(self._keys):
                return
            yield KeyValuePair(self._keys[index], self._values[index])
            index += 1
