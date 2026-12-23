from __future__ import annotations
import base64

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class Base64Splitter:
    __line_length: int = 76

    def __init__(self, data: list[int], index: int, count: int) -> None:
        if index < 0 or count < 0 or index > len(data) - count:
            raise ValueError("offset and length were out of bounds for the array")
        self.__base_64_data: str = base64.b64encode(bytes(data[index:index + count])).decode("ascii")
        self.__cur_pos: int = 0

    @staticmethod
    def convert(data: list[int], separator: str) -> str:
        splitter = Base64Splitter(data, 0, len(data))
        builder = StringBuilder()
        while True:
            builder.append(splitter.get_next())
            if splitter.is_eof:
                break

            builder.append(separator)
        # AM. I found that separator must be written at end otherwise Word fails to read Ink data.
        builder.append(separator)

        return builder.to_string()

    def get_next(self) -> str:
        length = min(self.__line_length, len(self.__base_64_data) - self.__cur_pos)
        result = self.__base_64_data[self.__cur_pos:self.__cur_pos + length]
        self.__cur_pos += length
        return result

    @property
    def is_eof(self) -> bool:
        return self.__cur_pos >= len(self.__base_64_data)