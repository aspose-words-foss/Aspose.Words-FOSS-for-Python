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


class GuidToIntDictionary:
    __null_substitute: int
    __invalid_index: int = -1

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, dictionary: GuidToIntDictionary, /) -> None: ...
    def __init__(self, capacity: int | GuidToIntDictionary = ..., /) -> None:
        self.__buckets: list[int] | None = None
        self.__hash_codes: list[int] | None = None
        self.__next_indexes: list[int] | None = None
        self.__keys: list[str] | None = None
        self.__values: list[int] | None = None
        self.__count: int = 0
        self.__version: int = 0
        self.__free_list: int = 0
        self.__free_count: int = 0
        self.__default_key: str = "00000000-0000-0000-0000-000000000000"
        self.__default_value: int = 0

        # The copy form runs the int constructor on the count first, then copies.
        is_copy = False
        copy_from: GuidToIntDictionary | None = None
        if capacity is ...:
            capacity = 0
        elif capacity is None or isinstance(capacity, GuidToIntDictionary):
            is_copy = True
            copy_from = capacity
            capacity = copy_from.count if copy_from is not None else 0

        argumentutil.check_non_negative(capacity, "capacity")
        if capacity > 0:
            self.initialize(capacity)

        if is_copy:
            argumentutil.check_not_null(copy_from, "dictionary")
            enumerator = copy_from.get_enumerator()
            while enumerator.move_next():
                self.add(enumerator.current_key, enumerator.current_value)

    def add(self, key: str, value: int) -> None:
        self.insert(key, value, True)

    def clear(self) -> None:
        if self.__count == 0:
            return

        GuidToIntDictionary.clear_buckets(self.__buckets)

        # Set default values for entry data arrays.
        count = self.__count
        self.__hash_codes[0:count] = [0] * count
        self.__next_indexes[0:count] = [0] * count
        self.__keys[0:count] = [self.__default_key] * count

        self.__values[0:count] = [0] * count
        self.__free_list = GuidToIntDictionary.__invalid_index
        self.__count = 0
        self.__free_count = 0
        self.__version += 1

    @staticmethod
    def clear_buckets(buckets: list[int]) -> None:
        bucket_count = len(buckets)
        for i in range(bucket_count):
            buckets[i] = GuidToIntDictionary.__invalid_index

    @staticmethod
    def compare_keys(key1: str, key2: str) -> bool:
        return key1 == key2

    @staticmethod
    def compare_values(value1: int, value2: int) -> bool:
        return value1 == value2

    def contains_key(self, key: str) -> bool:
        return self.find_entry(key) >= 0

    def contains_value(self, value: int) -> bool:
        for i in range(self.__count):
            if self.__hash_codes[i] >= 0 and GuidToIntDictionary.compare_values(self.__values[i], value):
                return True

        return False

    @property
    def count(self) -> int:
        return self.__count - self.__free_count

    def find_entry(self, key: str) -> int:
        if self.__buckets is not None:
            hash_code = GuidToIntDictionary.get_hash_code(key)
            i = self.__buckets[hash_code % len(self.__buckets)]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and GuidToIntDictionary.compare_keys(self.__keys[i], key):
                    return i

                i = self.__next_indexes[i]

        return GuidToIntDictionary.__invalid_index

    def get_enumerator(self) -> GuidToIntDictionary.Enumerator:
        return GuidToIntDictionary.Enumerator(self)

    @staticmethod
    def get_hash_code(key: str) -> int:
        hash_code_mask = 0x7FFFFFFF  # This strips a sign bit.
        return hashcodeproviderpal.get_hash_code(key) & hash_code_mask

    @staticmethod
    def get_null_substitute() -> int:
        return -2147483648

    def initialize(self, capacity: int) -> None:
        # Obtain the initial size.
        size = mathutil.get_prime_for_hashtable(capacity)

        # Initialize buckets.
        self.__buckets = [0] * size
        GuidToIntDictionary.clear_buckets(self.__buckets)

        # Initialize entry data arrays.
        self.__hash_codes = [0] * size
        self.__next_indexes = [0] * size

        self.__keys = [self.__default_key] * size

        self.__values = [0] * size
        self.__free_list = GuidToIntDictionary.__invalid_index

    def insert(self, key: str, value: int, add: bool) -> None:
        if self.__buckets is None:
            self.initialize(0)

        # Try to find and replace an existing value with the specified key.
        hash_code = GuidToIntDictionary.get_hash_code(key)
        i = self.__buckets[hash_code % len(self.__buckets)]
        while i >= 0:
            if self.__hash_codes[i] == hash_code and GuidToIntDictionary.compare_keys(self.__keys[i], key):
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
        return GuidToIntDictionary.compare_values(value, GuidToIntDictionary.__null_substitute)

    def remove(self, key: str) -> bool:
        if self.__buckets is not None:
            hash_code = GuidToIntDictionary.get_hash_code(key)
            bucket = hash_code % len(self.__buckets)
            last = GuidToIntDictionary.__invalid_index

            i = self.__buckets[bucket]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and GuidToIntDictionary.compare_keys(self.__keys[i], key):
                    if last < 0:
                        self.__buckets[bucket] = self.__next_indexes[i]
                    else:
                        self.__next_indexes[last] = self.__next_indexes[i]

                    self.__hash_codes[i] = GuidToIntDictionary.__invalid_index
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
        count = self.__count
        new_size = mathutil.get_prime_for_hashtable(count * 2)

        new_buckets = [0] * new_size
        GuidToIntDictionary.clear_buckets(new_buckets)

        new_hash_codes = [0] * new_size
        new_hash_codes[0:count] = self.__hash_codes[0:count]

        # Do not copy indexes to next items, since they need to be recalculated anyway.
        new_next_indexes = [0] * new_size

        new_keys = [self.__default_key] * new_size
        new_keys[0:count] = self.__keys[0:count]
        self.__keys = new_keys

        new_values = [0] * new_size
        new_values[0:count] = self.__values[0:count]
        self.__values = new_values

        # Reform linked lists, i.e. recalculate buckets and indexes to next items.
        for i in range(count):
            bucket = new_hash_codes[i] % new_size
            new_next_indexes[i] = new_buckets[bucket]
            new_buckets[bucket] = i

        # Assign new values.
        self.__buckets = new_buckets
        self.__hash_codes = new_hash_codes
        self.__next_indexes = new_next_indexes

    def __getitem__(self, key: str) -> int:
        i = self.find_entry(key)
        return self.__values[i] if i >= 0 else GuidToIntDictionary.__null_substitute

    def __setitem__(self, key: str, value: int) -> None:
        self.insert(key, value, False)

    @classmethod
    def _static_init(cls) -> None:
        cls.__null_substitute = cls.get_null_substitute()

    class Enumerator:
        def __init__(self, dictionary: GuidToIntDictionary) -> None:
            self.__dictionary: GuidToIntDictionary = dictionary
            self.__version: int = dictionary._GuidToIntDictionary__version
            self.__index: int = GuidToIntDictionary._GuidToIntDictionary__invalid_index

        @property
        def current_key(self) -> str:
            self.ensure_index()
            return self.__dictionary._GuidToIntDictionary__keys[self.__index]

        @property
        def current_value(self) -> int:
            self.ensure_index()
            return self.__dictionary._GuidToIntDictionary__values[self.__index]

        def ensure_index(self) -> None:
            if self.__index == GuidToIntDictionary._GuidToIntDictionary__invalid_index:
                raise InvalidOperationException(
                    "An enumeration should be started before accessing current key or value.")

        def ensure_version(self) -> None:
            if self.__version != self.__dictionary._GuidToIntDictionary__version:
                raise InvalidOperationException(
                    "The dictionary has been changed, the enumeration can not proceed.")

        def move_next(self) -> bool:
            self.ensure_version()

            # The initial value of index is -1.
            self.__index += 1
            while self.__index < self.__dictionary._GuidToIntDictionary__count:
                if self.__dictionary._GuidToIntDictionary__hash_codes[self.__index] >= 0:
                    return True

                self.__index += 1

            self.__index = GuidToIntDictionary._GuidToIntDictionary__invalid_index
            return False

        def reset(self) -> None:
            self.ensure_version()
            self.__index = GuidToIntDictionary._GuidToIntDictionary__invalid_index


GuidToIntDictionary._static_init()