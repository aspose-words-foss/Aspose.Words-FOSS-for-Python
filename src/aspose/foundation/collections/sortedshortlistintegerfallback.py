from __future__ import annotations

from typing import overload


from bisect import bisect_left as _bisect_left
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.foundation.base import arrayutil
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')


class SortedShortListIntegerFallback:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, initialCapacity: int, /) -> None: ...
    def __init__(self, initialCapacity: int = ..., /) -> None:
        self.__short_keys: list[int] | None = None
        self.__keys: list[int] | None = None
        self.__values: list[object] | None = None
        self.__size: int = 0
        if initialCapacity is ...:
            return
        if initialCapacity < 0:
            raise ArgumentOutOfRangeException("initialCapacity")
        self.__short_keys = [0] * initialCapacity
        self.__values = [None] * initialCapacity

    def add(self, key: int, value: object) -> None:
        self.init()
        if self.__keys is not None:
            self.add_int(key, value)
        elif key > 32767:
            self.switch_to_int_keys()
            self.add_int(key, value)
        else:
            # (short)key
            self.add_short(((key + 32768) & 0xFFFF) - 32768, value)

    def add_int(self, key: int, value: object) -> None:
        self.init()
        i = arrayutil.binary_search(self.__keys, 0, self.__size, key)
        if i >= 0:
            raise ArgumentException("duplicate")
        self.insert_int(~i, key, value)

    def add_short(self, key: int, value: object) -> None:
        self.init()
        i = arrayutil.binary_search(self.__short_keys, 0, self.__size, key)
        if i >= 0:
            raise ArgumentException("duplicate")
        self.insert_short(~i, key, value)

    @property
    def capacity(self) -> int:
        if self.__values is None:
            return 0
        if self.__keys is not None:
            return len(self.__keys)
        return len(self.__short_keys)

    @capacity.setter
    def capacity(self, value: int) -> None:
        self.init()
        if self.__keys is not None:
            self.set_capacity_int(value)
        else:
            self.set_capacity_short(value)

    def clear(self) -> None:
        self.__size = 0
        self.__keys = None
        self.__short_keys = None
        self.__values = None

    def contains(self, key: int) -> bool:
        if self.__values is None:
            return False
        return self.index_of_key(key) >= 0

    def contains_any_key(self, *keys: int) -> bool:
        if self.__values is None:
            return False
        if len(keys) == 1 and isinstance(keys[0], (list, tuple)):
            # an int[] passed as the params array
            keys = tuple(keys[0])
        for key in keys:
            if self.contains_key(key):
                return True
        return False

    def contains_key(self, key: int) -> bool:
        if self.__values is None:
            return False
        return self.index_of_key(key) >= 0

    def contains_value(self, value: object) -> bool:
        if self.__values is None:
            return False
        return self.index_of_value(value) >= 0

    @property
    def count(self) -> int:
        return 0 if self.__values is None else self.__size

    def create_empty_copy(self) -> SortedShortListIntegerFallback:
        if self.__values is None:
            # MemberwiseClone
            sl = object.__new__(type(self))
            sl.__dict__.update(self.__dict__)
            return sl
        self.init()
        sl = object.__new__(type(self))
        sl.__dict__.update(self.__dict__)
        sl.__size = 0
        if self.__keys is not None:
            sl.__keys = [0] * len(self.__keys)
        else:
            sl.__short_keys = [0] * len(self.__short_keys)
        sl.__values = [None] * len(self.__values)
        return sl

    @property
    def default_capacity(self) -> int:
        return 16

    def ensure_capacity_int(self, min: int) -> None:
        new_capacity = 16 if len(self.__keys) == 0 else len(self.__keys) * 2
        if new_capacity < min:
            new_capacity = min
        self.set_capacity_int(new_capacity)

    def ensure_capacity_short(self, min: int) -> None:
        new_capacity = 16 if len(self.__short_keys) == 0 else len(self.__short_keys) * 2
        if new_capacity < min:
            new_capacity = min
        self.set_capacity_short(new_capacity)

    def get_by_index(self, index: int) -> object:
        if self.__values is None or index < 0 or index >= self.__size:
            raise ArgumentOutOfRangeException("index")
        return self.__values[index]

    def get_key(self, index: int) -> int:
        if self.__values is None or index < 0 or index >= self.__size:
            raise ArgumentOutOfRangeException("index")
        if self.__keys is not None:
            return self.__keys[index]
        return self.__short_keys[index]

    def index_of_key(self, key: int) -> int:
        if self.__values is None:
            return -1
        size = self.__size
        keys = self.__keys
        if keys is None:
            if key > 32767:
                return -1
            key = ((key + 32768) & 0xFFFF) - 32768  # (short)key
            keys = self.__short_keys
        i = _bisect_left(keys, key, 0, size)
        return i if i < size and keys[i] == key else -1

    def index_of_value(self, value: object) -> int:
        if self.__values is None:
            return -1
        for i in range(self.__size):
            element = self.__values[i]
            if element is value or (type(element) is type(value) and element == value):
                return i
        return -1

    def init(self) -> None:
        if self.__values is not None:
            return
        self.__short_keys = [0] * self.default_capacity
        self.__keys = None
        self.__values = [None] * self.default_capacity

    def insert_int(self, index: int, key: int, value: object) -> None:
        self.init()
        if self.__size == len(self.__keys):
            self.ensure_capacity_int(self.__size + 1)
        if index < self.__size:
            self.__keys[index + 1:self.__size + 1] = self.__keys[index:self.__size]
            self.__values[index + 1:self.__size + 1] = self.__values[index:self.__size]
        self.__keys[index] = key
        self.__values[index] = value
        self.__size += 1

    def insert_short(self, index: int, key: int, value: object) -> None:
        self.init()
        if self.__size == len(self.__short_keys):
            self.ensure_capacity_short(self.__size + 1)
        if index < self.__size:
            self.__short_keys[index + 1:self.__size + 1] = self.__short_keys[index:self.__size]
            self.__values[index + 1:self.__size + 1] = self.__values[index:self.__size]
        self.__short_keys[index] = key
        self.__values[index] = value
        self.__size += 1

    def remove(self, key: int) -> None:
        i = self.index_of_key(key)
        if i >= 0:
            self.remove_at(i)

    def remove_at(self, index: int) -> None:
        if self.__values is None or index < 0 or index >= self.__size:
            raise ArgumentOutOfRangeException("index")
        self.__size -= 1
        if index < self.__size:
            if self.__keys is not None:
                self.__keys[index:self.__size] = self.__keys[index + 1:self.__size + 1]
            else:
                self.__short_keys[index:self.__size] = self.__short_keys[index + 1:self.__size + 1]
            self.__values[index:self.__size] = self.__values[index + 1:self.__size + 1]
        if self.__keys is not None:
            self.__keys[self.__size] = 0
        else:
            self.__short_keys[self.__size] = 0
        self.__values[self.__size] = None

    def set_by_index(self, index: int, value: object) -> None:
        self.init()
        if index < 0 or index >= self.__size:
            raise ArgumentOutOfRangeException("index")
        self.__values[index] = value

    def set_capacity_int(self, value: int) -> None:
        if value != len(self.__keys):
            if value < self.__size:
                raise ArgumentOutOfRangeException("value")
            if value > 0:
                new_keys = [0] * value
                new_values = [None] * value
                if self.__size > 0:
                    new_keys[:self.__size] = self.__keys[:self.__size]
                    new_values[:self.__size] = self.__values[:self.__size]
                self.__keys = new_keys
                self.__values = new_values
            else:
                self.__keys = [0] * self.default_capacity
                self.__values = [None] * self.default_capacity

    def set_capacity_short(self, value: int) -> None:
        if value != len(self.__short_keys):
            if value < self.__size:
                raise ArgumentOutOfRangeException("value")
            if value > 0:
                new_keys = [0] * value
                new_values = [None] * value
                if self.__size > 0:
                    new_keys[:self.__size] = self.__short_keys[:self.__size]
                    new_values[:self.__size] = self.__values[:self.__size]
                self.__short_keys = new_keys
                self.__values = new_values
            else:
                self.__short_keys = [0] * self.default_capacity
                self.__values = [None] * self.default_capacity

    def set_int(self, key: int, value: object) -> None:
        self.init()
        i = arrayutil.binary_search(self.__keys, 0, self.__size, key)
        if i >= 0:
            self.__values[i] = value
            return
        self.insert_int(~i, key, value)

    def set_short(self, key: int, value: object) -> None:
        self.init()
        i = arrayutil.binary_search(self.__short_keys, 0, self.__size, key)
        if i >= 0:
            self.__values[i] = value
            return
        self.insert_short(~i, key, value)

    def switch_to_int_keys(self) -> None:
        self.init()
        self.__keys = list(self.__short_keys)
        self.__short_keys = None

    def trim_to_size(self) -> None:
        self.capacity = self.__size

    def __getitem__(self, key: int) -> object:
        if self.__values is None:
            return None
        index = self.index_of_key(key)
        return self.__values[index] if index >= 0 else None

    def __setitem__(self, key: int, value: object) -> None:
        self.init()
        if self.__keys is not None:
            self.set_int(key, value)
        elif key > 32767:
            self.switch_to_int_keys()
            self.set_int(key, value)
        else:
            # (short)key
            self.set_short(((key + 32768) & 0xFFFF) - 32768, value)