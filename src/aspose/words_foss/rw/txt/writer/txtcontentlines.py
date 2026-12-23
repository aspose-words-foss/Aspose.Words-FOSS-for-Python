from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class TxtContentLines:
    def __init__(self) -> None:
        self.__current_line_index: int = 0
        self.__lines: list[StringBuilder] = []

    def clear(self) -> None:
        self.__current_line_index = 0
        self.__lines.clear()

    @property
    def count(self) -> int:
        return len(self.__lines)

    @property
    def current_line(self) -> StringBuilder:
        lines_to_add = self.__current_line_index - len(self.__lines) + 1
        for _ in range(lines_to_add):
            self.__lines.append(StringBuilder())
        return self[self.__current_line_index]

    @property
    def current_line_index(self) -> int:
        return self.__current_line_index

    @current_line_index.setter
    def current_line_index(self, value: int) -> None:
        self.__current_line_index = value

    @property
    def max_length(self) -> int:
        max_length = 0
        for line in self.__lines:
            max_length = max(max_length, line.length)
        return max_length

    def new_line(self) -> None:
        self.__current_line_index += 1

    def __getitem__(self, index: int) -> StringBuilder:
        if not 0 <= index < len(self.__lines):
            raise ArgumentOutOfRangeException()
        return self.__lines[index]