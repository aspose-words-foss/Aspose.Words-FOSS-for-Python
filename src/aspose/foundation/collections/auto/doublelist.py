from __future__ import annotations

import struct
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import arrayutil
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


def _to_int32(x: int) -> int:
    return ((x + 2**31) & 0xFFFFFFFF) - 2**31


def _double_hash_code(value: float) -> int:
    bits = struct.unpack("<q", struct.pack("<d", value))[0]
    if ((bits - 1) & 0x7FFFFFFFFFFFFFFF) >= 0x7FF0000000000000:
        bits &= 0x7FF0000000000000
    return _to_int32(bits) ^ _to_int32(bits >> 32)


def _double_equal(a: float, b: float) -> bool:
    return a == b or (a != a and b != b)


def _double_sort_key(v: float) -> tuple:
    return (0, 0.0) if v != v else (1, v)


def _array_copy(src, src_index: int, dst, dst_index: int, length: int) -> None:
    if src is None:
        raise ArgumentNullException("sourceArray")
    if dst is None:
        raise ArgumentNullException("destinationArray")
    if length < 0:
        raise ArgumentOutOfRangeException("length", "Non-negative number required.")
    if src_index < 0:
        raise ArgumentOutOfRangeException(
            "sourceIndex", "Number was less than the array's lower bound in the first dimension."
        )
    if dst_index < 0:
        raise ArgumentOutOfRangeException(
            "destinationIndex", "Number was less than the array's lower bound in the first dimension."
        )
    if src_index + length > len(src):
        raise ArgumentException(
            "Source array was not long enough. Check the source index, length, and the array's lower bounds.",
            "sourceArray",
        )
    if dst_index + length > len(dst):
        raise ArgumentException(
            "Destination array was not long enough. Check the destination index, length, and the array's lower bounds.",
            "destinationArray",
        )
    dst[dst_index:dst_index + length] = src[src_index:src_index + length]


