from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import IndexOutOfRangeException
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


def _to_units(text: str) -> str:
    # The UTF-16 code units of text, each kept as one character: a character
    # outside the BMP becomes its surrogate pair, as in C#.
    if max(text, default="") <= "\uffff":
        return text
    raw = text.encode("utf-16-le", "surrogatepass")
    return "".join(chr(raw[k] | (raw[k + 1] << 8)) for k in range(0, len(raw), 2))


class ChunkedString:
    def __init__(self, text: str) -> None:
        self.__last_chunk_index: int = 0
        self.__last_chunk_start: int = 0
        self.__chunks: list[str] = []
        self.__length: int = 0

        units = _to_units(text)
        default_chunk_length = 1000

        complete_items = len(units) // default_chunk_length
        complete_items_length = complete_items * default_chunk_length

        for i in range(complete_items):
            self.__chunks.append(
                units[i * default_chunk_length:(i + 1) * default_chunk_length]
            )

        if len(units) - complete_items_length > 0:
            self.__chunks.append(units[complete_items_length:])

        self.length = len(units)

        self.invalidate()

    @property
    def as_string(self) -> str:
        sb = StringBuilder(self.length)
        for chunk in self.__chunks:
            sb.append(chunk)
        return sb.to_string()

    def insert(self, startIndex: int, value: str) -> None:
        units = _to_units(value)
        this_index = startIndex
        for i in range(len(self.__chunks)):
            chunk = self.__chunks[i]
            if this_index <= len(chunk):
                if this_index < 0:
                    raise IndexOutOfRangeException()
                self.__chunks[i] = chunk[:this_index] + units + chunk[this_index:]
                self.length += len(units)
                self.invalidate()
                return
            this_index -= len(chunk)

        raise IndexOutOfRangeException()

    def invalidate(self) -> None:
        self.__last_chunk_index = 0
        self.__last_chunk_start = 0

    @property
    def length(self) -> int:
        return self.__length

    @length.setter
    def length(self, value: int) -> None:
        self.__length = value

    def substring(self, startIndex: int, length: int) -> str:
        if length == 0:
            return ""

        item_index = 0
        chunk_start = 0
        this_index = startIndex

        if self.__last_chunk_start <= this_index:
            item_index = self.__last_chunk_index
            chunk_start = self.__last_chunk_start
            this_index -= self.__last_chunk_start

        i = item_index
        while i < len(self.__chunks):
            chunk = self.__chunks[i]
            if this_index < len(chunk):
                this_length = length

                self.__last_chunk_index = i
                self.__last_chunk_start = chunk_start

                sb = StringBuilder(length)
                if this_index < 0:
                    raise IndexOutOfRangeException()
                while this_length > 0:
                    if i >= len(self.__chunks):
                        raise IndexOutOfRangeException()
                    chunk = self.__chunks[i]
                    part = chunk[this_index:this_index + min(this_length, len(chunk) - this_index)]

                    sb.append(part)

                    this_length -= len(part)
                    this_index = 0
                    i += 1

                return sb.to_string()

            this_index -= len(chunk)
            chunk_start += len(chunk)
            i += 1

        raise IndexOutOfRangeException()

    def __getitem__(self, index: int) -> str:
        item_index = 0
        chunk_start = 0

        if self.__last_chunk_start <= index:
            item_index = self.__last_chunk_index
            chunk_start = self.__last_chunk_start
            index -= self.__last_chunk_start

        for i in range(item_index, len(self.__chunks)):
            chunk = self.__chunks[i]

            if index < len(chunk):
                self.__last_chunk_index = i
                self.__last_chunk_start = chunk_start

                if index < 0:
                    raise IndexOutOfRangeException()
                return chunk[index]

            index -= len(chunk)
            chunk_start += len(chunk)

        raise IndexOutOfRangeException()