from __future__ import annotations

from typing import Iterator, overload

from aspose.foundation.base.argumentutil import check_not_null
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.argumentutil import check_non_negative
    from aspose.foundation.collections.hashcodeproviderpal import get_hash_code_ordinal_ignore_case
    from aspose.foundation.base.mathutil import get_prime_for_hashtable
    from aspose.foundation.base.stringutil import equals_ordinal_ignore_case
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
else:
    check_non_negative = _lazy_import(globals(), 'check_non_negative', 'aspose.foundation.base.argumentutil', 'check_non_negative')
    get_hash_code_ordinal_ignore_case = _lazy_import(globals(), 'get_hash_code_ordinal_ignore_case', 'aspose.foundation.collections.hashcodeproviderpal', 'get_hash_code_ordinal_ignore_case')
    get_prime_for_hashtable = _lazy_import(globals(), 'get_prime_for_hashtable', 'aspose.foundation.base.mathutil', 'get_prime_for_hashtable')
    equals_ordinal_ignore_case = _lazy_import(globals(), 'equals_ordinal_ignore_case', 'aspose.foundation.base.stringutil', 'equals_ordinal_ignore_case')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


def _cs_mod(a: int, b: int) -> int:
    # C# % takes the sign of the dividend.
    r = abs(a) % abs(b)
    return -r if a < 0 else r


