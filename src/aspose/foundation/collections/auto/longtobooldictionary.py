from __future__ import annotations

from typing import overload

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


class LongToBoolDictionary:
    __null_substitute: bool = False  # GetNullSubstitute()
    __invalid_index: int = -1

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, dictionary: LongToBoolDictionary, /) -> None: ...
    def __init__(self, capacity: int | LongToBoolDictionary = ..., /) -> None:
        self.__buckets: list[int] = None
        self.__hash_codes: list[int] = None
        self.__next_indexes: list[int] = None
        self.__keys: list[int] = None
        self.__values: list[bool] = None
        self.__count: int = 0
        self.__version: int = 0
        self.__free_list: int = 0
        self.__free_count: int = 0
        self.__default_key: int = 0
        self.__default_value: bool = False
        if capacity is ...:
            capacity = 0
        if isinstance(capacity, int):
            argumentutil.check_non_negative(capacity, "capacity")
            if capacity > 0:
                self.initialize(capacity)
            return
        dictionary = capacity
        count = dictionary.count if dictionary is not None else 0
        argumentutil.check_non_negative(count, "capacity")
        if count > 0:
            self.initialize(count)
        argumentutil.check_not_null(dictionary, "dictionary")
        enumerator = dictionary.get_enumerator()
        while enumerator.move_next():
            self.add(enumerator.current_key, enumerator.current_value)

    def add(self, key: int, value: bool) -> None:
        self.insert(key, value, True)

    def clear(self) -> None:
        if self.__count == 0:
            return

        self.clear_buckets(self.__buckets)

        # Set default values for entry data arrays.
        self.__hash_codes[0:self.__count] = [0] * self.__count
        self.__next_indexes[0:self.__count] = [0] * self.__count
        self.__keys[0:self.__count] = [0] * self.__count

        self.__values[0:self.__count] = [False] * self.__count
        self.__free_list = self.__invalid_index
        self.__count = 0
        self.__free_count = 0
        self.__version += 1

    @staticmethod
    def clear_buckets(buckets: list[int]) -> None:
        bucket_count = len(buckets)
        for i in range(bucket_count):
            buckets[i] = LongToBoolDictionary.__invalid_index

    @staticmethod
    def compare_keys(key1: int, key2: int) -> bool:
        return key1 == key2

    @staticmethod
    def compare_values(value1: bool, value2: bool) -> bool:
        return value1 == value2

    def contains_key(self, key: int) -> bool:
        return self.find_entry(key) >= 0

    def contains_value(self, value: bool) -> bool:
        for i in range(self.__count):
            if self.__hash_codes[i] >= 0 and self.compare_values(self.__values[i], value):
                return True

        return False

    @property
    def count(self) -> int:
        return self.__count - self.__free_count

    def find_entry(self, key: int) -> int:
        if self.__buckets is not None:
            hash_code = self.get_hash_code(key)
            i = self.__buckets[hash_code % len(self.__buckets)]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and self.compare_keys(self.__keys[i], key):
                    return i
                i = self.__next_indexes[i]

        return self.__invalid_index

    def get_enumerator(self) -> LongToBoolDictionary.Enumerator:
        return LongToBoolDictionary.Enumerator(self)

    @staticmethod
    def get_hash_code(key: int) -> int:
        hash_code_mask = 0x7FFFFFFF  # This strips a sign bit.
        return hashcodeproviderpal.get_hash_code(key) & hash_code_mask

    @staticmethod
    def get_null_substitute() -> bool:
        return False

    def initialize(self, capacity: int) -> None:
        # Obtain the initial size.
        size = mathutil.get_prime_for_hashtable(capacity)

        # Initialize buckets.
        self.__buckets = [0] * size
        self.clear_buckets(self.__buckets)

        # Initialize entry data arrays.
        self.__hash_codes = [0] * size
        self.__next_indexes = [0] * size

        self.__keys = [0] * size

        self.__values = [False] * size
        self.__free_list = self.__invalid_index

    def insert(self, key: int, value: bool, add: bool) -> None:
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
    def is_null_substitute(value: bool) -> bool:
        return LongToBoolDictionary.compare_values(value, LongToBoolDictionary.__null_substitute)

    def remove(self, key: int) -> bool:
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

        new_buckets = [0] * new_size
        self.clear_buckets(new_buckets)

        new_hash_codes = [0] * new_size
        new_hash_codes[0:self.__count] = self.__hash_codes[0:self.__count]

        # Do not copy indexes to next items, since they need to be recalculated anyway.
        new_next_indexes = [0] * new_size

        new_keys = [0] * new_size
        new_keys[0:self.__count] = self.__keys[0:self.__count]
        self.__keys = new_keys

        new_values = [False] * new_size
        new_values[0:self.__count] = self.__values[0:self.__count]
        self.__values = new_values

        # Reform linked lists, i.e. recalculate buckets and indexes to next items.
        # Resize runs only when there are no free slots, so every hash code here is
        # non-negative and % agrees with C#.
        for i in range(self.__count):
            bucket = new_hash_codes[i] % new_size
            new_next_indexes[i] = new_buckets[bucket]
            new_buckets[bucket] = i

        # Assign new values.
        self.__buckets = new_buckets
        self.__hash_codes = new_hash_codes
        self.__next_indexes = new_next_indexes

    def __getitem__(self, key: int) -> bool:
        i = self.find_entry(key)
        return self.__values[i] if i >= 0 else self.__null_substitute

    def __setitem__(self, key: int, value: bool) -> None:
        self.insert(key, value, False)

    class Enumerator:
        def __init__(self, dictionary: LongToBoolDictionary) -> None:
            self.__dictionary: LongToBoolDictionary = dictionary
            self.__version: int = dictionary._LongToBoolDictionary__version
            self.__index: int = LongToBoolDictionary._LongToBoolDictionary__invalid_index

        @property
        def current_key(self) -> int:
            self.ensure_index()
            return self.__dictionary._LongToBoolDictionary__keys[self.__index]

        @property
        def current_value(self) -> bool:
            self.ensure_index()
            return self.__dictionary._LongToBoolDictionary__values[self.__index]

        def ensure_index(self) -> None:
            if self.__index == LongToBoolDictionary._LongToBoolDictionary__invalid_index:
                raise InvalidOperationException(
                    "An enumeration should be started before accessing current key or value.")

        def ensure_version(self) -> None:
            if self.__version != self.__dictionary._LongToBoolDictionary__version:
                raise InvalidOperationException(
                    "The dictionary has been changed, the enumeration can not proceed.")

        def move_next(self) -> bool:
            self.ensure_version()

            # The initial value of index is -1.
            dictionary = self.__dictionary
            self.__index += 1
            while self.__index < dictionary._LongToBoolDictionary__count:
                if dictionary._LongToBoolDictionary__hash_codes[self.__index] >= 0:
                    return True
                self.__index += 1

            self.__index = LongToBoolDictionary._LongToBoolDictionary__invalid_index
            return False

        def reset(self) -> None:
            self.ensure_version()
            self.__index = LongToBoolDictionary._LongToBoolDictionary__invalid_index