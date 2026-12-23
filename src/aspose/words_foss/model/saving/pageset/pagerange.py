from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


def _int32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


class PageRange:
    __negative_page_index_message: str = "Page index must be positive."
    __to_less_than_from_message: str = (
        "Index of the last page in range must not be less than the index of the first page."
    )
    __page_count_exceeded: str = (
        "Index of the first page in range must be less than document page count."
    )

    def __init__(self, from_: int, to: int) -> None:
        if from_ < 0:
            raise ArgumentOutOfRangeException("from", self.__negative_page_index_message)

        if to < from_:
            raise ArgumentOutOfRangeException("to", self.__to_less_than_from_message)

        self.__from: int = from_
        self.__to: int = to

    @property
    def count(self) -> int:
        return _int32(self.__to - self.__from + 1)

    @property
    def count_even(self) -> int:
        count_even = (self.__to - self.__from) // 2

        if self.__from % 2 != 0 or self.__to % 2 != 0:
            count_even += 1

        return count_even

    @property
    def count_odd(self) -> int:
        return _int32(self.count - self.count_even)

    @property
    def from_(self) -> int:
        return self.__from

    def initialize(self, documentPageCount: int) -> PageRange:
        if documentPageCount < 1 or documentPageCount == 2147483647:
            raise ArgumentOutOfRangeException("documentPageCount")

        max_page_index = documentPageCount - 1
        from_ = self.__from
        to = self.__to

        if from_ == 2147483647:
            from_ = max_page_index

        if to > max_page_index:
            to = max_page_index

        if from_ > max_page_index:
            raise InvalidOperationException(self.__page_count_exceeded)

        if to < from_:
            raise InvalidOperationException(self.__to_less_than_from_message)

        return PageRange(from_, to)

    @property
    def to(self) -> int:
        return self.__to

    def to_string(self) -> str:
        return f"from {self.__from} to {self.__to}"

    def __str__(self) -> str:
        return self.to_string()