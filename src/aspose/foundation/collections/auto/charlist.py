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


def _wrap32(x: int) -> int:
    return ((x + 2**31) & 0xFFFFFFFF) - 2**31


def _copy(src, src_index, dst, dst_index, length) -> None:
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


def _array_index_of(items, item, index, count) -> int:
    for i in range(index, index + count):
        if items[i] == item:
            return i
    return -1


def _array_last_index_of(items, item, index, count) -> int:
    for i in range(index, index - count, -1):
        if items[i] == item:
            return i
    return -1


class CharList:
    __empty_array: list[str] = []
    __default_value: str = "\0"
    __default_capacity: int = 4

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, array: list[str], /) -> None: ...
    @overload
    def __init__(self, array: list[str], needCopy: bool, /) -> None: ...
    @overload
    def __init__(self, list: CharList, /) -> None: ...
    def __init__(self, capacity: int | list[str] | CharList = ..., needCopy: bool = ..., /) -> None:
        self.__items: list[str] = CharList.__empty_array
        self.__size: int = 0
        if capacity is ...:
            return
        if isinstance(capacity, CharList):
            argumentutil.check_not_null(capacity, "list")
            self.__items = capacity.to_array()
            self.__size = capacity.__size
            return
        if isinstance(capacity, int):
            argumentutil.check_non_negative(capacity, "capacity")
            self.__items = [CharList.__default_value] * capacity
            return
        argumentutil.check_not_null(capacity, "array")
        need_copy = True if needCopy is ... else needCopy
        self.__size = len(capacity)
        if need_copy:
            self.__items = list(capacity)
        else:
            self.__items = capacity

    @overload
    def add_range(self, array: list[str], /) -> None: ...
    @overload
    def add_range(self, list: CharList, /) -> None: ...
    def add_range(self, array: list[str] | CharList, /) -> None:
        self.insert_range(self.__size, array)

    def add(self, item: str) -> None:
        self.ensure_capacity(self.__size + 1)
        self.__items[self.__size] = item
        self.__size += 1

    @overload
    def binary_search(self, item: str, /) -> int: ...
    @overload
    def binary_search(self, index: int, count: int, item: str, /) -> int: ...
    def binary_search(self, item: str | int, count: int = ..., item_3: str = ..., /) -> int:
        if count is ...:
            index = 0
            cnt = self.__size
            value = item
        else:
            index = item
            cnt = count
            value = item_3
        self.check_index_range(index, cnt)
        return arrayutil.binary_search(self.__items, index, cnt, value)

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
            new_items = [CharList.__default_value] * value
            if self.__size > 0:
                _copy(self.__items, 0, new_items, 0, self.__size)
            self.__items = new_items
        else:
            self.__items = CharList.__empty_array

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
        self.__items[0:self.__size] = [CharList.__default_value] * self.__size
        self.__size = 0

    def contains(self, item: str) -> bool:
        if self.__size == 0:
            return False
        return self.index_of(item) >= 0

    @overload
    def copy_to(self, array: list[str], /) -> None: ...
    @overload
    def copy_to(self, array: list[str], arrayIndex: int, /) -> None: ...
    @overload
    def copy_to(self, index: int, array: list[str], arrayIndex: int, count: int, /) -> None: ...
    def copy_to(self, array: list[str] | int, arrayIndex: int | list[str] = ..., arrayIndex_3: int = ..., count: int = ..., /) -> None:
        if isinstance(array, int):
            index = array
            target = arrayIndex
            target_index = arrayIndex_3
            n = count
            self.check_index_range(index, n)
            _copy(self.__items, index, target, target_index, n)
        else:
            target = array
            target_index = 0 if arrayIndex is ... else arrayIndex
            _copy(self.__items, 0, target, target_index, self.__size)

    @property
    def count(self) -> int:
        return self.__size

    @staticmethod
    def create_allocated() -> CharList:
        return CharList(16)

    def ensure_capacity(self, min: int) -> None:
        if len(self.__items) >= min:
            return
        new_capacity = (
            CharList.__default_capacity
            if len(self.__items) == 0
            else len(self.__items) * 2
        )
        if new_capacity < min:
            new_capacity = min
        self.capacity = new_capacity

    @overload
    def equals(self, rhs: CharList, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: CharList | object, /) -> bool:
        if rhs is None:
            return False
        if rhs is self:
            return True
        if not isinstance(rhs, CharList):
            return False
        if self.__size != rhs.__size:
            return False
        for i in range(self.__size):
            if self.__items[i] != rhs.__items[i]:
                return False
        return True

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        h = 0
        for value in self.__items:
            c = ord(value)
            h = _wrap32((h * 397) ^ _wrap32(c | (c << 16)))
        return h

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_range(self, index: int, count: int) -> CharList:
        self.check_index_range(index, count)
        result = CharList(count)
        _copy(self.__items, index, result.__items, 0, count)
        result.__size = count
        return result

    @overload
    def index_of(self, item: str, /) -> int: ...
    @overload
    def index_of(self, item: str, index: int, /) -> int: ...
    @overload
    def index_of(self, item: str, index: int, count: int, /) -> int: ...
    def index_of(self, item: str, index: int = ..., count: int = ..., /) -> int:
        if index is ...:
            index = 0
        if count is ...:
            count = self.__size - index
        self.check_index_range(index, count)
        return _array_index_of(self.__items, item, index, count)

    def insert(self, index: int, item: str) -> None:
        self.check_index_insert(index)
        self.ensure_capacity(self.__size + 1)
        if index < self.__size:
            _copy(self.__items, index, self.__items, index + 1, self.__size - index)
        self.__items[index] = item
        self.__size += 1

    @overload
    def insert_range(self, index: int, array: list[str], /) -> None: ...
    @overload
    def insert_range(self, index: int, list: CharList, /) -> None: ...
    @overload
    def insert_range(self, index: int, array: list[str], count: int, /) -> None: ...
    def insert_range(self, index: int, array: list[str] | CharList, count: int = ..., /) -> None:
        if isinstance(array, CharList):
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
            _copy(self.__items, index, self.__items, index + n, self.__size - index)
        # If we're inserting a CharList into itself, we want to be able to deal with that.
        if self.__items is source:
            # Copy first part of items to insert location
            _copy(self.__items, 0, self.__items, index, index)
            # Copy last part of items back to inserted location
            _copy(self.__items, index + n, self.__items, index * 2, self.__size - index)
        else:
            _copy(source, 0, self.__items, index, n)
        self.__size += n

    @overload
    def last_index_of(self, item: str, /) -> int: ...
    @overload
    def last_index_of(self, item: str, index: int, /) -> int: ...
    @overload
    def last_index_of(self, item: str, index: int, count: int, /) -> int: ...
    def last_index_of(self, item: str, index: int = ..., count: int = ..., /) -> int:
        if index is ...:
            index = self.__size - 1
        if count is ...:
            count = index + 1
        self.check_index(index)
        inverted_index = self.__size - 1 - index  # Invert the index to perform the range check.
        self.check_index_range(inverted_index, count)
        return _array_last_index_of(self.__items, item, index, count)

    def remove(self, item: str) -> bool:
        index = self.index_of(item)
        if index >= 0:
            self.remove_at(index)
            return True
        return False

    def remove_at(self, index: int) -> None:
        self.check_index(index)
        self.__size -= 1
        if index < self.__size:
            _copy(self.__items, index + 1, self.__items, index, self.__size - index)
        self.__items[self.__size] = CharList.__default_value

    def remove_range(self, index: int, count: int) -> None:
        self.check_index_range(index, count)
        if count == 0:
            return
        self.__size -= count
        if index < self.__size:
            _copy(self.__items, index + count, self.__items, index, self.__size - index)
        self.__items[self.__size:self.__size + count] = [CharList.__default_value] * count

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

    @overload
    def sort(self) -> None: ...
    @overload
    def sort(self, index: int, count: int, /) -> None: ...
    def sort(self, index: int = ..., count: int = ..., /) -> None:
        if index is ...:
            index = 0
        if count is ...:
            count = self.__size
        self.check_index_range(index, count)
        self.__items[index:index + count] = sorted(self.__items[index:index + count])

    def to_array(self) -> list[str]:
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

    def __getitem__(self, index: int) -> str:
        self.check_index(index)
        return self.__items[index]

    def __setitem__(self, index: int, value: str) -> None:
        self.check_index(index)
        self.__items[index] = value