from __future__ import annotations

import unicodedata
from typing import TYPE_CHECKING, Iterator, overload

from aspose.foundation.common.strings.istring import IString
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder import RichStringBuilder
    from aspose.words_foss.model.fields.fieldcode.strings.richstringchunk import RichStringChunk
    from aspose.words_foss.model.text.runpr import RunPr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    AttrCollection = _lazy_import(globals(), 'AttrCollection', 'aspose.words_foss.model.formatting.attrcollection', 'AttrCollection')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    RichStringBuilder = _lazy_import(globals(), 'RichStringBuilder', 'aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder', 'RichStringBuilder')
    RichStringChunk = _lazy_import(globals(), 'RichStringChunk', 'aspose.words_foss.model.fields.fieldcode.strings.richstringchunk', 'RichStringChunk')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')

if TYPE_CHECKING:
    from aspose.foundation.common.strings.ichar import IChar
    from aspose.words_foss.model.fields.fieldcode.strings.richchar import RichChar


def _is_white_space(c: str) -> bool:
    if c in (" ", "\t", "\n", "\v", "\f", "\r", "\x85", "\xa0"):
        return True
    return unicodedata.category(c) in ("Zs", "Zl", "Zp")


class RichString(IString):
    Empty: RichString

    @overload
    def __init__(self, chars: list[IChar], /) -> None: ...
    @overload
    def __init__(self, *chars: RichChar) -> None: ...
    def __init__(self, *chars: list[IChar] | RichChar) -> None:
        if len(chars) == 1 and isinstance(chars[0], list):
            items = list(chars[0])
        else:
            items = list(chars)
        self.__chars: list[IChar] = items
        self.__system_string: str | None = None
        self.__chunks: list[RichStringChunk] | None = None

    @classmethod
    def _static_init(cls) -> None:
        cls.Empty = RichString()

    @overload
    @staticmethod
    def create_from_string(srcString: str, runPr: RunPr, /) -> RichString: ...
    @overload
    @staticmethod
    def create_from_string(srcString: str, /) -> RichString: ...
    @staticmethod
    def create_from_string(srcString: str, runPr: RunPr = ..., /) -> RichString:
        if srcString is None:
            return None
        if runPr is ...:
            runPr = RunPr()
        builder = RichStringBuilder(len(srcString))
        builder.append(srcString, runPr)
        return builder.to_rich_string()

    def get_enumerator(self) -> Iterator[IChar]:
        return iter(self.__chars)

    def __iter__(self) -> Iterator[IChar]:
        return iter(self.get_enumerator())

    def get_internal(self, index: int) -> RichChar:
        if not 0 <= index < len(self.__chars):
            raise IndexOutOfRangeException()
        return self.__chars[index]

    @overload
    def index_of(self, value: str, /) -> int: ...
    @overload
    def index_of(self, value: str, startIndex: int, /) -> int: ...
    def index_of(self, value: str, startIndex: int = ..., /) -> int:
        text = self.to_system_string()
        if startIndex is ...:
            return text.find(value)
        if startIndex < 0 or startIndex > len(text):
            raise ArgumentOutOfRangeException()
        return text.find(value, startIndex)

    @property
    def length(self) -> int:
        return len(self.__chars)

    def remove(self, startIndex: int, count: int) -> IString:
        return self.remove_internal(startIndex, count)

    def remove_internal(self, startIndex: int, count: int) -> RichString:
        builder = RichStringBuilder(self)
        return builder.remove_internal(startIndex, count).to_rich_string()

    def replace(self, oldValue: str, newValue: str) -> IString:
        return self.replace_internal(oldValue, newValue)

    def replace_internal(self, oldValue: str, newValue: str) -> RichString:
        builder = RichStringBuilder(self)
        return builder.replace_internal(oldValue, newValue).to_rich_string()

    def substring(self, startIndex: int, length: int) -> RichString:
        if startIndex < 0 or length < 0:
            raise ArgumentOutOfRangeException()
        if len(self.__chars) - startIndex < length:
            raise ArgumentException()
        return RichString(self.__chars[startIndex:startIndex + length])

    def to_chunks(self) -> list[RichStringChunk]:
        if self.__chunks is None:
            self.__chunks = []
            builder = StringBuilder()
            run_pr = None
            for ch in self.__chars:
                if run_pr is not None and not AttrCollection.equals(run_pr, ch.run_pr, None):
                    self.__chunks.append(RichStringChunk(builder.to_string(), run_pr))
                    builder.length = 0
                run_pr = ch.run_pr
                builder.append(ch.character)
            self.__chunks.append(RichStringChunk(builder.to_string(), run_pr))
        return list(self.__chunks)

    def to_lower(self) -> IString:
        return self.to_lower_internal()

    def to_lower_internal(self) -> RichString:
        builder = RichStringBuilder(self.length)
        for ch in self.__chars:
            builder.append_internal(ch.to_lower())
        return builder.to_rich_string()

    def to_system_string(self) -> str:
        if self.__system_string is None:
            builder = StringBuilder(len(self.__chars))
            for c in self.__chars:
                builder.append(c.to_system_char())
            self.__system_string = builder.to_string()
        return self.__system_string

    def to_upper(self) -> IString:
        return self.to_upper_internal()

    def to_upper_internal(self) -> RichString:
        builder = RichStringBuilder(self.length)
        for ch in self.__chars:
            builder.append_internal(ch.to_upper())
        return builder.to_rich_string()

    def trim(self) -> RichString:
        if self.length == 0:
            return self

        first_non_white_space_char = -1
        last_non_white_space_char = -1

        for i in range(self.length):
            is_white_space = _is_white_space(self.get_internal(i).character)
            if not is_white_space:
                last_non_white_space_char = i
                if first_non_white_space_char == -1:
                    first_non_white_space_char = i

        if first_non_white_space_char == -1:
            return RichString.Empty

        builder = RichStringBuilder()
        for i in range(first_non_white_space_char, last_non_white_space_char + 1):
            builder.append_internal(self.get_internal(i))
        return builder.to_rich_string()

    def trim_format(self, *attrs: int) -> RichString:
        if len(attrs) == 1 and isinstance(attrs[0], (list, tuple)):
            attrs = tuple(attrs[0])
        builder = RichStringBuilder()
        for ch in self:
            run_pr = attrcollectionextension.clone(ch.run_pr)
            for attr in attrs:
                run_pr.remove(attr)
            builder.append(ch.character, run_pr)
        return builder.to_rich_string()

    def __getitem__(self, index: int) -> IChar:
        return self.get_internal(index)


RichString._static_init()