from __future__ import annotations

from typing import overload

from dotnet.drawing import PointF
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


def _wrap32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _array_copy(source: list, source_index: int, destination: list, destination_index: int, length: int) -> None:
    if source is None:
        raise ArgumentNullException("sourceArray")
    if destination is None:
        raise ArgumentNullException("destinationArray")
    if length < 0:
        raise ArgumentOutOfRangeException("length", "Non-negative number required.")
    if source_index < 0:
        raise ArgumentOutOfRangeException(
            "sourceIndex", "Number was less than the array's lower bound in the first dimension."
        )
    if destination_index < 0:
        raise ArgumentOutOfRangeException(
            "destinationIndex", "Number was less than the array's lower bound in the first dimension."
        )
    if source_index + length > len(source):
        raise ArgumentException(
            "Source array was not long enough. Check the source index, length, and the array's lower bounds.",
            "sourceArray",
        )
    if destination_index + length > len(destination):
        raise ArgumentException(
            "Destination array was not long enough. Check the destination index, length, and the array's lower bounds.",
            "destinationArray",
        )
    destination[destination_index:destination_index + length] = source[source_index:source_index + length]


class PointFList:
    __empty_array: list[PointF] = []
    __default_value: PointF = PointF()
    __default_capacity: int = 4

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, array: list[PointF], /) -> None: ...
    @overload
    def __init__(self, array: list[PointF], needCopy: bool, /) -> None: ...
    @overload
    def __init__(self, list: PointFList, /) -> None: ...
    def __init__(self, capacity: int | list[PointF] | PointFList = ..., needCopy: bool = ..., /) -> None:
        self.__items: list[PointF] = PointFList.__empty_array
        self.__size: int = 0
        if capacity is ...:
            return
        if isinstance(capacity, PointFList):
            argumentutil.check_not_null(capacity, "list")
            self.__items = capacity.to_array()
            self.__size = capacity.__size
            return
        if isinstance(capacity, int):
            argumentutil.check_non_negative(capacity, "capacity")
            self.__items = [PointF()] * capacity
            return
        argumentutil.check_not_null(capacity, "array")
        need_copy = True if needCopy is ... else needCopy
        self.__size = len(capacity)
        if need_copy:
            self.__items = capacity[:]
        else:
            self.__items = capacity

    def add(self, item: PointF) -> None:
        self.ensure_capacity(self.__size + 1)
        self.__items[self.__size] = item
        self.__size += 1

    @overload
    def add_range(self, array: list[PointF], /) -> None: ...
    @overload
    def add_range(self, list: PointFList, /) -> None: ...
    def add_range(self, array: list[PointF] | PointFList, /) -> None:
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
            new_items = [PointF()] * value
            if self.__size > 0:
                _array_copy(self.__items, 0, new_items, 0, self.__size)
            self.__items = new_items
        else:
            self.__items = PointFList.__empty_array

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
        # Don't need to doc this but we clear the elements so that the gc can reclaim the references.
        self.__items[0:self.__size] = [PointF()] * self.__size
        self.__size = 0

    def contains(self, item: PointF) -> bool:
        if self.__size == 0:
            return False

        return self.index_of(item) >= 0

    @overload
    def copy_to(self, array: list[PointF], /) -> None: ...
    @overload
    def copy_to(self, array: list[PointF], arrayIndex: int, /) -> None: ...
    @overload
    def copy_to(self, index: int, array: list[PointF], arrayIndex: int, count: int, /) -> None: ...
    def copy_to(self, array: list[PointF] | int, arrayIndex: int | list[PointF] = ..., arrayIndex_3: int = ..., count: int = ..., /) -> None:
        if isinstance(array, int):
            index = array
            destination = arrayIndex
            destination_index = arrayIndex_3
            self.check_index_range(index, count)
            # Delegate rest of error checking to Array.Copy.
            _array_copy(self.__items, index, destination, destination_index, count)
            return

        destination_index = 0 if arrayIndex is ... else arrayIndex
        # Delegate rest of error checking to Array.Copy.
        _array_copy(self.__items, 0, array, destination_index, self.__size)

    @property
    def count(self) -> int:
        return self.__size

    @staticmethod
    def create_allocated() -> PointFList:
        return PointFList(16)

    def ensure_capacity(self, min: int) -> None:
        if len(self.__items) >= min:
            return

        new_capacity = PointFList.__default_capacity if len(self.__items) == 0 else len(self.__items) * 2
        if new_capacity < min:
            new_capacity = min

        self.capacity = new_capacity

    @overload
    def equals(self, rhs: PointFList, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: PointFList | object, /) -> bool:
        if rhs is None:
            return False
        if rhs is self:
            return True
        if not isinstance(rhs, PointFList):
            return False

        if self.count != rhs.count:
            return False

        for i in range(self.count):
            if self.__items[i] != rhs.__items[i]:
                return False

        return True

    def get_hash_code(self) -> int:
        hash_code = 0
        for value in self.__items:
            hash_code = _wrap32((hash_code * 397) ^ value.get_hash_code())
        return hash_code

    def get_range(self, index: int, count: int) -> PointFList:
        self.check_index_range(index, count)

        result = PointFList(count)
        _array_copy(self.__items, index, result.__items, 0, count)
        result.__size = count
        return result

    @overload
    def index_of(self, item: PointF, /) -> int: ...
    @overload
    def index_of(self, item: PointF, index: int, /) -> int: ...
    @overload
    def index_of(self, item: PointF, index: int, count: int, /) -> int: ...
    def index_of(self, item: PointF, index: int = ..., count: int = ..., /) -> int:
        if index is ...:
            return self.index_of(item, 0)
        if count is ...:
            return self.index_of(item, index, self.__size - index)

        self.check_index_range(index, count)
        for i in range(index, index + count):
            if self.__items[i] == item:
                return i
        return -1

    def insert(self, index: int, item: PointF) -> None:
        self.check_index_insert(index)
        self.ensure_capacity(self.__size + 1)

        if index < self.__size:
            _array_copy(self.__items, index, self.__items, index + 1, self.__size - index)

        self.__items[index] = item
        self.__size += 1

    @overload
    def insert_range(self, index: int, array: list[PointF], /) -> None: ...
    @overload
    def insert_range(self, index: int, list: PointFList, /) -> None: ...
    @overload
    def insert_range(self, index: int, array: list[PointF], count: int, /) -> None: ...
    def insert_range(self, index: int, array: list[PointF] | PointFList, count: int = ..., /) -> None:
        if isinstance(array, PointFList):
            argumentutil.check_not_null(array, "list")
            source = array.__items
            count = array.__size
        else:
            argumentutil.check_not_null(array, "array")
            source = array
            if count is ...:
                count = len(array)

        self.check_index_insert(index)
        if count == 0:
            return

        self.ensure_capacity(self.__size + count)
        if index < self.__size:
            _array_copy(self.__items, index, self.__items, index + count, self.__size - index)

        # If we're inserting a PointFList into itself, we want to be able to deal with that.
        if self.__items is source:
            # Copy first part of mItems to insert location
            _array_copy(self.__items, 0, self.__items, index, index)
            # Copy last part of mItems back to inserted location
            _array_copy(self.__items, index + count, self.__items, index * 2, self.__size - index)
        else:
            _array_copy(source, 0, self.__items, index, count)

        self.__size += count

    @overload
    def last_index_of(self, item: PointF, /) -> int: ...
    @overload
    def last_index_of(self, item: PointF, index: int, /) -> int: ...
    @overload
    def last_index_of(self, item: PointF, index: int, count: int, /) -> int: ...
    def last_index_of(self, item: PointF, index: int = ..., count: int = ..., /) -> int:
        if index is ...:
            return self.last_index_of(item, self.__size - 1)
        if count is ...:
            return self.last_index_of(item, index, index + 1)

        self.check_index(index)
        inverted_index = self.__size - 1 - index  # Invert the index to perform the range check.
        self.check_index_range(inverted_index, count)
        for i in range(index, index - count, -1):
            if self.__items[i] == item:
                return i
        return -1

    def remove(self, item: PointF) -> bool:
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

        self.__items[self.__size] = PointFList.__default_value

    def remove_range(self, index: int, count: int) -> None:
        self.check_index_range(index, count)
        if count == 0:
            return

        self.__size -= count
        if index < self.__size:
            _array_copy(self.__items, index + count, self.__items, index, self.__size - index)

        self.__items[self.__size:self.__size + count] = [PointF()] * count

    @overload
    def reverse(self) -> None: ...
    @overload
    def reverse(self, index: int, count: int, /) -> None: ...
    def reverse(self, index: int = ..., count: int = ..., /) -> None:
        if index is ...:
            self.reverse(0, self.__size)
            return

        self.check_index_range(index, count)
        self.__items[index:index + count] = self.__items[index:index + count][::-1]

    def to_array(self) -> list[PointF]:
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

    def __getitem__(self, index: int) -> PointF:
        self.check_index(index)
        return self.__items[index]

    def __setitem__(self, index: int, value: PointF) -> None:
        self.check_index(index)
        self.__items[index] = value

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()