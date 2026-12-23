from __future__ import annotations

from typing import Generic, TypeVar, overload
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

T = TypeVar("T")


class SortedIntegerListGeneric(Generic[T]):
    __default_capacity: int = 16

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, initialCapacity: int, /) -> None: ...
    @overload
    def __init__(self, sortedIntegerList: SortedIntegerListGeneric[T], /) -> None: ...
    def __init__(self, initialCapacity: int | SortedIntegerListGeneric[T] = ..., /) -> None:
        # default(T) is None: an unknown T has no other default in Python.
        self.__default_value: T = None
        self.__size: int = 0
        if initialCapacity is ...:
            self.__keys: list[int] = [0] * self.__default_capacity
            self.__values: list[object] = [None] * self.__default_capacity
        elif isinstance(initialCapacity, SortedIntegerListGeneric):
            self.__keys = list(initialCapacity.__keys)
            self.__values = list(initialCapacity.__values)
            self.__size = initialCapacity.count
        else:
            if initialCapacity < 0:
                raise ArgumentOutOfRangeException("initialCapacity")
            self.__keys = [0] * initialCapacity
            self.__values = [None] * initialCapacity

    def add(self, key: int, value: T) -> None:
        i = arrayutil.binary_search(self.__keys, 0, self.__size, key)
        if i >= 0:
            raise ArgumentException("duplicate")
        self.insert(~i, key, value)

    def append(self, key: int, value: T) -> None:
        if self.__size > 0 and key <= self.__keys[self.__size - 1]:
            raise InvalidOperationException("Key value should be greater than max key value in list.")
        self.insert(self.__size, key, value)

    @property
    def capacity(self) -> int:
        return len(self.__keys)

    @capacity.setter
    def capacity(self, value: int) -> None:
        if value != len(self.__keys):
            if value < self.__size:
                raise ArgumentOutOfRangeException("value")
            if value > 0:
                new_keys: list[int] = [0] * value
                new_values: list[object] = [None] * value
                if self.__size > 0:
                    new_keys[0:self.__size] = self.__keys[0:self.__size]
                    new_values[0:self.__size] = self.__values[0:self.__size]
                self.__keys = new_keys
                self.__values = new_values
            else:
                self.__keys = [0] * self.__default_capacity
                self.__values = [None] * self.__default_capacity

    def clear(self) -> None:
        self.__size = 0
        self.__keys = [0] * self.__default_capacity
        self.__values = [None] * self.__default_capacity

    def contains(self, key: int) -> bool:
        return self.index_of_key(key) >= 0

    def contains_key(self, key: int) -> bool:
        # A spec-mandated duplicate of contains().
        return self.index_of_key(key) >= 0

    def contains_value(self, value: T) -> bool:
        return self.index_of_value(value) >= 0

    @property
    def count(self) -> int:
        return self.__size

    def ensure_capacity(self, min: int) -> None:
        new_capacity = self.__default_capacity if len(self.__keys) == 0 else len(self.__keys) * 2
        if new_capacity < min:
            new_capacity = min
        self.capacity = new_capacity

    def get_by_index(self, index: int) -> T:
        if index < 0 or index >= self.__size:
            raise ArgumentOutOfRangeException("index")
        return self.__values[index]

    def get_hash_code(self) -> int:
        hash_code = 0
        for i in range(self.__size):
            hash_code = (hash_code * 397) ^ self.__keys[i]
            hash_code = ((hash_code + 0x80000000) & 0xFFFFFFFF) - 0x80000000
            if self.__values[i] is not None:
                try:
                    value_hash = hash(self.__values[i])
                except TypeError:
                    value_hash = id(self.__values[i])
                hash_code = (hash_code * 397) ^ value_hash
                hash_code = ((hash_code + 0x80000000) & 0xFFFFFFFF) - 0x80000000
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_key(self, index: int) -> int:
        if index < 0 or index >= self.__size:
            raise ArgumentOutOfRangeException("index")
        return self.__keys[index]

    def get_safe(self, key: int, defaultValue: T) -> T:
        index = self.index_of_key(key)
        if index >= 0:
            return self.__values[index]
        return defaultValue

    def index_of_key(self, key: int) -> int:
        ret = arrayutil.binary_search(self.__keys, 0, self.__size, key)
        return ret if ret >= 0 else -1

    def index_of_value(self, value: T) -> int:
        for i in range(self.__size):
            if value == self.__values[i]:
                return i
        return -1

    def insert(self, index: int, key: int, value: T) -> None:
        if self.__size == len(self.__keys):
            self.ensure_capacity(self.__size + 1)
        if index < self.__size:
            self.__keys[index + 1:self.__size + 1] = self.__keys[index:self.__size]
            self.__values[index + 1:self.__size + 1] = self.__values[index:self.__size]
        self.__keys[index] = key
        self.__values[index] = value
        self.__size += 1

    @property
    def keys(self) -> list[int]:
        return self.__keys

    def remove(self, key: int) -> None:
        i = self.index_of_key(key)
        if i >= 0:
            self.remove_at(i)

    def remove_at(self, index: int) -> None:
        if index < 0 or index >= self.__size:
            raise ArgumentOutOfRangeException("index")
        self.__size -= 1
        if index < self.__size:
            self.__keys[index:self.__size] = self.__keys[index + 1:self.__size + 1]
            self.__values[index:self.__size] = self.__values[index + 1:self.__size + 1]
        self.__keys[self.__size] = 0
        self.__values[self.__size] = self.__default_value

    @property
    def values(self) -> list[object]:
        return self.__values

    def __getitem__(self, key: int) -> T:
        # default(T) rather than null, as the C# note on value types requires.
        return self.get_safe(key, self.__default_value)

    def __setitem__(self, key: int, value: T) -> None:
        i = arrayutil.binary_search(self.__keys, 0, self.__size, key)
        if i >= 0:
            self.__values[i] = value
            return
        self.insert(~i, key, value)