from __future__ import annotations

from typing import overload


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections import hashcodeproviderpal
    from aspose.foundation.base import mathutil
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    hashcodeproviderpal = _lazy_import(globals(), 'hashcodeproviderpal', 'aspose.foundation.collections', 'hashcodeproviderpal')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')


class IntToIntDictionary:
    __null_substitute: int = -2147483648
    __invalid_index: int = -1

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, dictionary: IntToIntDictionary, /) -> None: ...
    def __init__(self, capacity: int | IntToIntDictionary = ..., /) -> None:
        self.__buckets = None
        self.__hash_codes = None
        self.__next_indexes = None
        self.__keys = None
        self.__values = None
        self.__count = 0
        self.__version = 0
        self.__free_list = 0
        self.__free_count = 0
        self.__default_key = 0
        self.__default_value = 0

        if capacity is ...:
            capacity = 0
        if capacity is None or isinstance(capacity, IntToIntDictionary):
            dictionary = capacity
            size = dictionary.count if dictionary is not None else 0
            argumentutil.check_non_negative(size, "capacity")
            if size > 0:
                self.initialize(size)
            argumentutil.check_not_null(dictionary, "dictionary")
            enumerator = dictionary.get_enumerator()
            while enumerator.move_next():
                self.add(enumerator.current_key, enumerator.current_value)
            return
        argumentutil.check_non_negative(capacity, "capacity")
        if capacity > 0:
            self.initialize(capacity)

    def add(self, key: int, value: int) -> None:
        self.insert(key, value, True)

    def clear(self) -> None:
        if self.__count == 0:
            return

        self.clear_buckets(self.__buckets)

        n = self.__count
        self.__hash_codes[0:n] = [0] * n
        self.__next_indexes[0:n] = [0] * n
        self.__keys[0:n] = [0] * n
        self.__values[0:n] = [0] * n
        self.__free_list = self.__invalid_index
        self.__count = 0
        self.__free_count = 0
        self.__version += 1

    @staticmethod
    def clear_buckets(buckets: list[int]) -> None:
        bucket_count = len(buckets)
        for i in range(bucket_count):
            buckets[i] = IntToIntDictionary.__invalid_index

    @staticmethod
    def compare_keys(key1: int, key2: int) -> bool:
        return key1 == key2

    @staticmethod
    def compare_values(value1: int, value2: int) -> bool:
        return value1 == value2

    def contains_key(self, key: int) -> bool:
        return self.find_entry(key) >= 0

    def contains_value(self, value: int) -> bool:
        for i in range(self.__count):
            if self.__hash_codes[i] >= 0 and IntToIntDictionary.compare_values(self.__values[i], value):
                return True
        return False

    @property
    def count(self) -> int:
        return self.__count - self.__free_count

    def find_entry(self, key: int) -> int:
        if self.__buckets is not None:
            hash_code = IntToIntDictionary.get_hash_code(key)
            i = self.__buckets[hash_code % len(self.__buckets)]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and IntToIntDictionary.compare_keys(self.__keys[i], key):
                    return i
                i = self.__next_indexes[i]

        return self.__invalid_index

    def get_enumerator(self) -> IntToIntDictionary.Enumerator:
        return IntToIntDictionary.Enumerator(self)

    @staticmethod
    def get_hash_code(key: int) -> int:
        hash_code_mask = 0x7FFFFFFF  # This strips a sign bit.
        return hashcodeproviderpal.get_hash_code(key) & hash_code_mask

    def get_key(self, value: int) -> int:
        enumerator = self.get_enumerator()
        while enumerator.move_next():
            if enumerator.current_value == value:
                return enumerator.current_key

        return IntToIntDictionary.get_null_substitute()

    @staticmethod
    def get_null_substitute() -> int:
        return -2147483648

    def initialize(self, capacity: int) -> None:
        # Obtain the initial size.
        size = mathutil.get_prime_for_hashtable(capacity)

        # Initialize buckets.
        self.__buckets = [self.__invalid_index] * size

        # Initialize entry data arrays.
        self.__hash_codes = [0] * size
        self.__next_indexes = [0] * size

        self.__keys = [0] * size

        self.__values = [0] * size
        self.__free_list = self.__invalid_index

    def insert(self, key: int, value: int, add: bool) -> None:
        if self.__buckets is None:
            self.initialize(0)

        # Try to find and replace an existing value with the specified key.
        hash_code = IntToIntDictionary.get_hash_code(key)
        i = self.__buckets[hash_code % len(self.__buckets)]
        while i >= 0:
            if self.__hash_codes[i] == hash_code and IntToIntDictionary.compare_keys(self.__keys[i], key):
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
    def is_null_substitute(value: int) -> bool:
        return IntToIntDictionary.compare_values(value, IntToIntDictionary.__null_substitute)

    def remove(self, key: int) -> bool:
        if self.__buckets is not None:
            hash_code = IntToIntDictionary.get_hash_code(key)
            bucket = hash_code % len(self.__buckets)
            last = self.__invalid_index

            i = self.__buckets[bucket]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and IntToIntDictionary.compare_keys(self.__keys[i], key):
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
        IntToIntDictionary.clear_buckets(new_buckets)

        new_hash_codes = [0] * new_size
        new_hash_codes[0:self.__count] = self.__hash_codes[0:self.__count]

        # Do not copy indexes to next items, since they need to be recalculated anyway.
        new_next_indexes = [0] * new_size

        new_keys = [0] * new_size
        new_keys[0:self.__count] = self.__keys[0:self.__count]
        self.__keys = new_keys

        new_values = [0] * new_size
        new_values[0:self.__count] = self.__values[0:self.__count]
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

    def __getitem__(self, key: int) -> int:
        i = self.find_entry(key)
        return self.__values[i] if i >= 0 else IntToIntDictionary.__null_substitute

    def __setitem__(self, key: int, value: int) -> None:
        self.insert(key, value, False)

    class Enumerator:
        def __init__(self, dictionary: IntToIntDictionary) -> None:
            self.__dictionary = dictionary
            self.__version = dictionary._IntToIntDictionary__version
            self.__index = IntToIntDictionary._IntToIntDictionary__invalid_index

        @property
        def current_key(self) -> int:
            self.ensure_index()
            d = self.__dictionary
            return d._IntToIntDictionary__keys[self.__index]

        @property
        def current_value(self) -> int:
            self.ensure_index()
            d = self.__dictionary
            return d._IntToIntDictionary__values[self.__index]

        def ensure_index(self) -> None:
            if self.__index == IntToIntDictionary._IntToIntDictionary__invalid_index:
                raise InvalidOperationException(
                    "An enumeration should be started before accessing current key or value."
                )

        def ensure_version(self) -> None:
            if self.__version != self.__dictionary._IntToIntDictionary__version:
                raise InvalidOperationException(
                    "The dictionary has been changed, the enumeration can not proceed."
                )

        def move_next(self) -> bool:
            self.ensure_version()

            # The initial value of index is -1.
            d = self.__dictionary
            self.__index += 1
            while self.__index < d._IntToIntDictionary__count:
                if d._IntToIntDictionary__hash_codes[self.__index] >= 0:
                    return True
                self.__index += 1

            self.__index = IntToIntDictionary._IntToIntDictionary__invalid_index
            return False

        def reset(self) -> None:
            self.ensure_version()
            self.__index = IntToIntDictionary._IntToIntDictionary__invalid_index