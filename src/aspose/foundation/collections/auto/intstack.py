from __future__ import annotations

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


class IntStack:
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
    def __init__(self, stack: IntStack, /) -> None: ...
    def __init__(self, capacity: int | list[int] | IntStack = ..., /) -> None:
        self.__size = 0
        if capacity is ...:
            self.__items = IntStack.__empty_array
        elif isinstance(capacity, IntStack):
            argumentutil.check_not_null(capacity, "stack")
            self.__size = capacity.__size
            self.__items = capacity.__items[0:self.__size]
        elif isinstance(capacity, int):
            argumentutil.check_non_negative(capacity, "capacity")
            self.__items = [0] * capacity
        else:
            argumentutil.check_not_null(capacity, "array")
            self.__size = len(capacity)
            self.__items = list(capacity)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def check_not_empty(self) -> None:
        if self.__size == 0:
            raise InvalidOperationException("The stack is empty.")

    def clear(self) -> None:
        # Don't need to doc this but we clear the elements so that the gc can reclaim the references.
        for i in range(self.__size):
            self.__items[i] = 0
        self.__size = 0

    def contains(self, item: int) -> bool:
        if self.__size == 0:
            return False
        return item in self.__items[0:self.__size]

    def copy_to(self, array: list[int], arrayIndex: int) -> None:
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
    def equals(self, rhs: IntStack, /) -> bool: ...
    def equals(self, obj: object | IntStack, /) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if type(obj) is not IntStack:
            return False
        if self.count != obj.count:
            return False
        for i in range(self.count):
            if self.__items[i] != obj.__items[i]:
                return False
        return True

    def get_hash_code(self) -> int:
        hash_code = self.count
        for i in range(self.count):
            hash_code = ((hash_code * 397 + self.__items[i] + 2**31) & 0xFFFFFFFF) - 2**31
        return hash_code

    def peek(self) -> int:
        self.check_not_empty()
        return self.__items[self.__size - 1]

    def pop(self) -> int:
        self.check_not_empty()
        self.__size -= 1
        item = self.__items[self.__size]
        self.__items[self.__size] = IntStack.__default_value
        return item

    def push(self, item: int) -> None:
        if self.__size == len(self.__items):
            new_capacity = IntStack.__default_capacity if len(self.__items) == 0 else len(self.__items) * 2
            new_items = [0] * new_capacity
            new_items[0:self.__size] = self.__items[0:self.__size]
            self.__items = new_items
        self.__items[self.__size] = item
        self.__size += 1

    def to_array(self) -> list[int]:
        array = [0] * self.__size
        self.copy_to(array, 0)
        return array

    def trim_excess(self) -> None:
        threshold = int(len(self.__items) * 0.9)
        if self.__size < threshold:
            self.__items = self.__items[0:self.__size]