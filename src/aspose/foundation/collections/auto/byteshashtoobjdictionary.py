from __future__ import annotations

from typing import Generic, Iterator, TypeVar, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.collections.auto.byteshash import BytesHash
    from dotnet.exceptions import InvalidOperationException
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    BytesHash = _lazy_import(globals(), 'BytesHash', 'aspose.foundation.collections.auto.byteshash', 'BytesHash')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

TValue = TypeVar("TValue")


class BytesHashToObjDictionary(Generic[TValue]):
    __invalid_index: int = -1

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, dictionary: BytesHashToObjDictionary[TValue], /) -> None: ...
    def __init__(self, capacity: int | BytesHashToObjDictionary[TValue] = ..., /) -> None:
        self.__buckets: list[int] = None
        self.__hash_codes: list[int] = None
        self.__next_indexes: list[int] = None
        self.__keys: list[BytesHash] = None
        self.__values: list[TValue] = None
        self.__count: int = 0
        self.__version: int = 0
        self.__free_list: int = 0
        self.__free_count: int = 0
        self.__value_enumeration: BytesHashToObjDictionary.ValueEnumeration = None
        self.__default_key: BytesHash = None
        self.__default_value: TValue = None

        source = None
        from_dictionary = False
        if capacity is ...:
            capacity = 0
        elif isinstance(capacity, BytesHashToObjDictionary):
            from_dictionary = True
            source = capacity
            capacity = source.count if source is not None else 0

        argumentutil.check_non_negative(capacity, "capacity")
        if capacity > 0:
            self.initialize(capacity)

        if from_dictionary:
            argumentutil.check_not_null(source, "dictionary")
            enumerator = source.get_enumerator()
            while enumerator.move_next():
                self.add(enumerator.current_key, enumerator.current_value)

    def add(self, key: BytesHash, value: TValue) -> None:
        self.insert(key, value, True)

    def clear(self) -> None:
        if self.__count == 0:
            return

        self.clear_buckets(self.__buckets)

        # Set default values for entry data arrays.
        for i in range(self.__count):
            self.__hash_codes[i] = 0
        for i in range(self.__count):
            self.__next_indexes[i] = 0
        for i in range(self.__count):
            self.__keys[i] = None

        for i in range(self.__count):
            self.__values[i] = None
        self.__free_list = self.__invalid_index
        self.__count = 0
        self.__free_count = 0
        self.__version += 1

    @staticmethod
    def clear_buckets(buckets: list[int]) -> None:
        bucket_count = len(buckets)
        for i in range(bucket_count):
            buckets[i] = BytesHashToObjDictionary._BytesHashToObjDictionary__invalid_index

    @staticmethod
    def compare_keys(key1: BytesHash, key2: BytesHash) -> bool:
        return BytesHash.op_equality(key1, key2)

    @staticmethod
    def compare_values(value1: TValue, value2: TValue) -> bool:
        if value1 is None:
            return value2 is None
        return value1 == value2

    def contains_key(self, key: BytesHash) -> bool:
        return self.find_entry(key) >= 0

    def contains_value(self, value: TValue) -> bool:
        for i in range(self.__count):
            if self.__hash_codes[i] >= 0 and self.compare_values(self.__values[i], value):
                return True
        return False

    @property
    def count(self) -> int:
        return self.__count - self.__free_count

    def find_entry(self, key: BytesHash) -> int:
        if self.__buckets is not None:
            hash_code = self.get_hash_code(key)
            i = self.__buckets[hash_code % len(self.__buckets)]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and self.compare_keys(self.__keys[i], key):
                    return i
                i = self.__next_indexes[i]

        return self.__invalid_index

    def get_enumerator(self) -> BytesHashToObjDictionary.Enumerator:
        return BytesHashToObjDictionary.Enumerator(self)

    @staticmethod
    def get_hash_code(key: BytesHash) -> int:
        hash_code_mask = 0x7FFFFFFF  # This strips a sign bit.
        return key.get_hash_code() & hash_code_mask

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

        self.__values = [None] * size
        self.__free_list = self.__invalid_index

    def insert(self, key: BytesHash, value: TValue, add: bool) -> None:
        if self.__buckets is None:
            self.initialize(0)

        # Try to find and replace an existing value with the specified key.
        hash_code = self.get_hash_code(key)
        i = self.__buckets[hash_code % len(self.__buckets)]
        while i >= 0:
            if self.__hash_codes[i] == hash_code and self.compare_keys(self.__keys[i], key):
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
    def is_null_substitute(value: TValue) -> bool:
        return value is None

    def remove(self, key: BytesHash) -> bool:
        if self.__buckets is not None:
            hash_code = self.get_hash_code(key)
            bucket = hash_code % len(self.__buckets)
            last = self.__invalid_index

            i = self.__buckets[bucket]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and self.compare_keys(self.__keys[i], key):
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

        new_buckets = [self.__invalid_index] * new_size

        new_hash_codes = [0] * new_size
        for i in range(self.__count):
            new_hash_codes[i] = self.__hash_codes[i]

        # Do not copy indexes to next items, since they need to be recalculated anyway.
        new_next_indexes = [0] * new_size

        new_keys = [None] * new_size
        for i in range(self.__count):
            new_keys[i] = self.__keys[i]
        self.__keys = new_keys

        for _ in range(self.__count, new_size):
            self.__values.append(None)

        # Reform linked lists, i.e. recalculate buckets and indexes to next items.
        for i in range(self.__count):
            bucket = new_hash_codes[i] % new_size
            new_next_indexes[i] = new_buckets[bucket]
            new_buckets[bucket] = i

        # Assign new values.
        self.__buckets = new_buckets
        self.__hash_codes = new_hash_codes
        self.__next_indexes = new_next_indexes

    @property
    def values(self) -> list[TValue]:
        if self.__value_enumeration is None:
            self.__value_enumeration = BytesHashToObjDictionary.ValueEnumeration(self)

        return self.__value_enumeration

    def __getitem__(self, key: BytesHash) -> TValue:
        i = self.find_entry(key)
        return self.__values[i] if i >= 0 else None

    def __setitem__(self, key: BytesHash, value: TValue) -> None:
        self.insert(key, value, False)

    class Enumerator:
        def __init__(self, dictionary: BytesHashToObjDictionary[TValue]) -> None:
            self.__dictionary: BytesHashToObjDictionary[TValue] = dictionary
            self.__version: int = dictionary._BytesHashToObjDictionary__version
            self.__index: int = BytesHashToObjDictionary._BytesHashToObjDictionary__invalid_index

        @property
        def current_key(self) -> BytesHash:
            self.ensure_index()
            return self.__dictionary._BytesHashToObjDictionary__keys[self.__index]

        @property
        def current_value(self) -> TValue:
            self.ensure_index()
            return self.__dictionary._BytesHashToObjDictionary__values[self.__index]

        def ensure_index(self) -> None:
            if self.__index == BytesHashToObjDictionary._BytesHashToObjDictionary__invalid_index:
                raise InvalidOperationException(
                    "An enumeration should be started before accessing current key or value."
                )

        def ensure_version(self) -> None:
            if self.__version != self.__dictionary._BytesHashToObjDictionary__version:
                raise InvalidOperationException(
                    "The dictionary has been changed, the enumeration can not proceed."
                )

        def move_next(self) -> bool:
            self.ensure_version()

            # The initial value of index is -1.
            self.__index += 1
            while self.__index < self.__dictionary._BytesHashToObjDictionary__count:
                if self.__dictionary._BytesHashToObjDictionary__hash_codes[self.__index] >= 0:
                    return True
                self.__index += 1

            self.__index = BytesHashToObjDictionary._BytesHashToObjDictionary__invalid_index
            return False

        def reset(self) -> None:
            self.ensure_version()
            self.__index = BytesHashToObjDictionary._BytesHashToObjDictionary__invalid_index

    class ValueEnumeration:
        def __init__(self, dictionary: BytesHashToObjDictionary[TValue]) -> None:
            self.__dictionary: BytesHashToObjDictionary[TValue] = dictionary

        def __iter__(self):
            return iter(self.get_enumerator())

        def get_enumerator(self) -> Iterator[TValue]:
            return BytesHashToObjDictionary.ValueEnumeration.ValueEnumerator(self.__dictionary)

        class ValueEnumerator:
            def __init__(self, dictionary: BytesHashToObjDictionary[TValue]) -> None:
                self.__enumerator: BytesHashToObjDictionary.Enumerator = dictionary.get_enumerator()

            def __iter__(self):
                return self

            def __next__(self) -> TValue:
                if self.move_next():
                    return self.current
                raise StopIteration

            @property
            def current(self) -> TValue | object:
                return self.__enumerator.current_value

            def dispose(self) -> None:
                pass  # Do nothing.

            def move_next(self) -> bool:
                return self.__enumerator.move_next()

            def reset(self) -> None:
                self.__enumerator.reset()

            def __enter__(self):
                return self

            def __exit__(self, *exc):
                self.dispose()


BytesHashToObjDictionary._static_init = None
