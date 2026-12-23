from __future__ import annotations

from typing import Generic, Iterator, TypeVar, overload
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections import hashcodeproviderpal
    from aspose.foundation.base import mathutil
    from dotnet.exceptions import InvalidOperationException
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    hashcodeproviderpal = _lazy_import(globals(), 'hashcodeproviderpal', 'aspose.foundation.collections', 'hashcodeproviderpal')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

TValue = TypeVar("TValue")


class CharToObjDictionary(Generic[TValue]):
    __invalid_index: int = -1

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, dictionary: CharToObjDictionary[TValue], /) -> None: ...
    def __init__(self, capacity: int | CharToObjDictionary[TValue] = ..., /) -> None:
        self.__buckets: list[int] = None
        self.__hash_codes: list[int] = None
        self.__next_indexes: list[int] = None
        self.__keys: list[str] = None
        self.__values: list[TValue] = None
        self.__count: int = 0
        self.__version: int = 0
        self.__free_list: int = 0
        self.__free_count: int = 0
        self.__value_enumeration: CharToObjDictionary.ValueEnumeration = None
        self.__default_key: str = "\0"
        self.__default_value: TValue = None

        # The C# this(...) call: a capacity, or the count of the dictionary copied from.
        source = None
        is_copy = capacity is None or isinstance(capacity, CharToObjDictionary)
        if is_copy:
            source = capacity
            capacity = source.count if source is not None else 0
        elif capacity is ...:
            capacity = 0

        argumentutil.check_non_negative(capacity, "capacity")
        if capacity > 0:
            self.initialize(capacity)

        if is_copy:
            argumentutil.check_not_null(source, "dictionary")
            enumerator = source.get_enumerator()
            while enumerator.move_next():
                self.add(enumerator.current_key, enumerator.current_value)

    @staticmethod
    def clear_buckets(buckets: list[int]) -> None:
        for i in range(len(buckets)):
            buckets[i] = CharToObjDictionary._CharToObjDictionary__invalid_index

    @staticmethod
    def compare_keys(key1: str, key2: str) -> bool:
        return key1 == key2

    @staticmethod
    def compare_values(value1: TValue, value2: TValue) -> bool:
        if value1 is None:
            return value2 is None
        return bool(value1 == value2)

    def add(self, key: str, value: TValue) -> None:
        self.insert(key, value, True)

    def clear(self) -> None:
        if self.__count == 0:
            return

        CharToObjDictionary.clear_buckets(self.__buckets)
        self.__hash_codes[0:self.__count] = [0] * self.__count
        self.__next_indexes[0:self.__count] = [0] * self.__count
        self.__keys[0:self.__count] = ["\0"] * self.__count
        for i in range(self.__count):
            self.__values[i] = None
        self.__free_list = CharToObjDictionary._CharToObjDictionary__invalid_index
        self.__count = 0
        self.__free_count = 0
        self.__version += 1

    def contains_key(self, key: str) -> bool:
        return self.find_entry(key) >= 0

    def contains_value(self, value: TValue) -> bool:
        for i in range(self.__count):
            if self.__hash_codes[i] >= 0 and CharToObjDictionary.compare_values(self.__values[i], value):
                return True
        return False

    @property
    def count(self) -> int:
        return self.__count - self.__free_count

    def find_entry(self, key: str) -> int:
        if self.__buckets is not None:
            hash_code = CharToObjDictionary.get_hash_code(key)
            i = self.__buckets[hash_code % len(self.__buckets)]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and CharToObjDictionary.compare_keys(self.__keys[i], key):
                    return i
                i = self.__next_indexes[i]
        return CharToObjDictionary._CharToObjDictionary__invalid_index

    def get_enumerator(self) -> CharToObjDictionary.Enumerator:
        return CharToObjDictionary.Enumerator(self)

    @staticmethod
    def get_hash_code(key: str) -> int:
        hash_code_mask = 0x7FFFFFFF  # This strips a sign bit.
        return hashcodeproviderpal.get_hash_code(key) & hash_code_mask

    def initialize(self, capacity: int) -> None:
        size = mathutil.get_prime_for_hashtable(capacity)
        self.__buckets = [0] * size
        CharToObjDictionary.clear_buckets(self.__buckets)
        self.__hash_codes = [0] * size
        self.__next_indexes = [0] * size
        self.__keys = ["\0"] * size
        self.__values = [None] * size
        self.__free_list = CharToObjDictionary._CharToObjDictionary__invalid_index

    def insert(self, key: str, value: TValue, add: bool) -> None:
        if self.__buckets is None:
            self.initialize(0)

        hash_code = CharToObjDictionary.get_hash_code(key)
        i = self.__buckets[hash_code % len(self.__buckets)]
        while i >= 0:
            if self.__hash_codes[i] == hash_code and CharToObjDictionary.compare_keys(self.__keys[i], key):
                if add:
                    raise InvalidOperationException("A value with the specified key has already been added.")
                self.__values[i] = value
                self.__version += 1
                return
            i = self.__next_indexes[i]

        if self.__free_count > 0:
            index = self.__free_list
            self.__free_list = self.__next_indexes[index]
            self.__free_count -= 1
        else:
            if self.__count == len(self.__hash_codes):
                self.resize()
            index = self.__count
            self.__count += 1

        bucket = hash_code % len(self.__buckets)
        self.__hash_codes[index] = hash_code
        self.__next_indexes[index] = self.__buckets[bucket]
        self.__keys[index] = key
        self.__values[index] = value
        self.__buckets[bucket] = index
        self.__version += 1

    @staticmethod
    def is_null_substitute(value: TValue) -> bool:
        return value is None

    def remove(self, key: str) -> bool:
        if self.__buckets is not None:
            hash_code = CharToObjDictionary.get_hash_code(key)
            bucket = hash_code % len(self.__buckets)
            last = CharToObjDictionary._CharToObjDictionary__invalid_index
            i = self.__buckets[bucket]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and CharToObjDictionary.compare_keys(self.__keys[i], key):
                    if last < 0:
                        self.__buckets[bucket] = self.__next_indexes[i]
                    else:
                        self.__next_indexes[last] = self.__next_indexes[i]
                    self.__hash_codes[i] = CharToObjDictionary._CharToObjDictionary__invalid_index
                    self.__next_indexes[i] = self.__free_list
                    self.__keys[i] = self.__default_key
                    self.__values[i] = self.__default_value
                    self.__free_list = i
                    self.__free_count += 1
                    self.__version += 1
                    return True
                last = i
                i = self.__next_indexes[i]
        return False

    def resize(self) -> None:
        new_size = mathutil.get_prime_for_hashtable(self.__count * 2)

        new_buckets = [0] * new_size
        CharToObjDictionary.clear_buckets(new_buckets)

        new_hash_codes = [0] * new_size
        new_hash_codes[0:self.__count] = self.__hash_codes[0:self.__count]

        # Do not copy indexes to next items, since they need to be recalculated anyway.
        new_next_indexes = [0] * new_size

        new_keys = ["\0"] * new_size
        new_keys[0:self.__count] = self.__keys[0:self.__count]
        self.__keys = new_keys

        self.__values.extend([None] * (new_size - self.__count))

        # Reform linked lists, i.e. recalculate buckets and indexes to next items.
        for i in range(self.__count):
            bucket = new_hash_codes[i] % new_size
            new_next_indexes[i] = new_buckets[bucket]
            new_buckets[bucket] = i

        self.__buckets = new_buckets
        self.__hash_codes = new_hash_codes
        self.__next_indexes = new_next_indexes

    @property
    def values(self) -> list[TValue]:
        if self.__value_enumeration is None:
            self.__value_enumeration = CharToObjDictionary.ValueEnumeration(self)
        return self.__value_enumeration

    def __getitem__(self, key: str) -> TValue:
        i = self.find_entry(key)
        return self.__values[i] if i >= 0 else None

    def __setitem__(self, key: str, value: TValue) -> None:
        self.insert(key, value, False)

    class Enumerator:
        def __init__(self, dictionary: CharToObjDictionary[TValue]) -> None:
            self.__dictionary: CharToObjDictionary[TValue] = dictionary
            self.__version: int = dictionary._CharToObjDictionary__version
            self.__index: int = CharToObjDictionary._CharToObjDictionary__invalid_index

        @property
        def current_key(self) -> str:
            self.ensure_index()
            return self.__dictionary._CharToObjDictionary__keys[self.__index]

        @property
        def current_value(self) -> TValue:
            self.ensure_index()
            return self.__dictionary._CharToObjDictionary__values[self.__index]

        def ensure_index(self) -> None:
            if self.__index == CharToObjDictionary._CharToObjDictionary__invalid_index:
                raise InvalidOperationException(
                    "An enumeration should be started before accessing current key or value.")

        def ensure_version(self) -> None:
            if self.__version != self.__dictionary._CharToObjDictionary__version:
                raise InvalidOperationException(
                    "The dictionary has been changed, the enumeration can not proceed.")

        def move_next(self) -> bool:
            self.ensure_version()
            # The initial value of index is -1.
            self.__index += 1
            while self.__index < self.__dictionary._CharToObjDictionary__count:
                if self.__dictionary._CharToObjDictionary__hash_codes[self.__index] >= 0:
                    return True
                self.__index += 1
            self.__index = CharToObjDictionary._CharToObjDictionary__invalid_index
            return False

        def reset(self) -> None:
            self.ensure_version()
            self.__index = CharToObjDictionary._CharToObjDictionary__invalid_index

    class ValueEnumeration:
        def __init__(self, dictionary: CharToObjDictionary[TValue]) -> None:
            self.__dictionary: CharToObjDictionary[TValue] = dictionary

        def get_enumerator(self) -> Iterator[TValue]:
            return CharToObjDictionary.ValueEnumeration.ValueEnumerator(self.__dictionary)

        def __iter__(self):
            return iter(self.get_enumerator())

        class ValueEnumerator:
            def __init__(self, dictionary: CharToObjDictionary[TValue]) -> None:
                self.__enumerator: CharToObjDictionary.Enumerator = dictionary.get_enumerator()

            @property
            def current(self) -> TValue | object:
                return self.__enumerator.current_value

            def dispose(self) -> None:
                pass  # Do nothing.

            def move_next(self) -> bool:
                return self.__enumerator.move_next()

            def reset(self) -> None:
                self.__enumerator.reset()

            def __iter__(self):
                return self

            def __next__(self):
                if self.move_next():
                    return self.current
                raise StopIteration

            def __enter__(self):
                return self

            def __exit__(self, *exc):
                self.dispose()
