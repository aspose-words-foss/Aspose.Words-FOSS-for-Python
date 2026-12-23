from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.exceptions import IndexOutOfRangeException
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


class TextRange:
    def __init__(self, start: str, end: str, requiredTextsInside: list[str] | None = None) -> None:
        self.__required_texts_inside: list[list[int]] = []
        self.__start_text: list[int] = Encoding.UTF8.get_bytes(start)
        self.__end_text: list[int] = Encoding.UTF8.get_bytes(end)
        if requiredTextsInside is not None:
            for required_text in requiredTextsInside:
                self.__required_texts_inside.append(Encoding.UTF8.get_bytes(required_text))
        self.__start_index: int = -1
        self.__end_index: int = 0

    @staticmethod
    def are_equal_ignore_ascii_case(b1: int, b2: int) -> bool:
        if b1 == b2:
            return True
        if b1 >= ord('A') and b1 <= ord('Z'):
            return (b1 + 32) == b2
        if b1 >= ord('a') and b1 <= ord('z'):
            return (b1 - 32) == b2
        return False

    @property
    def end_index(self) -> int:
        return self.__end_index

    @end_index.setter
    def end_index(self, value: int) -> None:
        self.__end_index = value

    def find(self, input: list[int], startIndex: int) -> bool:
        self.end_index = -1
        self.start_index = TextRange.index_of_ignore_ascii_case(input, self.__start_text, startIndex)
        if self.start_index == -1:
            return False

        for required_text_inside in self.__required_texts_inside:
            required_text_index = TextRange.index_of_ignore_ascii_case(
                input, required_text_inside, self.start_index + len(self.__start_text))
            if required_text_index == -1:
                return False

            end_index = TextRange.index_of_ignore_ascii_case(
                input, self.__end_text, self.start_index + len(self.__start_text), required_text_index)
            if end_index != -1:
                return False

        self.end_index = TextRange.index_of_ignore_ascii_case(
            input, self.__end_text, self.start_index + len(self.__start_text))
        return True

    def find_end(self, input: list[int], startIndex: int) -> bool:
        self.end_index = TextRange.index_of_ignore_ascii_case(input, self.__end_text, startIndex)
        return self.end_index != -1

    @overload
    @staticmethod
    def index_of_ignore_ascii_case(source: list[int], subArray: list[int], sourceStartIndex: int, /) -> int: ...
    @overload
    @staticmethod
    def index_of_ignore_ascii_case(source: list[int], subArray: list[int], sourceStartIndex: int, sourceEndIndex: int, /) -> int: ...
    @staticmethod
    def index_of_ignore_ascii_case(source: list[int], subArray: list[int], sourceStartIndex: int, sourceEndIndex: int = ..., /) -> int:
        if sourceEndIndex is ...:
            sourceEndIndex = len(source)
        end_index = min(len(source) - len(subArray) + 1, sourceEndIndex)
        for i in range(sourceStartIndex, end_index):
            j = 0
            while j < len(subArray):
                if not (0 <= i + j < len(source)):
                    raise IndexOutOfRangeException()
                if not TextRange.are_equal_ignore_ascii_case(source[i + j], subArray[j]):
                    break
                j += 1
            if j == len(subArray):
                return i
        return -1

    def is_before(self, other: TextRange) -> bool:
        if other is None or other.start_index == -1:
            return self.start_index != -1
        if self.start_index == -1:
            return False
        return self.start_index < other.start_index

    @property
    def next_index(self) -> int:
        return 0 if self.end_index == -1 else self.end_index + len(self.__end_text)

    @property
    def start_index(self) -> int:
        return self.__start_index

    @start_index.setter
    def start_index(self, value: int) -> None:
        self.__start_index = value

    def to_string(self) -> str:
        return "{}:{} [{} ... {}]".format(
            self.start_index,
            self.end_index,
            Encoding.UTF8.get_string(self.__start_text),
            Encoding.UTF8.get_string(self.__end_text),
        )

    def __str__(self) -> str:
        return self.to_string()