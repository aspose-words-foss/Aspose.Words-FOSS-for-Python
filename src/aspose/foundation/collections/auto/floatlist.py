from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import arrayutil
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


def _array_copy(src, src_index: int, dst, dst_index: int, length: int) -> None:
    if src_index < 0 or dst_index < 0 or length < 0:
        raise ArgumentOutOfRangeException("length")
    if src_index + length > len(src):
        raise ArgumentException("Source array was not long enough. Check the source index, length, and the array's lower bounds.")
    if dst_index + length > len(dst):
        raise ArgumentException("Destination array was not long enough. Check the destination index, length, and the array's lower bounds.")
    dst[dst_index:dst_index + length] = src[src_index:src_index + length]


def _array_index_of(arr, item, start: int, count: int) -> int:
    for i in range(start, start + count):
        if arr[i] == item:
            return i
    return -1


def _array_last_index_of(arr, item, start: int, count: int) -> int:
    for i in range(start, start - count, -1):
        if arr[i] == item:
            return i
    return -1


class FloatList:
    __empty_array: list[float] = []
    __default_value: float = 0.0
    __default_capacity: int = 4

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, array: list[float], /) -> None: ...
    @overload
    def __init__(self, array: list[float], needCopy: bool, /) -> None: ...
    @overload
    def __init__(self, list: FloatList, /) -> None: ...
    def __init__(self, capacity: int | list[float] | FloatList = ..., needCopy: bool = ..., /) -> None:
        if capacity is ...:
            self.__items = FloatList.__empty_array
            self.__size = 0
        elif isinstance(capacity, FloatList):
            argumentutil.check_not_null(capacity, "list")
            self.__items = capacity.to_array()
            self.__size = capacity.__size
        elif isinstance(capacity, int):
            argumentutil.check_non_negative(capacity, "capacity")
            self.__items = [0.0] * capacity
            self.__size = 0
        else:
            array = capacity
            argumentutil.check_not_null(array, "array")
            need_copy = True if needCopy is ... else needCopy
            self.__size = len(array)
            self.__items = list(array) if need_copy else array

    def add(self, item: float) -> None:
        self.ensure_capacity(self.__size + 1)
        self.__items[self.__size] = item
        self.__size += 1

    @overload
    def add_range(self, array: list[float], /) -> None: ...
    @overload
    def add_range(self, list: FloatList, /) -> None: ...
    def add_range(self, array: list[float] | FloatList, /) -> None:
        self.insert_range(self.__size, array)

    @overload
    def binary_search(self, item: float, /) -> int: ...
    @overload
    def binary_search(self, index: int, count: int, item: float, /) -> int: ...
    def binary_search(self, item: float | int, count: int = ..., item_3: float = ..., /) -> int:
        if count is ...:
            index = 0
            count = self.__size
            value = item
        else:
            index = item
            value = item_3
        self.check_index_range(index, count)
        return arrayutil.binary_search(self.__items, index, count, value)

    @property
    def capacity(self) -> int:
        return len(self.__items)

    @capacity.setter
    def capacity(self, value: int) -> None:
        if value == len(self.__items):
            return

        argumentutil.check_non_negative(value, "value")
        if value < self.__size:
            raise ArgumentOutOfRangeException("value", "The specified capacity is less than the current size.")

        if value > 0:
            new_items = [0.0] * value
            if self.__size > 0:
                _array_copy(self.__items, 0, new_items, 0, self.__size)
            self.__items = new_items
        else:
            self.__items = FloatList.__empty_array

    def check_index(self, index: int) -> None:
        argumentutil.check_range_inclusive(index, 0, self.__size - 1, "index")

    def check_index_insert(self, index: int) -> None:
        # Note that insertions at the end are legal.
        argumentutil.check_range_inclusive(index, 0, self.__size, "index")

    def check_index_range(self, index: int, count: int) -> None:
        argumentutil.check_non_negative(index, "index")
        argumentutil.check_non_negative(count, "count")
        if index + count > self.__size:
            raise ArgumentException("The given index or/and count specify an invalid offset length.")

    def clear(self) -> None:
        # Clear the elements so that the gc can reclaim the references.
        self.__items[0:self.__size] = [0.0] * self.__size
        self.__size = 0

    def contains(self, item: float) -> bool:
        if self.__size == 0:
            return False

        return self.index_of(item) >= 0

    @overload
    def copy_to(self, array: list[float], /) -> None: ...
    @overload
    def copy_to(self, array: list[float], arrayIndex: int, /) -> None: ...
    @overload
    def copy_to(self, index: int, array: list[float], arrayIndex: int, count: int, /) -> None: ...
    def copy_to(self, array: list[float] | int, arrayIndex: int | list[float] = ..., arrayIndex_3: int = ..., count: int = ..., /) -> None:
        if isinstance(array, int):
            index = array
            target = arrayIndex
            target_index = arrayIndex_3
            argumentutil.check_not_null(target, "array")
            self.check_index_range(index, count)
            # Delegate rest of error checking to Array.Copy.
            _array_copy(self.__items, index, target, target_index, count)
        else:
            argumentutil.check_not_null(array, "array")
            target_index = 0 if arrayIndex is ... else arrayIndex
            # Delegate rest of error checking to Array.Copy.
            _array_copy(self.__items, 0, array, target_index, self.__size)

    @property
    def count(self) -> int:
        return self.__size

    @staticmethod
    def create_allocated() -> FloatList:
        return FloatList(16)

    def ensure_capacity(self, min: int) -> None:
        if len(self.__items) >= min:
            return

        new_capacity = FloatList.__default_capacity if len(self.__items) == 0 else len(self.__items) * 2
        if new_capacity < min:
            new_capacity = min

        self.capacity = new_capacity

    @overload
    def equals(self, rhs: FloatList, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: FloatList | object, /) -> bool:
        if rhs is None:
            return False
        if rhs is self:
            return True
        if not isinstance(rhs, FloatList):
            return False

        if self.count != rhs.count:
            return False

        for i in range(self.count):
            if self[i] != rhs[i]:
                return False

        return True

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        h = 0
        for value in self.__items:
            h = ((h * 397) ^ hash(value)) & 0xFFFFFFFF
        if h >= 2 ** 31:
            h -= 2 ** 32
        return h

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_range(self, index: int, count: int) -> FloatList:
        self.check_index_range(index, count)

        lst = FloatList(count)
        _array_copy(self.__items, index, lst.__items, 0, count)
        lst.__size = count
        return lst

    @overload
    def index_of(self, item: float, /) -> int: ...
    @overload
    def index_of(self, item: float, index: int, /) -> int: ...
    @overload
    def index_of(self, item: float, index: int, count: int, /) -> int: ...
    def index_of(self, item: float, index: int = ..., count: int = ..., /) -> int:
        if index is ...:
            index = 0
        if count is ...:
            count = self.__size - index
        self.check_index_range(index, count)
        return _array_index_of(self.__items, item, index, count)

    def insert(self, index: int, item: float) -> None:
        self.check_index_insert(index)
        self.ensure_capacity(self.__size + 1)

        if index < self.__size:
            _array_copy(self.__items, index, self.__items, index + 1, self.__size - index)

        self.__items[index] = item
        self.__size += 1

    @overload
    def insert_range(self, index: int, array: list[float], /) -> None: ...
    @overload
    def insert_range(self, index: int, list: FloatList, /) -> None: ...
    @overload
    def insert_range(self, index: int, array: list[float], count: int, /) -> None: ...
    def insert_range(self, index: int, array: list[float] | FloatList, count: int = ..., /) -> None:
        if isinstance(array, FloatList):
            argumentutil.check_not_null(array, "list")
            src = array.__items
            cnt = array.__size
        else:
            argumentutil.check_not_null(array, "array")
            src = array
            cnt = len(array) if count is ... else count

        self.check_index_insert(index)
        if cnt == 0:
            return

        self.ensure_capacity(self.__size + cnt)
        if index < self.__size:
            _array_copy(self.__items, index, self.__items, index + cnt, self.__size - index)

        # If we're inserting a FloatList into itself, we want to be able to deal with that.
        if self.__items is src:
            # Copy first part of mItems to insert location
            _array_copy(self.__items, 0, self.__items, index, index)
            # Copy last part of mItems back to inserted location
            _array_copy(self.__items, index + cnt, self.__items, index * 2, self.__size - index)
        else:
            _array_copy(src, 0, self.__items, index, cnt)

        self.__size += cnt

    @overload
    def last_index_of(self, item: float, /) -> int: ...
    @overload
    def last_index_of(self, item: float, index: int, /) -> int: ...
    @overload
    def last_index_of(self, item: float, index: int, count: int, /) -> int: ...
    def last_index_of(self, item: float, index: int = ..., count: int = ..., /) -> int:
        if index is ...:
            index = self.__size - 1
        if count is ...:
            count = index + 1
        self.check_index(index)
        inverted_index = self.__size - 1 - index  # Invert the index to perform the range check.
        self.check_index_range(inverted_index, count)
        return _array_last_index_of(self.__items, item, index, count)

    def remove(self, item: float) -> bool:
        index = self.index_of(item)
        if index >= 0:
            self.remove_at(index)
            return True

        return False

    def remove_at(self, index: int) -> None:
        self.check_index(index)

        self.__size -= 1
        if index < self.__size:
            _array_copy(self.__items, index + 1, self.__items, index, self.__size - index)

        self.__items[self.__size] = FloatList.__default_value

    def remove_range(self, index: int, count: int) -> None:
        self.check_index_range(index, count)
        if count == 0:
            return

        self.__size -= count
        if index < self.__size:
            _array_copy(self.__items, index + count, self.__items, index, self.__size - index)

        self.__items[self.__size:self.__size + count] = [0.0] * count

    @overload
    def reverse(self) -> None: ...
    @overload
    def reverse(self, index: int, count: int, /) -> None: ...
    def reverse(self, index: int = ..., count: int = ..., /) -> None:
        if index is ...:
            index = 0
        if count is ...:
            count = self.__size - index
        self.check_index_range(index, count)
        self.__items[index:index + count] = self.__items[index:index + count][::-1]

    @overload
    def sort(self) -> None: ...
    @overload
    def sort(self, index: int, count: int, /) -> None: ...
    def sort(self, index: int = ..., count: int = ..., /) -> None:
        if index is ...:
            index = 0
        if count is ...:
            count = self.__size - index
        self.check_index_range(index, count)
        self.__items[index:index + count] = sorted(self.__items[index:index + count])

    def to_array(self) -> list[float]:
        return self.__items[0:self.__size]

    def to_string(self) -> str:
        # This is helpful for debugging.
        builder = StringBuilder()

        for i in range(self.__size):
            if i != 0:
                builder.append(" ")

            builder.append(self.__items[i])

        return builder.to_string()

    def __str__(self) -> str:
        return self.to_string()

    def trim_excess(self) -> None:
        threshold = int(len(self.__items) * 0.9)
        if self.__size < threshold:
            self.capacity = self.__size

    def __getitem__(self, index: int) -> float:
        self.check_index(index)
        return self.__items[index]

    def __setitem__(self, index: int, value: float) -> None:
        self.check_index(index)
        self.__items[index] = value