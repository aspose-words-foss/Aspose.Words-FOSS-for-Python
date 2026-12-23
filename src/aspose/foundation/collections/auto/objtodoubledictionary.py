from __future__ import annotations

import sys
from typing import Generic, Iterator, TypeVar, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

TKey = TypeVar("TKey")


class ObjToDoubleDictionary(Generic[TKey]):
    # private static readonly double gNullSubstitute = GetNullSubstitute(); (double.MinValue)
    __null_substitute: float = -sys.float_info.max
    # private const int InvalidIndex = -1;
    __invalid_index: int = -1

    class Enumerator:
        def __init__(self, dictionary: ObjToDoubleDictionary[TKey]) -> None:
            self.__dictionary: ObjToDoubleDictionary[TKey] = dictionary
            self.__version: int = dictionary._ObjToDoubleDictionary__version
            self.__index: int = ObjToDoubleDictionary._ObjToDoubleDictionary__invalid_index

        @property
        def current_key(self) -> TKey:
            self.ensure_index()
            return self.__dictionary._ObjToDoubleDictionary__keys[self.__index]

        @property
        def current_value(self) -> float:
            self.ensure_index()
            return self.__dictionary._ObjToDoubleDictionary__values[self.__index]

        def ensure_index(self) -> None:
            if self.__index == ObjToDoubleDictionary._ObjToDoubleDictionary__invalid_index:
                raise InvalidOperationException(
                    "An enumeration should be started before accessing current key or value.")

        def ensure_version(self) -> None:
            if self.__version != self.__dictionary._ObjToDoubleDictionary__version:
                raise InvalidOperationException(
                    "The dictionary has been changed, the enumeration can not proceed.")

        def move_next(self) -> bool:
            self.ensure_version()
            # The initial value of index is -1.
            self.__index += 1
            while self.__index < self.__dictionary._ObjToDoubleDictionary__count:
                if self.__dictionary._ObjToDoubleDictionary__hash_codes[self.__index] >= 0:
                    return True
                self.__index += 1
            self.__index = ObjToDoubleDictionary._ObjToDoubleDictionary__invalid_index
            return False

        def reset(self) -> None:
            self.ensure_version()
            self.__index = ObjToDoubleDictionary._ObjToDoubleDictionary__invalid_index

    class KeyEnumeration:
        def __init__(self, dictionary: ObjToDoubleDictionary[TKey]) -> None:
            self.__dictionary: ObjToDoubleDictionary[TKey] = dictionary

        def get_enumerator(self) -> Iterator[TKey]:
            return ObjToDoubleDictionary.KeyEnumeration.KeyEnumerator(self.__dictionary)

        def __iter__(self) -> Iterator[TKey]:
            return iter(self.get_enumerator())

        class KeyEnumerator:
            def __init__(self, dictionary: ObjToDoubleDictionary[TKey]) -> None:
                self.__enumerator: ObjToDoubleDictionary.Enumerator = dictionary.get_enumerator()

            @property
            def current(self) -> TKey | object:
                return self.__enumerator.current_key

            def dispose(self) -> None:
                # Do nothing.
                pass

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

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, dictionary: ObjToDoubleDictionary[TKey], /) -> None: ...
    def __init__(self, capacity: int | ObjToDoubleDictionary[TKey] = ..., /) -> None:
        self.__buckets: list[int] | None = None
        self.__hash_codes: list[int] | None = None
        self.__next_indexes: list[int] | None = None
        self.__keys: list[TKey] | None = None
        self.__values: list[float] | None = None
        self.__count: int = 0
        self.__version: int = 0
        self.__free_list: int = 0
        self.__free_count: int = 0
        self.__key_enumeration: ObjToDoubleDictionary.KeyEnumeration | None = None
        self.__default_key: TKey | None = None
        self.__default_value: float = 0.0
        if capacity is ...:
            capacity = 0
        if isinstance(capacity, int):
            argumentutil.check_non_negative(capacity, "capacity")
            if capacity > 0:
                self.initialize(capacity)
            return
        # The dictionary constructor is this(dictionary.Count), then copies every entry.
        dictionary = capacity
        size = dictionary.count if dictionary is not None else 0
        argumentutil.check_non_negative(size, "capacity")
        if size > 0:
            self.initialize(size)
        argumentutil.check_not_null(dictionary, "dictionary")
        enumerator = dictionary.get_enumerator()
        while enumerator.move_next():
            self.add(enumerator.current_key, enumerator.current_value)

    def add(self, key: TKey, value: float) -> None:
        self.insert(key, value, True)

    @staticmethod
    def check_key_not_null(key: TKey) -> None:
        # Do not use ArgumentUtil.CheckNotNull(), as the key could be of Nullable<T> type in the future,
        # so do not introduce an unneeded boxing.
        if key is None:
            raise ArgumentNullException("key")

    def clear(self) -> None:
        if self.__count == 0:
            return

        self.clear_buckets(self.__buckets)

        # Set default values for entry data arrays.
        self.__hash_codes[0:self.__count] = [0] * self.__count
        self.__next_indexes[0:self.__count] = [0] * self.__count
        for i in range(self.__count):
            self.__keys[i] = None

        self.__values[0:self.__count] = [0.0] * self.__count
        self.__free_list = self.__invalid_index
        self.__count = 0
        self.__free_count = 0
        self.__version += 1

    @staticmethod
    def clear_buckets(buckets: list[int]) -> None:
        bucket_count = len(buckets)
        for i in range(bucket_count):
            buckets[i] = ObjToDoubleDictionary.__invalid_index

    @staticmethod
    def compare_keys(key1: TKey, key2: TKey) -> bool:
        # A key can not be null for nullable types. Do not ensure this, simply compare.
        return key1 == key2

    @staticmethod
    def compare_values(value1: float, value2: float) -> bool:
        return value1 == value2

    def contains_key(self, key: TKey) -> bool:
        return self.find_entry(key) >= 0

    def contains_value(self, value: float) -> bool:
        for i in range(self.__count):
            if self.__hash_codes[i] >= 0 and ObjToDoubleDictionary.compare_values(self.__values[i], value):
                return True
        return False

    @property
    def count(self) -> int:
        return self.__count - self.__free_count

    def find_entry(self, key: TKey) -> int:
        ObjToDoubleDictionary.check_key_not_null(key)
        if self.__buckets is not None:
            hash_code = ObjToDoubleDictionary.get_hash_code(key)
            i = self.__buckets[hash_code % len(self.__buckets)]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and ObjToDoubleDictionary.compare_keys(self.__keys[i], key):
                    return i
                i = self.__next_indexes[i]
        return self.__invalid_index

    def get_enumerator(self) -> ObjToDoubleDictionary.Enumerator:
        return ObjToDoubleDictionary.Enumerator(self)

    @staticmethod
    def get_hash_code(key: TKey) -> int:
        hash_code_mask = 0x7FFFFFFF  # This strips a sign bit.
        return hash(key) & hash_code_mask

    @staticmethod
    def get_null_substitute() -> float:
        return -sys.float_info.max

    def initialize(self, capacity: int) -> None:
        # Obtain the initial size.
        size = mathutil.get_prime_for_hashtable(capacity)

        # Initialize buckets.
        self.__buckets = [0] * size
        self.clear_buckets(self.__buckets)

        # Initialize entry data arrays.
        self.__hash_codes = [0] * size
        self.__next_indexes = [0] * size

        self.__keys = [None] * size

        self.__values = [0.0] * size
        self.__free_list = self.__invalid_index

    def insert(self, key: TKey, value: float, add: bool) -> None:
        ObjToDoubleDictionary.check_key_not_null(key)
        if self.__buckets is None:
            self.initialize(0)

        # Try to find and replace an existing value with the specified key.
        hash_code = ObjToDoubleDictionary.get_hash_code(key)
        i = self.__buckets[hash_code % len(self.__buckets)]
        while i >= 0:
            if self.__hash_codes[i] == hash_code and ObjToDoubleDictionary.compare_keys(self.__keys[i], key):
                if add:
                    raise InvalidOperationException("A value with the specified key has already been added.")
                self.__values[i] = value
                self.__version += 1
                return
            i = self.__next_indexes[i]

        # Use a free slot (to store the value) if any. Otherwise, resize the dictionary and use a new slot.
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
    def is_null_substitute(value: float) -> bool:
        return ObjToDoubleDictionary.compare_values(value, ObjToDoubleDictionary.__null_substitute)

    @property
    def keys(self) -> list[TKey]:
        if self.__key_enumeration is None:
            self.__key_enumeration = ObjToDoubleDictionary.KeyEnumeration(self)
        return self.__key_enumeration

    def remove(self, key: TKey) -> bool:
        ObjToDoubleDictionary.check_key_not_null(key)
        if self.__buckets is not None:
            hash_code = ObjToDoubleDictionary.get_hash_code(key)
            bucket = hash_code % len(self.__buckets)
            last = self.__invalid_index
            i = self.__buckets[bucket]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and ObjToDoubleDictionary.compare_keys(self.__keys[i], key):
                    if last < 0:
                        self.__buckets[bucket] = self.__next_indexes[i]
                    else:
                        self.__next_indexes[last] = self.__next_indexes[i]

                    self.__hash_codes[i] = self.__invalid_index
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
        # Obtain a new size, allocate resources and move existing data.
        new_size = mathutil.get_prime_for_hashtable(self.__count * 2)

        new_buckets = [0] * new_size
        self.clear_buckets(new_buckets)

        new_hash_codes = [0] * new_size
        for i in range(self.__count):
            new_hash_codes[i] = self.__hash_codes[i]

        # Do not copy indexes to next items, since they need to be recalculated anyway.
        new_next_indexes = [0] * new_size

        for _ in range(self.__count, new_size):
            self.__keys.append(None)

        new_values = [0.0] * new_size
        for i in range(self.__count):
            new_values[i] = self.__values[i]
        self.__values = new_values

        # Reform linked lists, i.e. recalculate buckets and indexes to next items.
        for i in range(self.__count):
            bucket = new_hash_codes[i] % new_size
            new_next_indexes[i] = new_buckets[bucket]
            new_buckets[bucket] = i

        # Assign new values.
        self.__buckets = new_buckets
        self.__hash_codes = new_hash_codes
        self.__next_indexes = new_next_indexes

    def __getitem__(self, key: TKey) -> float:
        i = self.find_entry(key)
        return self.__values[i] if i >= 0 else self.__null_substitute

    def __setitem__(self, key: TKey, value: float) -> None:
        self.insert(key, value, False)