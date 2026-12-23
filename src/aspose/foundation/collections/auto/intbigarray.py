from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


class IntBigArray:
    # For example, for integer array it will be 4 Kb per block.
    __block_size: int = 1024
    __block_size_log_2: int = 10

    def __init__(self, size: int) -> None:
        if size <= 0:
            raise ArgumentOutOfRangeException("Size must be greater than zero.")

        num_blocks = size // self.__block_size
        if (num_blocks * self.__block_size) < size:
            num_blocks += 1

        self.__length: int = size
        elements: list[list[int]] = []
        for _ in range(num_blocks - 1):
            elements.append([0] * self.__block_size)

        # By making sure to make the last block right sized then we get the range checks
        # for free with the normal array range checks and don't have to add our own
        remainder = size % self.__block_size
        num_elements_in_last_block = remainder if remainder > 0 else self.__block_size
        if num_elements_in_last_block <= 0:
            num_elements_in_last_block = self.__block_size
        elements.append([0] * num_elements_in_last_block)
        self.__elements: list[list[int]] = elements

    @property
    def length(self) -> int:
        return self.__length

    def __getitem__(self, elementNumber: int) -> int:
        block_num = elementNumber >> self.__block_size_log_2
        element_number_in_block = elementNumber & (self.__block_size - 1)
        # A negative index must raise here, as C# does; a Python list would wrap it.
        if not (0 <= block_num < len(self.__elements)):
            raise IndexOutOfRangeException()
        block = self.__elements[block_num]
        if not (0 <= element_number_in_block < len(block)):
            raise IndexOutOfRangeException()
        return block[element_number_in_block]

    def __setitem__(self, elementNumber: int, value: int) -> None:
        block_num = elementNumber >> self.__block_size_log_2
        element_number_in_block = elementNumber & (self.__block_size - 1)
        if not (0 <= block_num < len(self.__elements)):
            raise IndexOutOfRangeException()
        block = self.__elements[block_num]
        if not (0 <= element_number_in_block < len(block)):
            raise IndexOutOfRangeException()
        block[element_number_in_block] = value