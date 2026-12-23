from __future__ import annotations

import struct
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class DoubleStack:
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
    def __init__(self, stack: DoubleStack, /) -> None: ...
    def __init__(self, capacity: int | list[float] | DoubleStack = ..., /) -> None:
        self.__items: list[float] = DoubleStack.__empty_array
        self.__size: int = 0
        if capacity is ...:
            return
        if isinstance(capacity, int):
            argumentutil.check_non_negative(capacity, "capacity")
            self.__items = [0.0] * capacity
        elif isinstance(capacity, DoubleStack):
            argumentutil.check_not_null(capacity, "stack")
            self.__size = capacity.__size
            self.__items = capacity.__items[: self.__size]
        else:
            argumentutil.check_not_null(capacity, "array")
            self.__size = len(capacity)
            self.__items = [float(item) for item in capacity]

    def check_not_empty(self) -> None:
        if self.__size == 0:
            raise InvalidOperationException("The stack is empty.")

    def clear(self) -> None:
        for i in range(self.__size):
            self.__items[i] = 0.0
        self.__size = 0

    def contains(self, item: float) -> bool:
        for i in range(self.__size):
            value = self.__items[i]
            if value == item or (value != value and item != item):
                return True
        return False

    def copy_to(self, array: list[float], arrayIndex: int) -> None:
        argumentutil.check_not_null(array, "array")
        argumentutil.check_non_negative(arrayIndex, "arrayIndex")
        if arrayIndex + self.__size > len(array):
            raise ArgumentException("The given array index specifies an invalid offset length.")
        for i in range(self.__size):
            array[i + arrayIndex] = self.__items[self.__size - i - 1]

    @property
    def count(self) -> int:
        return self.__size

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, rhs: DoubleStack, /) -> bool: ...
    def equals(self, obj: object | DoubleStack, /) -> bool:
        if obj is None:
            return False
        if self is obj:
            return True
        if type(obj) is not DoubleStack:
            return False
        rhs = obj
        if self.count != rhs.count:
            return False
        for i in range(self.count):
            if self.__items[i] != rhs.__items[i]:
                return False
        return True

    def get_hash_code(self) -> int:
        hash_code = self.__size
        for i in range(self.__size):
            bits = struct.unpack("<q", struct.pack("<d", self.__items[i]))[0]
            if ((bits - 1) & 0x7FFFFFFFFFFFFFFF) >= 0x7FF0000000000000:
                bits &= 0x7FF0000000000000
            item_hash = (bits & 0xFFFFFFFF) ^ ((bits >> 32) & 0xFFFFFFFF)
            if item_hash >= 0x80000000:
                item_hash -= 0x100000000
            hash_code = (hash_code * 397 + item_hash + 0x80000000) % 0x100000000 - 0x80000000
        return hash_code

    def peek(self) -> float:
        self.check_not_empty()
        return self.__items[self.__size - 1]

    def pop(self) -> float:
        self.check_not_empty()
        self.__size -= 1
        item = self.__items[self.__size]
        self.__items[self.__size] = DoubleStack.__default_value
        return item

    def push(self, item: float) -> None:
        if self.__size == len(self.__items):
            current = len(self.__items)
            new_capacity = DoubleStack.__default_capacity if current == 0 else current * 2
            new_items = [0.0] * new_capacity
            new_items[: self.__size] = self.__items[: self.__size]
            self.__items = new_items
        self.__items[self.__size] = float(item)
        self.__size += 1

    def to_array(self) -> list[float]:
        array = [0.0] * self.__size
        self.copy_to(array, 0)
        return array

    def trim_excess(self) -> None:
        threshold = int(float(len(self.__items)) * 0.9)
        if self.__size < threshold:
            self.__items = self.__items[: self.__size]

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()