from __future__ import annotations

from typing import overload
from dotnet.drawing import RectangleF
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


def _array_copy(source, source_index, dest, dest_index, length):
    if source is None:
        raise ArgumentNullException("sourceArray")
    if dest is None:
        raise ArgumentNullException("destinationArray")
    if length < 0:
        raise ArgumentOutOfRangeException("length", "Non-negative number required.")
    if source_index < 0:
        raise ArgumentOutOfRangeException(
            "sourceIndex", "Number was less than the array's lower bound in the first dimension."
        )
    if dest_index < 0:
        raise ArgumentOutOfRangeException(
            "destinationIndex", "Number was less than the array's lower bound in the first dimension."
        )
    if source_index + length > len(source):
        raise ArgumentException(
            "Source array was not long enough. Check the source index, length, and the array's lower bounds.",
            "sourceArray",
        )
    if dest_index + length > len(dest):
        raise ArgumentException(
            "Destination array was not long enough. Check the destination index, length, and the array's lower bounds.",
            "destinationArray",
        )
    chunk = source[source_index:source_index + length]
    dest[dest_index:dest_index + length] = chunk


class RectangleFList:
    __empty_array: list[RectangleF] = []
    __default_value: RectangleF = RectangleF()
    __default_capacity: int = 4

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, array: list[RectangleF], /) -> None: ...
    @overload
    def __init__(self, array: list[RectangleF], needCopy: bool, /) -> None: ...
    @overload
    def __init__(self, list: RectangleFList, /) -> None: ...
    def __init__(self, capacity: int | list[RectangleF] | RectangleFList = ..., needCopy: bool = ..., /) -> None:
        self.__size: int = 0
        if capacity is ...:
            self.__items: list[RectangleF] = RectangleFList.__empty_array
        elif isinstance(capacity, int):
            argumentutil.check_non_negative(capacity, "capacity")
            self.__items = [RectangleF()] * capacity
        elif isinstance(capacity, RectangleFList):
            argumentutil.check_not_null(capacity, "list")
            self.__items = capacity.to_array()
            self.__size = capacity._RectangleFList__size
        else:
            argumentutil.check_not_null(capacity, "array")
            self.__size = len(capacity)
            if needCopy is ... or needCopy:
                self.__items = list(capacity)
            else:
                self.__items = capacity

    def add(self, item: RectangleF) -> None:
        self.ensure_capacity(self.__size + 1)
        self.__items[self.__size] = item
        self.__size += 1

    @overload
    def add_range(self, array: list[RectangleF], /) -> None: ...
    @overload
    def add_range(self, list: RectangleFList, /) -> None: ...
    def add_range(self, array: list[RectangleF] | RectangleFList, /) -> None:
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
            new_items = [RectangleF()] * value
            if self.__size > 0:
                new_items[:self.__size] = self.__items[:self.__size]
            self.__items = new_items
        else:
            self.__items = RectangleFList.__empty_array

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
        for i in range(self.__size):
            self.__items[i] = RectangleFList.__default_value
        self.__size = 0

    def contains(self, item: RectangleF) -> bool:
        if self.__size == 0:
            return False
        return self.index_of(item) >= 0

    @overload
    def copy_to(self, array: list[RectangleF], /) -> None: ...
    @overload
    def copy_to(self, array: list[RectangleF], arrayIndex: int, /) -> None: ...
    @overload
    def copy_to(self, index: int, array: list[RectangleF], arrayIndex: int, count: int, /) -> None: ...
    def copy_to(self, array: list[RectangleF] | int, arrayIndex: int | list[RectangleF] = ..., arrayIndex_3: int = ..., count: int = ..., /) -> None:
        if isinstance(array, int):
            index = array
            target = arrayIndex
            target_index = arrayIndex_3
            self.check_index_range(index, count)
            _array_copy(self.__items, index, target, target_index, count)
        else:
            target = array
            target_index = 0 if arrayIndex is ... else arrayIndex
            _array_copy(self.__items, 0, target, target_index, self.__size)

    @property
    def count(self) -> int:
        return self.__size

    @staticmethod
    def create_allocated() -> RectangleFList:
        return RectangleFList(16)

    def ensure_capacity(self, min: int) -> None:
        if len(self.__items) >= min:
            return

        if len(self.__items) == 0:
            new_capacity = RectangleFList.__default_capacity
        else:
            new_capacity = len(self.__items) * 2
        if new_capacity < min:
            new_capacity = min

        self.capacity = new_capacity

    @overload
    def equals(self, rhs: RectangleFList, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: RectangleFList | object, /) -> bool:
        if rhs is None:
            return False
        if self is rhs:
            return True
        if not isinstance(rhs, RectangleFList):
            return False

        if self.__size != rhs._RectangleFList__size:
            return False

        for i in range(self.__size):
            if not (self.__items[i] == rhs._RectangleFList__items[i]):
                return False

        return True

    def get_hash_code(self) -> int:
        hash_code = 0
        for value in self.__items:
            hash_code = ((hash_code * 397) ^ value.get_hash_code()) & 0xFFFFFFFF
        if hash_code >= 0x80000000:
            hash_code -= 0x100000000
        return hash_code

    def get_range(self, index: int, count: int) -> RectangleFList:
        self.check_index_range(index, count)

        lst = RectangleFList(count)
        _array_copy(self.__items, index, lst._RectangleFList__items, 0, count)
        lst._RectangleFList__size = count
        return lst

    @overload
    def index_of(self, item: RectangleF, /) -> int: ...
    @overload
    def index_of(self, item: RectangleF, index: int, /) -> int: ...
    @overload
    def index_of(self, item: RectangleF, index: int, count: int, /) -> int: ...
    def index_of(self, item: RectangleF, index: int = ..., count: int = ..., /) -> int:
        if index is ...:
            index = 0
        if count is ...:
            count = self.__size - index
        self.check_index_range(index, count)
        for i in range(index, index + count):
            if self.__items[i] == item:
                return i
        return -1

    def insert(self, index: int, item: RectangleF) -> None:
        self.check_index_insert(index)
        self.ensure_capacity(self.__size + 1)

        items = self.__items
        if index < self.__size:
            _array_copy(items, index, items, index + 1, self.__size - index)

        items[index] = item
        self.__size += 1

    @overload
    def insert_range(self, index: int, array: list[RectangleF], /) -> None: ...
    @overload
    def insert_range(self, index: int, list: RectangleFList, /) -> None: ...
    @overload
    def insert_range(self, index: int, array: list[RectangleF], count: int, /) -> None: ...
    def insert_range(self, index: int, array: list[RectangleF] | RectangleFList, count: int = ..., /) -> None:
        if isinstance(array, RectangleFList):
            argumentutil.check_not_null(array, "list")
            count = array._RectangleFList__size
            array = array._RectangleFList__items
        else:
            argumentutil.check_not_null(array, "array")
            if count is ...:
                count = len(array)

        self.check_index_insert(index)
        if count == 0:
            return

        self.ensure_capacity(self.__size + count)

        items = self.__items
        if index < self.__size:
            _array_copy(items, index, items, index + count, self.__size - index)

        # If we're inserting a RectangleFList into itself, we want to be able to deal with that.
        if items is array:
            # Copy first part of items to insert location
            _array_copy(items, 0, items, index, index)
            # Copy last part of items back to inserted location
            _array_copy(items, index + count, items, index * 2, self.__size - index)
        else:
            _array_copy(array, 0, items, index, count)

        self.__size += count

    @overload
    def last_index_of(self, item: RectangleF, /) -> int: ...
    @overload
    def last_index_of(self, item: RectangleF, index: int, /) -> int: ...
    @overload
    def last_index_of(self, item: RectangleF, index: int, count: int, /) -> int: ...
    def last_index_of(self, item: RectangleF, index: int = ..., count: int = ..., /) -> int:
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

    def remove(self, item: RectangleF) -> bool:
        index = self.index_of(item)
        if index >= 0:
            self.remove_at(index)
            return True

        return False

    def remove_at(self, index: int) -> None:
        self.check_index(index)

        self.__size -= 1
        items = self.__items
        if index < self.__size:
            _array_copy(items, index + 1, items, index, self.__size - index)

        items[self.__size] = RectangleFList.__default_value

    def remove_range(self, index: int, count: int) -> None:
        self.check_index_range(index, count)
        if count == 0:
            return

        self.__size -= count
        items = self.__items
        if index < self.__size:
            _array_copy(items, index + count, items, index, self.__size - index)

        for k in range(self.__size, self.__size + count):
            items[k] = RectangleFList.__default_value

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
        segment = self.__items[index:index + count]
        segment.reverse()
        self.__items[index:index + count] = segment

    def to_array(self) -> list[RectangleF]:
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

    def __getitem__(self, index: int) -> RectangleF:
        self.check_index(index)
        return self.__items[index]

    def __setitem__(self, index: int, value: RectangleF) -> None:
        self.check_index(index)
        self.__items[index] = value

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()