class DoubleList:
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
    def __init__(self, list: DoubleList, /) -> None: ...
    def __init__(self, capacity: int | list[float] | DoubleList = ..., needCopy: bool = ..., /) -> None:
        if capacity is ...:
            self.__items: list[float] = DoubleList.__empty_array
            self.__size: int = 0
        elif isinstance(capacity, int):
            argumentutil.check_non_negative(capacity, "capacity")
            self.__items = [0.0] * capacity
            self.__size = 0
        elif isinstance(capacity, DoubleList):
            argumentutil.check_not_null(capacity, "list")
            self.__items = capacity.to_array()
            self.__size = capacity.__size
        else:
            array = capacity
            argumentutil.check_not_null(array, "array")
            self.__size = len(array)
            need_copy = True if needCopy is ... else needCopy
            if need_copy:
                self.__items = list(array)
            else:
                self.__items = array

    def add(self, item: float) -> None:
        self.ensure_capacity(self.__size + 1)
        self.__items[self.__size] = item
        self.__size += 1

    @overload
    def add_range(self, array: list[float], /) -> None: ...
    @overload
    def add_range(self, list: DoubleList, /) -> None: ...
    def add_range(self, array: list[float] | DoubleList, /) -> None:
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
            raise ArgumentOutOfRangeException(
                "value", "The specified capacity is less than the current size."
            )

        if value > 0:
            new_items = [0.0] * value
            if self.__size > 0:
                _array_copy(self.__items, 0, new_items, 0, self.__size)
            self.__items = new_items
        else:
            self.__items = DoubleList.__empty_array

    def check_index(self, index: int) -> None:
        argumentutil.check_range_inclusive(index, 0, self.__size - 1, "index")

    def check_index_insert(self, index: int) -> None:
        # Note that insertions at the end are legal.
        argumentutil.check_range_inclusive(index, 0, self.__size, "index")

    def check_index_range(self, index: int, count: int) -> None:
        argumentutil.check_non_negative(index, "index")
        argumentutil.check_non_negative(count, "count")
        if index + count > self.__size:
            raise ArgumentException(
                "The given index or/and count specify an invalid offset length."
            )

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
            n = count
            self.check_index_range(index, n)
            # Delegate rest of error checking to Array.Copy.
            _array_copy(self.__items, index, target, target_index, n)
        else:
            target = array
            target_index = 0 if arrayIndex is ... else arrayIndex
            # Delegate rest of error checking to Array.Copy.
            _array_copy(self.__items, 0, target, target_index, self.__size)

    @property
    def count(self) -> int:
        return self.__size

    @staticmethod
    def create_allocated() -> DoubleList:
        return DoubleList(16)

    def ensure_capacity(self, min: int) -> None:
        if len(self.__items) >= min:
            return

        if len(self.__items) == 0:
            new_capacity = DoubleList.__default_capacity
        else:
            new_capacity = len(self.__items) * 2
        if new_capacity < min:
            new_capacity = min

        self.capacity = new_capacity

    @overload
    def equals(self, rhs: DoubleList, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: DoubleList | object, /) -> bool:
        if rhs is None:
            return False
        if rhs is self:
            return True
        if not isinstance(rhs, DoubleList):
            return False

        if self.count != rhs.count:
            return False

        for i in range(self.count):
            if self[i] != rhs[i]:
                return False

        return True

    def get_hash_code(self) -> int:
        hash_code = 0
        for value in self.__items:
            hash_code = _to_int32((hash_code * 397) ^ _double_hash_code(value))
        return hash_code

    def get_range(self, index: int, count: int) -> DoubleList:
        self.check_index_range(index, count)

        result = DoubleList(count)
        result.__items[0:count] = self.__items[index:index + count]
        result.__size = count
        return result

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
        for i in range(index, index + count):
            if _double_equal(self.__items[i], item):
                return i
        return -1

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
    def insert_range(self, index: int, list: DoubleList, /) -> None: ...
    @overload
    def insert_range(self, index: int, array: list[float], count: int, /) -> None: ...
    def insert_range(self, index: int, array: list[float] | DoubleList, count: int = ..., /) -> None:
        if count is ...:
            if isinstance(array, DoubleList):
                argumentutil.check_not_null(array, "list")
                source = array.__items
                count = array.__size
            else:
                argumentutil.check_not_null(array, "array")
                source = array
                count = len(array)
        else:
            source = array

        self.check_index_insert(index)
        if count == 0:
            return

        self.ensure_capacity(self.__size + count)
        if index < self.__size:
            _array_copy(self.__items, index, self.__items, index + count, self.__size - index)

        # If we're inserting a DoubleList into itself, we want to be able to deal with that.
        if self.__items is source:
            # Copy first part of mItems to insert location
            _array_copy(self.__items, 0, self.__items, index, index)
            # Copy last part of mItems back to inserted location
            _array_copy(self.__items, index + count, self.__items, index * 2, self.__size - index)
        else:
            _array_copy(source, 0, self.__items, index, count)

        self.__size += count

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
        for i in range(index, index - count, -1):
            if _double_equal(self.__items[i], item):
                return i
        return -1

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

        self.__items[self.__size] = DoubleList.__default_value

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
            count = self.__size

        self.check_index_range(index, count)
        segment = self.__items[index:index + count]
        self.__items[index:index + count] = segment[::-1]

    @overload
    def sort(self) -> None: ...
    @overload
    def sort(self, index: int, count: int, /) -> None: ...
    def sort(self, index: int = ..., count: int = ..., /) -> None:
        if index is ...:
            index = 0
            count = self.__size

        self.check_index_range(index, count)
        segment = self.__items[index:index + count]
        self.__items[index:index + count] = sorted(segment, key=_double_sort_key)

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

    def trim_excess(self) -> None:
        threshold = int(float(len(self.__items)) * 0.9)
        if self.__size < threshold:
            self.capacity = self.__size

    def __getitem__(self, index: int) -> float:
        self.check_index(index)
        return self.__items[index]

    def __setitem__(self, index: int, value: float) -> None:
        self.check_index(index)
        self.__items[index] = value

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()