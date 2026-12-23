from __future__ import annotations

from typing import overload

from dotnet.drawing import Point
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


def _to_int32(value: int) -> int:
    return ((value + 2**31) & 0xFFFFFFFF) - 2**31


def _array_copy(source: list, source_index: int, target: list, target_index: int, length: int) -> None:
    if source is None:
        raise ArgumentNullException("sourceArray")
    if target is None:
        raise ArgumentNullException("destinationArray")
    if length < 0:
        raise ArgumentOutOfRangeException("length", "Non-negative number required.")
    if source_index < 0:
        raise ArgumentOutOfRangeException(
            "sourceIndex", "Number was less than the array's lower bound in the first dimension."
        )
    if target_index < 0:
        raise ArgumentOutOfRangeException(
            "destinationIndex", "Number was less than the array's lower bound in the first dimension."
        )
    if source_index + length > len(source):
        raise ArgumentException(
            "Source array was not long enough. Check the source index, length, and the array's lower bounds.",
            "sourceArray",
        )
    if target_index + length > len(target):
        raise ArgumentException(
            "Destination array was not long enough. Check the destination index, length, and the array's lower bounds.",
            "destinationArray",
        )
    target[target_index:target_index + length] = source[source_index:source_index + length]


def _clear_range(items: list, start: int, count: int) -> None:
    items[start:start + count] = [Point() for _ in range(count)]


