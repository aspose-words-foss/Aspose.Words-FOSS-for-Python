from __future__ import annotations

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


class ObjToIntDictionary(Generic[TKey]):
    __null_substitute: int = -2147483648
    __invalid_index: int = -1

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, dictionary: ObjToIntDictionary[TKey], /) -> None: ...
    def __init__(self, capacity: int | ObjToIntDictionary[TKey] = ..., /) -> None:
        self.__buckets = None
        self.__hash_codes = None
        self.__next_indexes = None
        self.__keys = None
        self.__values = None
        self.__count = 0
        self.__version = 0
        self.__free_list = 0
        self.__free_count = 0
        self.__key_enumeration = None
        self.__default_key = None
        self.__default_value = 0

        if capacity is ...:
            capacity = 0
        if capacity is None:
            argumentutil.check_not_null(None, "dictionary")
        if isinstance(capacity, ObjToIntDictionary):
            dictionary = capacity
            count = dictionary.count
            argumentutil.check_non_negative(count, "capacity")
            if count > 0:
                self.initialize(count)
            argumentutil.check_not_null(dictionary, "dictionary")
            enumerator = dictionary.get_enumerator()
            while enumerator.move_next():
                self.add(enumerator.current_key, enumerator.current_value)
            return
        argumentutil.check_non_negative(capacity, "capacity")
        if capacity > 0:
            self.initialize(capacity)

    def add(self, key: TKey, value: int) -> None:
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

        ObjToIntDictionary.clear_buckets(self.__buckets)

        # Set default values for entry data arrays.
        for i in range(self.__count):
            self.__hash_codes[i] = 0
        for i in range(self.__count):
            self.__next_indexes[i] = 0
        for i in range(self.__count):
            self.__keys[i] = None
        for i in range(self.__count):
            self.__values[i] = 0

        self.__free_list = ObjToIntDictionary.__invalid_index
        self.__count = 0
        self.__free_count = 0
        self.__version += 1

    @staticmethod
    def clear_buckets(buckets: list[int]) -> None:
        bucket_count = len(buckets)
        for i in range(bucket_count):
            buckets[i] = ObjToIntDictionary.__invalid_index

    @staticmethod
    def compare_keys(key1: TKey, key2: TKey) -> bool:
        # A key can not be null for nullable types. Do not ensure this, simply compare.
        return key1 == key2

    @staticmethod
    def compare_values(value1: int, value2: int) -> bool:
        return value1 == value2

    def contains_key(self, key: TKey) -> bool:
        return self.find_entry(key) >= 0

    def contains_value(self, value: int) -> bool:
        for i in range(self.__count):
            if self.__hash_codes[i] >= 0 and ObjToIntDictionary.compare_values(self.__values[i], value):
                return True
        return False

    @property
    def count(self) -> int:
        return self.__count - self.__free_count

    def find_entry(self, key: TKey) -> int:
        ObjToIntDictionary.check_key_not_null(key)
        if self.__buckets is not None:
            hash_code = ObjToIntDictionary.get_hash_code(key)
            i = self.__buckets[hash_code % len(self.__buckets)]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and ObjToIntDictionary.compare_keys(self.__keys[i], key):
                    return i
                i = self.__next_indexes[i]
        return ObjToIntDictionary.__invalid_index

    def get_enumerator(self) -> ObjToIntDictionary.Enumerator:
        return ObjToIntDictionary.Enumerator(self)

    @staticmethod
    def get_hash_code(key: TKey) -> int:
        hash_code_mask = 0x7FFFFFFF  # This strips a sign bit.
        return hash(key) & hash_code_mask

    @staticmethod
    def get_null_substitute() -> int:
        return -2147483648

    def initialize(self, capacity: int) -> None:
        # Obtain the initial size.
        size = mathutil.get_prime_for_hashtable(capacity)

        # Initialize buckets.
        self.__buckets = [ObjToIntDictionary.__invalid_index] * size
        ObjToIntDictionary.clear_buckets(self.__buckets)

        # Initialize entry data arrays.
        self.__hash_codes = [0] * size
        self.__next_indexes = [0] * size

        self.__keys = [None] * size

        self.__values = [0] * size
        self.__free_list = ObjToIntDictionary.__invalid_index

    def insert(self, key: TKey, value: int, add: bool) -> None:
        ObjToIntDictionary.check_key_not_null(key)
        if self.__buckets is None:
            self.initialize(0)

        # Try to find and replace an existing value with the specified key.
        hash_code = ObjToIntDictionary.get_hash_code(key)
        i = self.__buckets[hash_code % len(self.__buckets)]
        while i >= 0:
            if self.__hash_codes[i] == hash_code and ObjToIntDictionary.compare_keys(self.__keys[i], key):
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
        return ObjToIntDictionary.compare_values(value, ObjToIntDictionary.__null_substitute)

    @property
    def keys(self) -> list[TKey]:
        if self.__key_enumeration is None:
            self.__key_enumeration = ObjToIntDictionary.KeyEnumeration(self)
        return self.__key_enumeration

    def remove(self, key: TKey) -> bool:
        ObjToIntDictionary.check_key_not_null(key)
        if self.__buckets is not None:
            hash_code = ObjToIntDictionary.get_hash_code(key)
            bucket = hash_code % len(self.__buckets)
            last = ObjToIntDictionary.__invalid_index

            i = self.__buckets[bucket]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and ObjToIntDictionary.compare_keys(self.__keys[i], key):
                    if last < 0:
                        self.__buckets[bucket] = self.__next_indexes[i]
                    else:
                        self.__next_indexes[last] = self.__next_indexes[i]

                    self.__hash_codes[i] = ObjToIntDictionary.__invalid_index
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

        new_buckets = [ObjToIntDictionary.__invalid_index] * new_size
        ObjToIntDictionary.clear_buckets(new_buckets)

        new_hash_codes = [0] * new_size
        new_hash_codes[0:self.__count] = self.__hash_codes[0:self.__count]

        # Do not copy indexes to next items, since they need to be recalculated anyway.
        new_next_indexes = [0] * new_size

        for i in range(self.__count, new_size):
            self.__keys.append(None)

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

    def __getitem__(self, key: TKey) -> int:
        i = self.find_entry(key)
        return self.__values[i] if i >= 0 else ObjToIntDictionary.__null_substitute

    def __setitem__(self, key: TKey, value: int) -> None:
        self.insert(key, value, False)

    class Enumerator:
        def __init__(self, dictionary: ObjToIntDictionary[TKey]) -> None:
            self.__dictionary = dictionary
            self.__version = dictionary._ObjToIntDictionary__version
            self.__index = ObjToIntDictionary._ObjToIntDictionary__invalid_index

        @property
        def current_key(self) -> TKey:
            self.ensure_index()
            return self.__dictionary._ObjToIntDictionary__keys[self.__index]

        @property
        def current_value(self) -> int:
            self.ensure_index()
            return self.__dictionary._ObjToIntDictionary__values[self.__index]

        def ensure_index(self) -> None:
            if self.__index == ObjToIntDictionary._ObjToIntDictionary__invalid_index:
                raise InvalidOperationException(
                    "An enumeration should be started before accessing current key or value."
                )

        def ensure_version(self) -> None:
            if self.__version != self.__dictionary._ObjToIntDictionary__version:
                raise InvalidOperationException(
                    "The dictionary has been changed, the enumeration can not proceed."
                )

        def move_next(self) -> bool:
            self.ensure_version()

            # The initial value of index is -1.
            self.__index += 1
            while self.__index < self.__dictionary._ObjToIntDictionary__count:
                if self.__dictionary._ObjToIntDictionary__hash_codes[self.__index] >= 0:
                    return True
                self.__index += 1

            self.__index = ObjToIntDictionary._ObjToIntDictionary__invalid_index
            return False

        def reset(self) -> None:
            self.ensure_version()
            self.__index = ObjToIntDictionary._ObjToIntDictionary__invalid_index

    class KeyEnumeration:
        def __init__(self, dictionary: ObjToIntDictionary[TKey]) -> None:
            self.__dictionary = dictionary

        def get_enumerator(self) -> Iterator[TKey]:
            return ObjToIntDictionary.KeyEnumeration.KeyEnumerator(self.__dictionary)

        def __iter__(self):
            return iter(self.get_enumerator())

        class KeyEnumerator:
            def __init__(self, dictionary: ObjToIntDictionary[TKey]) -> None:
                self.__enumerator = dictionary.get_enumerator()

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
