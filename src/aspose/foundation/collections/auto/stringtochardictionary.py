from __future__ import annotations

from typing import Iterator, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections import hashcodeproviderpal
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    hashcodeproviderpal = _lazy_import(globals(), 'hashcodeproviderpal', 'aspose.foundation.collections', 'hashcodeproviderpal')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class StringToCharDictionary:
    __invalid_index: int = -1
    __null_substitute: str = "\uffff"

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, dictionary: StringToCharDictionary, /) -> None: ...
    @overload
    def __init__(self, isCaseSensitive: bool, /) -> None: ...
    @overload
    def __init__(self, capacity: int, isCaseSensitive: bool, /) -> None: ...
    @overload
    def __init__(self, dictionary: StringToCharDictionary, isCaseSensitive: bool, /) -> None: ...
    def __init__(self, capacity: int | StringToCharDictionary | bool = ..., isCaseSensitive: bool = ..., /) -> None:
        self.__buckets = None
        self.__hash_codes = None
        self.__next_indexes = None
        self.__keys = None
        self.__values = None
        self.__count = 0
        self.__version = 0
        self.__free_list = self.__invalid_index
        self.__free_count = 0
        self.__ignore_case = False
        self.__key_enumeration = None
        self.__default_key = None
        self.__default_value = "\x00"

        if isinstance(capacity, bool):
            isCaseSensitive = capacity
            capacity = ...

        copy_from = None
        is_copy = False
        if capacity is None or isinstance(capacity, StringToCharDictionary):
            is_copy = True
            copy_from = capacity
            capacity = ...

        if capacity is ...:
            capacity = 0 if copy_from is None else copy_from.count

        argumentutil.check_non_negative(capacity, "capacity")
        if capacity > 0:
            self.initialize(capacity)

        if isCaseSensitive is not ...:
            self.__ignore_case = not isCaseSensitive

        if is_copy:
            argumentutil.check_not_null(copy_from, "dictionary")
            enumerator = copy_from.get_enumerator()
            while enumerator.move_next():
                self.add(enumerator.current_key, enumerator.current_value)

    def add(self, key: str, value: str) -> None:
        self.insert(key, value, True)

    @staticmethod
    def check_key_not_null(key: str) -> None:
        if key is None:
            raise ArgumentNullException("key")

    def clear(self) -> None:
        if self.__count == 0:
            return

        self.clear_buckets(self.__buckets)

        for i in range(self.__count):
            self.__hash_codes[i] = 0
            self.__next_indexes[i] = 0
        for i in range(self.__count):
            self.__keys[i] = None
        for i in range(self.__count):
            self.__values[i] = "\x00"

        self.__free_list = self.__invalid_index
        self.__count = 0
        self.__free_count = 0
        self.__version += 1

    @staticmethod
    def clear_buckets(buckets: list[int]) -> None:
        bucket_count = len(buckets)
        for i in range(bucket_count):
            buckets[i] = StringToCharDictionary.__invalid_index

    def compare_keys(self, key1: str, key2: str) -> bool:
        if self.__ignore_case:
            return stringutil.equals_ordinal_ignore_case(key1, key2)
        return key1 == key2

    @staticmethod
    def compare_values(value1: str, value2: str) -> bool:
        return value1 == value2

    def contains_key(self, key: str) -> bool:
        return self.find_entry(key) >= 0

    def contains_value(self, value: str) -> bool:
        for i in range(self.__count):
            if self.__hash_codes[i] >= 0 and self.compare_values(self.__values[i], value):
                return True
        return False

    @property
    def count(self) -> int:
        return self.__count - self.__free_count

    def find_entry(self, key: str) -> int:
        self.check_key_not_null(key)
        if self.__buckets is not None:
            hash_code = self.get_hash_code(key)
            i = self.__buckets[hash_code % len(self.__buckets)]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and self.compare_keys(self.__keys[i], key):
                    return i
                i = self.__next_indexes[i]
        return self.__invalid_index

    def get_enumerator(self) -> StringToCharDictionary.Enumerator:
        return StringToCharDictionary.Enumerator(self)

    def get_hash_code(self, key: str) -> int:
        hash_code_mask = 0x7FFFFFFF
        if self.__ignore_case:
            return hashcodeproviderpal.get_hash_code_ordinal_ignore_case(key) & hash_code_mask
        return hash(key) & hash_code_mask

    @staticmethod
    def get_null_substitute() -> str:
        return "\uffff"

    def initialize(self, capacity: int) -> None:
        size = mathutil.get_prime_for_hashtable(capacity)

        self.__buckets = [0] * size
        self.clear_buckets(self.__buckets)

        self.__hash_codes = [0] * size
        self.__next_indexes = [0] * size

        self.__keys = []
        for i in range(size):
            self.__keys.append(None)

        self.__values = ["\x00"] * size
        self.__free_list = self.__invalid_index

    def insert(self, key: str, value: str, add: bool) -> None:
        self.check_key_not_null(key)
        if self.__buckets is None:
            self.initialize(0)

        hash_code = self.get_hash_code(key)
        i = self.__buckets[hash_code % len(self.__buckets)]
        while i >= 0:
            if self.__hash_codes[i] == hash_code and self.compare_keys(self.__keys[i], key):
                if add:
                    raise InvalidOperationException(
                        "A value with the specified key has already been added."
                    )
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
    def is_null_substitute(value: str) -> bool:
        return StringToCharDictionary.compare_values(value, StringToCharDictionary.__null_substitute)

    @property
    def keys(self) -> list[str]:
        if self.__key_enumeration is None:
            self.__key_enumeration = StringToCharDictionary.KeyEnumeration(self)
        return self.__key_enumeration

    def remove(self, key: str) -> bool:
        self.check_key_not_null(key)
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
        new_size = mathutil.get_prime_for_hashtable(self.__count * 2)

        new_buckets = [0] * new_size
        self.clear_buckets(new_buckets)

        new_hash_codes = [0] * new_size
        new_hash_codes[0:self.__count] = self.__hash_codes[0:self.__count]

        # Do not copy indexes to next items, since they need to be recalculated anyway.
        new_next_indexes = [0] * new_size

        for i in range(self.__count, new_size):
            self.__keys.append(None)

        new_values = ["\x00"] * new_size
        new_values[0:self.__count] = self.__values[0:self.__count]
        self.__values = new_values

        # Reform linked lists, i.e. recalculate buckets and indexes to next items.
        for i in range(self.__count):
            hash_code = new_hash_codes[i]
            bucket = abs(hash_code) % new_size
            if hash_code < 0:
                bucket = -bucket
            if not 0 <= bucket < new_size:
                raise IndexOutOfRangeException()
            new_next_indexes[i] = new_buckets[bucket]
            new_buckets[bucket] = i

        self.__buckets = new_buckets
        self.__hash_codes = new_hash_codes
        self.__next_indexes = new_next_indexes

    def __getitem__(self, key: str) -> str:
        i = self.find_entry(key)
        return self.__values[i] if i >= 0 else self.__null_substitute

    def __setitem__(self, key: str, value: str) -> None:
        self.insert(key, value, False)

    class Enumerator:
        def __init__(self, dictionary: StringToCharDictionary) -> None:
            self.__dictionary = dictionary
            self.__version = dictionary._StringToCharDictionary__version
            self.__index = StringToCharDictionary._StringToCharDictionary__invalid_index

        @property
        def current_key(self) -> str:
            self.ensure_index()
            return self.__dictionary._StringToCharDictionary__keys[self.__index]

        @property
        def current_value(self) -> str:
            self.ensure_index()
            return self.__dictionary._StringToCharDictionary__values[self.__index]

        def ensure_index(self) -> None:
            if self.__index == StringToCharDictionary._StringToCharDictionary__invalid_index:
                raise InvalidOperationException(
                    "An enumeration should be started before accessing current key or value."
                )

        def ensure_version(self) -> None:
            if self.__version != self.__dictionary._StringToCharDictionary__version:
                raise InvalidOperationException(
                    "The dictionary has been changed, the enumeration can not proceed."
                )

        def move_next(self) -> bool:
            self.ensure_version()

            # The initial value of index is -1.
            self.__index += 1
            while self.__index < self.__dictionary._StringToCharDictionary__count:
                if self.__dictionary._StringToCharDictionary__hash_codes[self.__index] >= 0:
                    return True
                self.__index += 1

            self.__index = StringToCharDictionary._StringToCharDictionary__invalid_index
            return False

        def reset(self) -> None:
            self.ensure_version()
            self.__index = StringToCharDictionary._StringToCharDictionary__invalid_index

    class KeyEnumeration:
        def __init__(self, dictionary: StringToCharDictionary) -> None:
            self.__dictionary = dictionary

        def get_enumerator(self) -> Iterator[str]:
            return StringToCharDictionary.KeyEnumeration.KeyEnumerator(self.__dictionary)

        def __iter__(self):
            return iter(self.get_enumerator())

        class KeyEnumerator:
            def __init__(self, dictionary: StringToCharDictionary) -> None:
                self.__enumerator = dictionary.get_enumerator()

            @property
            def current(self) -> str | object:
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
