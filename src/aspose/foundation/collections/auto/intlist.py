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


class IntList:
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
    def __init__(self, list: IntList, /) -> None: ...
    def __init__(self, capacity: int | list[int] | IntList = ..., needCopy: bool = ..., /) -> None:
        if capacity is ...:
            self.__items = IntList.__empty_array
            self.__size = 0
        elif isinstance(capacity, int):
            argumentutil.check_non_negative(capacity, "capacity")
            self.__items = [0] * capacity
            self.__size = 0
        elif isinstance(capacity, IntList):
            argumentutil.check_not_null(capacity, "list")
            self.__items = capacity.to_array()
            self.__size = capacity.__size
        else:
            array = capacity
            argumentutil.check_not_null(array, "array")
            if needCopy is ...:
                needCopy = True
            self.__size = len(array)
            if needCopy:
                self.__items = list(array)
            else:
                self.__items = array

    @overload
    def add_range(self, array: list[int], /) -> None: ...
    @overload
    def add_range(self, list: IntList, /) -> None: ...
    def add_range(self, array: list[int] | IntList, /) -> None:
        self.insert_range(self.__size, array)

    def add(self, item: int) -> None:
        self.ensure_capacity(self.__size + 1)
        self.__items[self.__size] = item
        self.__size += 1

    @overload
    def binary_search(self, item: int, /) -> int: ...
    @overload
    def binary_search(self, index: int, count: int, item: int, /) -> int: ...
    def binary_search(self, item: int, count: int = ..., item_3: int = ..., /) -> int:
        if count is ...:
            return self.binary_search(0, self.__size, item)
        index = item
        self.check_index_range(index, count)
        return arrayutil.binary_search(self.__items, index, count, item_3)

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
                "value", "The specified capacity is less than the current size.")

        if value > 0:
            new_items = [0] * value
            if self.__size > 0:
                new_items[0:self.__size] = self.__items[0:self.__size]
            self.__items = new_items
        else:
            self.__items = IntList.__empty_array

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
                "The given index or/and count specify an invalid offset length.")

    def clear(self) -> None:
        # Clear the elements so that the gc can reclaim the references.
        self.__items[0:self.__size] = [self.__default_value] * self.__size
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
    def copy_to(self, array: list[int] | int, arrayIndex: int | list[int] = ...,
                arrayIndex_3: int = ..., count: int = ..., /) -> None:
        if isinstance(array, int):
            # copy_to(index, array, arrayIndex, count)
            index = array
            target = arrayIndex
            target_index = arrayIndex_3
            self.check_index_range(index, count)
            n = count
            source_start = index
        else:
            # copy_to(array) or copy_to(array, arrayIndex)
            target = array
            target_index = 0 if arrayIndex is ... else arrayIndex
            n = self.__size
            source_start = 0

        # Delegate rest of error checking to Array.Copy.
        if target is None:
            raise ArgumentNullException("destinationArray")
        if n < 0:
            raise ArgumentOutOfRangeException("length", "Non-negative number required.")
        if source_start < 0:
            raise ArgumentOutOfRangeException(
                "sourceIndex", "Number was less than the array's lower bound in the first dimension."
            )
        if target_index < 0:
            raise ArgumentOutOfRangeException(
                "destinationIndex", "Number was less than the array's lower bound in the first dimension."
            )
        if source_start + n > len(self.__items):
            raise ArgumentException(
                "Source array was not long enough. Check the source index, length, and the array's lower bounds.",
                "sourceArray",
            )
        if target_index + n > len(target):
            raise ArgumentException(
                "Destination array was not long enough. Check the destination index, length, and the array's lower bounds.",
                "destinationArray",
            )
        target[target_index:target_index + n] = self.__items[source_start:source_start + n]

    @property
    def count(self) -> int:
        return self.__size

    @staticmethod
    def create_allocated() -> IntList:
        return IntList(16)

    def ensure_capacity(self, min: int) -> None:
        if len(self.__items) >= min:
            return

        new_capacity = (IntList.__default_capacity if len(self.__items) == 0
                        else len(self.__items) * 2)
        if new_capacity < min:
            new_capacity = min

        self.capacity = new_capacity

    @overload
    def equals(self, rhs: IntList, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: IntList | object, /) -> bool:
        if rhs is None:
            return False
        if rhs is self:
            return True
        if not isinstance(rhs, IntList):
            return False

        if self.count != rhs.count:
            return False

        for i in range(self.count):
            if self.__items[i] != rhs.__items[i]:
                return False

        return True

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_code = 0
        for value in self.__items:
            hash_code = ((hash_code * 397) ^ value) & 0xFFFFFFFF
        if hash_code >= 0x80000000:
            return hash_code - 0x100000000
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_range(self, index: int, count: int) -> IntList:
        self.check_index_range(index, count)

        result = IntList(count)
        result.__items[0:count] = self.__items[index:index + count]
        result.__size = count
        return result

    @overload
    def index_of(self, item: int, /) -> int: ...
    @overload
    def index_of(self, item: int, index: int, /) -> int: ...
    @overload
    def index_of(self, item: int, index: int, count: int, /) -> int: ...
    def index_of(self, item: int, index: int = ..., count: int = ..., /) -> int:
        if index is ...:
            return self.index_of(item, 0)
        if count is ...:
            return self.index_of(item, index, self.__size - index)

        self.check_index_range(index, count)
        try:
            return self.__items.index(item, index, index + count)
        except ValueError:
            return -1

    def insert(self, index: int, item: int) -> None:
        self.check_index_insert(index)
        self.ensure_capacity(self.__size + 1)

        if index < self.__size:
            items = self.__items
            items[index + 1:self.__size + 1] = items[index:self.__size]

        self.__items[index] = item
        self.__size += 1

    @overload
    def insert_range(self, index: int, array: list[int], /) -> None: ...
    @overload
    def insert_range(self, index: int, list: IntList, /) -> None: ...
    @overload
    def insert_range(self, index: int, array: list[int], count: int, /) -> None: ...
    def insert_range(self, index: int, array: list[int] | IntList, count: int = ..., /) -> None:
        if count is ...:
            if isinstance(array, IntList):
                argumentutil.check_not_null(array, "list")
                self.insert_range(index, array.__items, array.__size)
            else:
                argumentutil.check_not_null(array, "array")
                self.insert_range(index, array, len(array))
            return

        self.check_index_insert(index)
        if count == 0:
            return

        self.ensure_capacity(self.__size + count)
        items = self.__items
        if index < self.__size:
            items[index + count:self.__size + count] = items[index:self.__size]

        # If we're inserting a IntList into itself, we want to be able to deal with that.
        if items is array:
            # Copy first part of mItems to insert location
            items[index:index + index] = items[0:index]
            # Copy last part of mItems back to inserted location
            items[index * 2:index + self.__size] = items[index + count:self.__size + count]
        else:
            items[index:index + count] = array[0:count]

        self.__size += count

    @overload
    def last_index_of(self, item: int, /) -> int: ...
    @overload
    def last_index_of(self, item: int, index: int, /) -> int: ...
    @overload
    def last_index_of(self, item: int, index: int, count: int, /) -> int: ...
    def last_index_of(self, item: int, index: int = ..., count: int = ..., /) -> int:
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
            items = self.__items
            items[index:self.__size] = items[index + 1:self.__size + 1]

        self.__items[self.__size] = self.__default_value

    def remove_range(self, index: int, count: int) -> None:
        self.check_index_range(index, count)
        if count == 0:
            return

        self.__size -= count
        if index < self.__size:
            items = self.__items
            items[index:self.__size] = items[index + count:self.__size + count]

        self.__items[self.__size:self.__size + count] = [self.__default_value] * count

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

    @overload
    def sort(self) -> None: ...
    @overload
    def sort(self, index: int, count: int, /) -> None: ...
    def sort(self, index: int = ..., count: int = ..., /) -> None:
        if index is ...:
            self.sort(0, self.__size)
            return

        self.check_index_range(index, count)
        self.__items[index:index + count] = sorted(self.__items[index:index + count])

    def to_array(self) -> list[int]:
        return list(self.__items[0:self.__size])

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
        threshold = int(float(len(self.__items)) * 0.9)
        if self.__size < threshold:
            self.capacity = self.__size

    def __getitem__(self, index: int) -> int:
        self.check_index(index)
        return self.__items[index]

    def __setitem__(self, index: int, value: int) -> None:
        self.check_index(index)
        self.__items[index] = value