class StringToStringDictionary:
    __invalid_index = -1

    class Enumerator:
        def __init__(self, dictionary: StringToStringDictionary) -> None:
            self.__dictionary = dictionary
            self.__version = dictionary._StringToStringDictionary__version
            self.__index = StringToStringDictionary._StringToStringDictionary__invalid_index

        @property
        def current_key(self) -> str:
            self.ensure_index()
            return self.__dictionary._StringToStringDictionary__keys[self.__index]

        @property
        def current_value(self) -> str:
            self.ensure_index()
            return self.__dictionary._StringToStringDictionary__values[self.__index]

        def ensure_index(self) -> None:
            if self.__index == StringToStringDictionary._StringToStringDictionary__invalid_index:
                raise InvalidOperationException(
                    "An enumeration should be started before accessing current key or value."
                )

        def ensure_version(self) -> None:
            if self.__version != self.__dictionary._StringToStringDictionary__version:
                raise InvalidOperationException(
                    "The dictionary has been changed, the enumeration can not proceed."
                )

        def move_next(self) -> bool:
            self.ensure_version()
            dictionary = self.__dictionary
            self.__index += 1
            while self.__index < dictionary._StringToStringDictionary__count:
                if dictionary._StringToStringDictionary__hash_codes[self.__index] >= 0:
                    return True
                self.__index += 1
            self.__index = StringToStringDictionary._StringToStringDictionary__invalid_index
            return False

        def reset(self) -> None:
            self.ensure_version()
            self.__index = StringToStringDictionary._StringToStringDictionary__invalid_index

    class KeyEnumeration:
        def __init__(self, dictionary: StringToStringDictionary) -> None:
            self.__dictionary = dictionary

        def get_enumerator(self) -> Iterator[str]:
            return StringToStringDictionary.KeyEnumeration.KeyEnumerator(self.__dictionary)

        def __iter__(self):
            return iter(self.get_enumerator())

        class KeyEnumerator:
            def __init__(self, dictionary: StringToStringDictionary) -> None:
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

    class ValueEnumeration:
        def __init__(self, dictionary: StringToStringDictionary) -> None:
            self.__dictionary = dictionary

        def get_enumerator(self) -> Iterator[str]:
            return StringToStringDictionary.ValueEnumeration.ValueEnumerator(self.__dictionary)

        def __iter__(self):
            return iter(self.get_enumerator())

        class ValueEnumerator:
            def __init__(self, dictionary: StringToStringDictionary) -> None:
                self.__enumerator = dictionary.get_enumerator()

            @property
            def current(self) -> str | object:
                return self.__enumerator.current_value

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
    def __init__(self, dictionary: StringToStringDictionary, /) -> None: ...
    @overload
    def __init__(self, isCaseSensitive: bool, /) -> None: ...
    @overload
    def __init__(self, capacity: int, isCaseSensitive: bool, /) -> None: ...
    @overload
    def __init__(self, dictionary: StringToStringDictionary, isCaseSensitive: bool, /) -> None: ...
    def __init__(self, capacity: int | StringToStringDictionary | bool = ..., isCaseSensitive: bool = ..., /) -> None:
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
        self.__value_enumeration = None
        self.__default_key = None
        self.__default_value = None

        if capacity is None or isinstance(capacity, StringToStringDictionary):
            # Dictionary constructors: this(count[, isCaseSensitive]) then copy.
            case_sensitive = True
            if isCaseSensitive is not ...:
                case_sensitive = isCaseSensitive
            self.__ignore_case = not case_sensitive
            size = capacity.count if capacity is not None else 0
            if size > 0:
                self.initialize(size)
            check_not_null(capacity, "dictionary")
            enumerator = capacity.get_enumerator()
            while enumerator.move_next():
                self.add(enumerator.current_key, enumerator.current_value)
            return

        case_sensitive = True
        if isinstance(capacity, bool):
            case_sensitive = capacity
        else:
            size = 0 if capacity is ... else capacity
            check_non_negative(size, "capacity")
            if size > 0:
                self.initialize(size)
            if isCaseSensitive is not ...:
                case_sensitive = isCaseSensitive
        self.__ignore_case = not case_sensitive

    def add(self, key: str, value: str) -> None:
        self.insert(key, value, True)

    @staticmethod
    def check_key_not_null(key: str) -> None:
        # Do not use ArgumentUtil.CheckNotNull(), as the key could be of Nullable<T> type in the future,
        # so do not introduce an unneeded boxing.
        if key is None:
            raise ArgumentNullException("key")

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
            buckets[i] = StringToStringDictionary._StringToStringDictionary__invalid_index

    def compare_keys(self, key1: str, key2: str) -> bool:
        # If character case is not ignored, fall to an ordinal, case-sensitive comparison.
        if self.__ignore_case:
            return equals_ordinal_ignore_case(key1, key2)
        # A key can not be null for nullable types. Do not ensure this, simply compare.
        return key1 == key2

    @staticmethod
    def compare_values(value1: str, value2: str) -> bool:
        if value1 is None:
            return value2 is None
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
            i = self.__buckets[_cs_mod(hash_code, len(self.__buckets))]
            while i >= 0:
                if self.__hash_codes[i] == hash_code and self.compare_keys(self.__keys[i], key):
                    return i
                i = self.__next_indexes[i]
        return self.__invalid_index

    def get_enumerator(self) -> StringToStringDictionary.Enumerator:
        return StringToStringDictionary.Enumerator(self)

    def get_hash_code(self, key: str) -> int:
        hash_code_mask = 0x7FFFFFFF  # This strips a sign bit.
        # If character case is not ignored, fall to an ordinal, case-sensitive hash.
        if self.__ignore_case:
            return get_hash_code_ordinal_ignore_case(key) & hash_code_mask
        return hash(key) & hash_code_mask

    def initialize(self, capacity: int) -> None:
        # Obtain the initial size.
        size = get_prime_for_hashtable(capacity)

        # Initialize buckets.
        self.__buckets = [self.__invalid_index] * size
        self.clear_buckets(self.__buckets)

        # Initialize entry data arrays.
        self.__hash_codes = [0] * size
        self.__next_indexes = [0] * size

        self.__keys = [None] * size
        self.__values = [None] * size
        self.__free_list = self.__invalid_index

    def insert(self, key: str, value: str, add: bool) -> None:
        self.check_key_not_null(key)
        if self.__buckets is None:
            self.initialize(0)

        # Try to find and replace an existing value with the specified key.
        hash_code = self.get_hash_code(key)
        i = self.__buckets[_cs_mod(hash_code, len(self.__buckets))]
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

        # Use a free slot (to store the value) if any. Otherwise, resize and use a new slot.
        if self.__free_count > 0:
            index = self.__free_list
            self.__free_list = self.__next_indexes[index]
            self.__free_count -= 1
        else:
            if self.__count == len(self.__hash_codes):
                self.resize()
            index = self.__count
            self.__count += 1

        bucket = _cs_mod(hash_code, len(self.__buckets))
        self.__hash_codes[index] = hash_code
        self.__next_indexes[index] = self.__buckets[bucket]
        self.__keys[index] = key
        self.__values[index] = value
        self.__buckets[bucket] = index
        self.__version += 1

    @staticmethod
    def is_null_substitute(value: str) -> bool:
        return value is None

    @property
    def keys(self) -> list[str]:
        if self.__key_enumeration is None:
            self.__key_enumeration = StringToStringDictionary.KeyEnumeration(self)
        return self.__key_enumeration

    def remove(self, key: str) -> bool:
        self.check_key_not_null(key)
        if self.__buckets is not None:
            hash_code = self.get_hash_code(key)
            bucket = _cs_mod(hash_code, len(self.__buckets))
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
        new_size = get_prime_for_hashtable(self.__count * 2)

        new_buckets = [self.__invalid_index] * new_size
        self.clear_buckets(new_buckets)

        new_hash_codes = [0] * new_size
        for i in range(self.__count):
            new_hash_codes[i] = self.__hash_codes[i]

        # Do not copy indexes to next items, since they need to be recalculated anyway.
        new_next_indexes = [0] * new_size

        for _ in range(self.__count, new_size):
            self.__keys.append(None)

        for _ in range(self.__count, new_size):
            self.__values.append(None)

        # Reform linked lists, i.e. recalculate buckets and indexes to next items.
        for i in range(self.__count):
            bucket = _cs_mod(new_hash_codes[i], new_size)
            new_next_indexes[i] = new_buckets[bucket]
            new_buckets[bucket] = i

        # Assign new values.
        self.__buckets = new_buckets
        self.__hash_codes = new_hash_codes
        self.__next_indexes = new_next_indexes

    @property
    def values(self) -> list[str]:
        if self.__value_enumeration is None:
            self.__value_enumeration = StringToStringDictionary.ValueEnumeration(self)
        return self.__value_enumeration

    def __getitem__(self, key: str) -> str:
        i = self.find_entry(key)
        return self.__values[i] if i >= 0 else None

    def __setitem__(self, key: str, value: str) -> None:
        self.insert(key, value, False)


StringToStringDictionary._static_init = None
