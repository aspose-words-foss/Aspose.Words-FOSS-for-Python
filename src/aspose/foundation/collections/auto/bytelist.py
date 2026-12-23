from __future__ import annotations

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


def _array_copy(source: list[int], source_index: int, destination: list[int], destination_index: int, length: int) -> None:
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


class ByteList:
    __empty_array: list[int] = []
    __default_value: int = 0
    __default_capacity: int = 4

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, array: list[int], /) -> None: ...
    @overload
    def __init__(self, array: list[int], needCopy: bool, /) -> None: ...
    @overload
    def __init__(self, list: ByteList, /) -> None: ...
    def __init__(self, capacity: int | list[int] | ByteList = ..., needCopy: bool = ..., /) -> None:
        self.__size = 0
        if capacity is ...:
            self.__items = ByteList.__empty_array
        elif isinstance(capacity, ByteList):
            argumentutil.check_not_null(capacity, "list")
            self.__items = capacity.to_array()
            self.__size = capacity.__size
        elif isinstance(capacity, int):
            argumentutil.check_non_negative(capacity, "capacity")
            self.__items = [0] * capacity
        else:
            argumentutil.check_not_null(capacity, "array")
            self.__size = len(capacity)
            if needCopy is ... or needCopy:
                self.__items = list(capacity)
            else:
                self.__items = capacity

    def add(self, item: int) -> None:
        self.ensure_capacity(self.__size + 1)
        self.__items[self.__size] = item
        self.__size += 1

    @overload
    def add_range(self, array: list[int], /) -> None: ...
    @overload
    def add_range(self, list: ByteList, /) -> None: ...
    def add_range(self, array: list[int] | ByteList, /) -> None:
        self.insert_range(self.__size, array)

    @overload
    def binary_search(self, item: int, /) -> int: ...
    @overload
    def binary_search(self, index: int, count: int, item: int, /) -> int: ...
    def binary_search(self, item: int, count: int = ..., item_3: int = ..., /) -> int:
        if count is ...:
            index = 0
            length = self.__size
            value = item
        else:
            index = item
            length = count
            value = item_3
        self.check_index_range(index, length)
        return arrayutil.binary_search(self.__items, index, length, value)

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
            new_items = [0] * value
            if self.__size > 0:
                _array_copy(self.__items, 0, new_items, 0, self.__size)
            self.__items = new_items
        else:
            self.__items = ByteList.__empty_array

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
        for i in range(self.__size):
            self.__items[i] = 0
        self.__size = 0

    def contains(self, item: int) -> bool:
        if self.__size == 0:
            return False
        return self.index_of(item) >= 0

    @overload
    def copy_to(self, array: list[int], /) -> None: ...
    @overload
    def copy_to(self, array: list[int], arrayIndex: int, /) -> None: ...
    @overload
    def copy_to(self, index: int, array: list[int], arrayIndex: int, count: int, /) -> None: ...
    def copy_to(self, array: list[int] | int, arrayIndex: int | list[int] = ..., arrayIndex_3: int = ..., count: int = ..., /) -> None:
        if isinstance(array, int):
            index = array
            target = arrayIndex
            target_index = arrayIndex_3
            length = count
            self.check_index_range(index, length)
            _array_copy(self.__items, index, target, target_index, length)
        else:
            # Delegate rest of error checking to the copy.
            target_index = 0 if arrayIndex is ... else arrayIndex
            _array_copy(self.__items, 0, array, target_index, self.__size)

    @property
    def count(self) -> int:
        return self.__size

    @staticmethod
    def create_allocated() -> ByteList:
        return ByteList(16)

    def ensure_capacity(self, min: int) -> None:
        if len(self.__items) >= min:
            return

        new_capacity = ByteList.__default_capacity if len(self.__items) == 0 else len(self.__items) * 2
        if new_capacity < min:
            new_capacity = min

        self.capacity = new_capacity

    @overload
    def equals(self, rhs: ByteList, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: ByteList | object, /) -> bool:
        if rhs is None:
            return False
        if rhs is self:
            return True
        if not isinstance(rhs, ByteList):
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
            hash_code = ((hash_code * 397) ^ value) & 0xFFFFFFFF
        if hash_code >= 0x80000000:
            hash_code -= 0x100000000
        return hash_code

    def get_range(self, index: int, count: int) -> ByteList:
        self.check_index_range(index, count)

        lst = ByteList(count)
        _array_copy(self.__items, index, lst.__items, 0, count)
        lst.__size = count
        return lst

    @overload
    def index_of(self, item: int, /) -> int: ...
    @overload
    def index_of(self, item: int, index: int, /) -> int: ...
    @overload
    def index_of(self, item: int, index: int, count: int, /) -> int: ...
    def index_of(self, item: int, index: int = ..., count: int = ..., /) -> int:
        if index is ...:
            index = 0
        if count is ...:
            count = self.__size - index
        self.check_index_range(index, count)
        try:
            return self.__items.index(item, index, index + count)
        except ValueError:
            return -1

    def insert(self, index: int, item: int) -> None:
        self.check_index_insert(index)
        self.ensure_capacity(self.__size + 1)

        if index < self.__size:
            _array_copy(self.__items, index, self.__items, index + 1, self.__size - index)

        self.__items[index] = item
        self.__size += 1

    @overload
    def insert_range(self, index: int, array: list[int], /) -> None: ...
    @overload
    def insert_range(self, index: int, list: ByteList, /) -> None: ...
    @overload
    def insert_range(self, index: int, array: list[int], count: int, /) -> None: ...
    def insert_range(self, index: int, array: list[int] | ByteList, count: int = ..., /) -> None:
        if isinstance(array, ByteList):
            source = array.__items
            length = array.__size
        else:
            argumentutil.check_not_null(array, "array")
            source = array
            length = len(array) if count is ... else count

        self.check_index_insert(index)
        if length == 0:
            return

        self.ensure_capacity(self.__size + length)
        if index < self.__size:
            _array_copy(self.__items, index, self.__items, index + length, self.__size - index)

        # If we're inserting a ByteList into itself, we want to be able to deal with that.
        if self.__items is source:
            # Copy first part of items to insert location
            _array_copy(self.__items, 0, self.__items, index, index)
            # Copy last part of items back to inserted location
            _array_copy(self.__items, index + length, self.__items, index * 2, self.__size - index)
        else:
            _array_copy(source, 0, self.__items, index, length)

        self.__size += length

    @overload
    def last_index_of(self, item: int, /) -> int: ...
    @overload
    def last_index_of(self, item: int, index: int, /) -> int: ...
    @overload
    def last_index_of(self, item: int, index: int, count: int, /) -> int: ...
    def last_index_of(self, item: int, index: int = ..., count: int = ..., /) -> int:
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

    def remove(self, item: int) -> bool:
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

        self.__items[self.__size] = ByteList.__default_value

    def remove_range(self, index: int, count: int) -> None:
        self.check_index_range(index, count)
        if count == 0:
            return

        self.__size -= count
        if index < self.__size:
            _array_copy(self.__items, index + count, self.__items, index, self.__size - index)

        for i in range(self.__size, self.__size + count):
            self.__items[i] = 0

    @overload
    def reverse(self) -> None: ...
    @overload
    def reverse(self, index: int, count: int, /) -> None: ...
    def reverse(self, index: int = ..., count: int = ..., /) -> None:
        if index is ...:
            index = 0
            count = self.__size
        self.check_index_range(index, count)
        self.__items[index:index + count] = self.__items[index:index + count][::-1]

    @overload
    def sort(self) -> None: ...
    @overload
    def sort(self, index: int, count: int, /) -> None: ...
    def sort(self, index: int = ..., count: int = ..., /) -> None:
        if index is ...:
            index = 0
            count = self.__size
        self.check_index_range(index, count)
        self.__items[index:index + count] = sorted(self.__items[index:index + count])

    def to_array(self) -> list[int]:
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

    def __getitem__(self, index: int) -> int:
        self.check_index(index)
        return self.__items[index]

    def __setitem__(self, index: int, value: int) -> None:
        self.check_index(index)
        self.__items[index] = value

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()