class PointList:
    __empty_array: list[Point] = []
    __default_value: Point = Point()
    __default_capacity: int = 4

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, array: list[Point], /) -> None: ...
    @overload
    def __init__(self, array: list[Point], needCopy: bool, /) -> None: ...
    @overload
    def __init__(self, list: PointList, /) -> None: ...
    def __init__(self, capacity: int | list[Point] | PointList = ..., needCopy: bool = ..., /) -> None:
        self.__items: list[Point] = PointList.__empty_array
        self.__size: int = 0
        if capacity is ...:
            return
        if isinstance(capacity, PointList):
            argumentutil.check_not_null(capacity, "list")
            self.__items = capacity.to_array()
            self.__size = capacity.__size
            return
        if isinstance(capacity, int):
            argumentutil.check_non_negative(capacity, "capacity")
            self.__items = [Point() for _ in range(capacity)]
            return
        argumentutil.check_not_null(capacity, "array")
        self.__size = len(capacity)
        if needCopy is ... or needCopy:
            self.__items = list(capacity)
        else:
            self.__items = capacity

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def __getitem__(self, index: int) -> Point:
        self.check_index(index)
        return self.__items[index]

    def __setitem__(self, index: int, value: Point) -> None:
        self.check_index(index)
        self.__items[index] = value

    def add(self, item: Point) -> None:
        self.ensure_capacity(self.__size + 1)
        self.__items[self.__size] = item
        self.__size += 1

    @overload
    def add_range(self, array: list[Point], /) -> None: ...
    @overload
    def add_range(self, list: PointList, /) -> None: ...
    def add_range(self, array: list[Point] | PointList, /) -> None:
        self.insert_range(self.__size, array)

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
            new_items = [Point() for _ in range(value)]
            if self.__size > 0:
                _array_copy(self.__items, 0, new_items, 0, self.__size)
            self.__items = new_items
        else:
            self.__items = PointList.__empty_array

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
        _clear_range(self.__items, 0, self.__size)
        self.__size = 0

    def contains(self, item: Point) -> bool:
        if self.__size == 0:
            return False
        return self.index_of(item) >= 0

    @overload
    def copy_to(self, array: list[Point], /) -> None: ...
    @overload
    def copy_to(self, array: list[Point], arrayIndex: int, /) -> None: ...
    @overload
    def copy_to(self, index: int, array: list[Point], arrayIndex: int, count: int, /) -> None: ...
    def copy_to(self, array: list[Point] | int, arrayIndex: int | list[Point] = ..., arrayIndex_3: int = ..., count: int = ..., /) -> None:
        if isinstance(array, int):
            # copy_to(index, array, arrayIndex, count)
            index = array
            target = arrayIndex
            target_index = arrayIndex_3
            self.check_index_range(index, count)
            _array_copy(self.__items, index, target, target_index, count)
            return
        target_index = 0 if arrayIndex is ... else arrayIndex
        # Delegate rest of error checking to Array.Copy.
        _array_copy(self.__items, 0, array, target_index, self.__size)

    @property
    def count(self) -> int:
        return self.__size

    @staticmethod
    def create_allocated() -> PointList:
        return PointList(16)

    def ensure_capacity(self, min: int) -> None:
        if len(self.__items) >= min:
            return
        if len(self.__items) == 0:
            new_capacity = PointList.__default_capacity
        else:
            new_capacity = len(self.__items) * 2
        if new_capacity < min:
            new_capacity = min
        self.capacity = new_capacity

    @overload
    def equals(self, rhs: PointList, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: PointList | object, /) -> bool:
        if rhs is None:
            return False
        if rhs is self:
            return True
        if not isinstance(rhs, PointList):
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
            hash_code = _to_int32((hash_code * 397) ^ value.get_hash_code())
        return hash_code

    def get_range(self, index: int, count: int) -> PointList:
        self.check_index_range(index, count)
        result = PointList(count)
        _array_copy(self.__items, index, result.__items, 0, count)
        result.__size = count
        return result

    @overload
    def index_of(self, item: Point, /) -> int: ...
    @overload
    def index_of(self, item: Point, index: int, /) -> int: ...
    @overload
    def index_of(self, item: Point, index: int, count: int, /) -> int: ...
    def index_of(self, item: Point, index: int = ..., count: int = ..., /) -> int:
        if index is ...:
            index = 0
        if count is ...:
            count = self.__size - index
        self.check_index_range(index, count)
        for i in range(index, index + count):
            if self.__items[i] == item:
                return i
        return -1

    def insert(self, index: int, item: Point) -> None:
        self.check_index_insert(index)
        self.ensure_capacity(self.__size + 1)
        if index < self.__size:
            _array_copy(self.__items, index, self.__items, index + 1, self.__size - index)
        self.__items[index] = item
        self.__size += 1

    @overload
    def insert_range(self, index: int, array: list[Point], /) -> None: ...
    @overload
    def insert_range(self, index: int, list: PointList, /) -> None: ...
    @overload
    def insert_range(self, index: int, array: list[Point], count: int, /) -> None: ...
    def insert_range(self, index: int, array: list[Point] | PointList, count: int = ..., /) -> None:
        if isinstance(array, PointList):
            argumentutil.check_not_null(array, "list")
            source = array.__items
            n = array.__size
        else:
            argumentutil.check_not_null(array, "array")
            source = array
            n = len(array) if count is ... else count
        self.check_index_insert(index)
        if n == 0:
            return
        self.ensure_capacity(self.__size + n)
        if index < self.__size:
            _array_copy(self.__items, index, self.__items, index + n, self.__size - index)
        # If we're inserting a PointList into itself, we want to be able to deal with that.
        if self.__items is source:
            # Copy first part of items to insert location
            _array_copy(self.__items, 0, self.__items, index, index)
            # Copy last part of items back to inserted location
            _array_copy(self.__items, index + n, self.__items, index * 2, self.__size - index)
        else:
            _array_copy(source, 0, self.__items, index, n)
        self.__size += n

    @overload
    def last_index_of(self, item: Point, /) -> int: ...
    @overload
    def last_index_of(self, item: Point, index: int, /) -> int: ...
    @overload
    def last_index_of(self, item: Point, index: int, count: int, /) -> int: ...
    def last_index_of(self, item: Point, index: int = ..., count: int = ..., /) -> int:
        if index is ...:
            index = self.__size - 1
        if count is ...:
            count = index + 1
        self.check_index(index)
        inverted_index = self.__size - 1 - index  # Invert the index to perform the range check.
        self.check_index_range(inverted_index, count)
        for i in range(index, index - count, -1):
            if self.__items[i] == item:
                return i
        return -1

    def remove(self, item: Point) -> bool:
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
        self.__items[self.__size] = PointList.__default_value

    def remove_range(self, index: int, count: int) -> None:
        self.check_index_range(index, count)
        if count == 0:
            return
        self.__size -= count
        if index < self.__size:
            _array_copy(self.__items, index + count, self.__items, index, self.__size - index)
        _clear_range(self.__items, self.__size, count)

    @overload
    def reverse(self) -> None: ...
    @overload
    def reverse(self, index: int, count: int, /) -> None: ...
    def reverse(self, index: int = ..., count: int = ..., /) -> None:
        if index is ...:
            index = 0
        if count is ...:
            count = self.__size
        self.check_index_range(index, count)
        self.__items[index:index + count] = self.__items[index:index + count][::-1]

    def to_array(self) -> list[Point]:
        return self.__items[:self.__size]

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