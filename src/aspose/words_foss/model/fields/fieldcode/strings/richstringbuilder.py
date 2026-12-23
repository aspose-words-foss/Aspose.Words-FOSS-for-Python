from __future__ import annotations

from typing import overload

from aspose.foundation.common.strings.istringbuilder import IStringBuilder
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.strings.ichar import IChar
    from aspose.foundation.common.strings.istring import IString
    from aspose.words_foss.model.fields.fieldcode.strings.richchar import RichChar
    from aspose.words_foss.model.text.runpr import RunPr
else:
    RichChar = _lazy_import(globals(), 'RichChar', 'aspose.words_foss.model.fields.fieldcode.strings.richchar', 'RichChar')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


def _utf16_units(text: str) -> list[str]:
    # C# counts and indexes UTF-16 code units, so a surrogate is a unit of its own.
    data = text.encode("utf-16-le", "surrogatepass")
    return [data[i:i + 2].decode("utf-16-le", "surrogatepass") for i in range(0, len(data), 2)]


def _index_of_units(haystack: list[str], needle: list[str], start: int) -> int:
    for i in range(start, len(haystack) - len(needle) + 1):
        if haystack[i:i + len(needle)] == needle:
            return i
    return -1


def _check_index(index: int, size: int) -> None:
    if not 0 <= index < size:
        raise IndexError(
            "Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')"
        )


def _insert_units(chars: list[IChar], index: int, text: str, run_pr: RunPr) -> int:
    items = [RichChar(unit, run_pr) for unit in _utf16_units(text)]
    if not items:
        return index
    if not 0 <= index <= len(chars):
        raise IndexError("Index must be within the bounds of the List. (Parameter 'index')")
    chars[index:index] = items
    return index + len(items)


class RichStringBuilder(IStringBuilder):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, s: "RichString", /) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    def __init__(self, s: "RichString | int" = ..., /) -> None:
        self.__chars: list[IChar] = []
        if s is ...:
            return
        if isinstance(s, int):
            if s < 0:
                raise ValueError("Non-negative number required. (Parameter 'capacity')")
            return
        self.append_internal(s)

    @overload
    def append(self, c: IChar, /) -> IStringBuilder: ...
    @overload
    def append(self, c: str, source: IChar, /) -> IStringBuilder: ...
    @overload
    def append(self, c: str, count: int, source: IChar, /) -> IStringBuilder: ...
    @overload
    def append(self, s: IString, /) -> IStringBuilder: ...
    @overload
    def append(self, c: str, runPr: RunPr, /) -> RichStringBuilder: ...
    def append(
        self, c: IChar | str | IString, source: IChar | int | RunPr = ..., source_3: IChar = ..., /
    ) -> IStringBuilder | RichStringBuilder:
        if source is ...:
            return self.append_internal(c)
        if isinstance(source, RunPr):
            for unit in _utf16_units(c):
                self.append_internal(RichChar(unit, source))
            return self
        if source_3 is ...:
            return self.append_internal(c, source)
        return self.append_internal(c, source, source_3)

    @overload
    def append_internal(self, c: RichChar, /) -> RichStringBuilder: ...
    @overload
    def append_internal(self, c: str, source: RichChar, /) -> RichStringBuilder: ...
    @overload
    def append_internal(self, c: str, count: int, source: RichChar, /) -> RichStringBuilder: ...
    @overload
    def append_internal(self, s: "RichString", /) -> RichStringBuilder: ...
    def append_internal(
        self, c: "RichChar | str | RichString", source: RichChar | int = ..., source_3: RichChar = ..., /
    ) -> RichStringBuilder:
        if isinstance(c, str):
            units = _utf16_units(c)
            if source_3 is ...:
                run_pr = self.get_source_run_pr_or_default(source)
                for unit in units:
                    self.append_internal(RichChar(unit, run_pr))
                return self
            run_pr = self.get_source_run_pr_or_default(source_3)
            for _ in range(source):
                for unit in units:
                    self.append_internal(RichChar(unit, run_pr))
            return self
        if isinstance(c, RichChar):
            self.__chars.append(c)
            return self
        for item in c:
            self.append_internal(item)
        return self

    def clear(self) -> None:
        self.__chars.clear()

    def get_internal(self, index: int) -> RichChar:
        _check_index(index, len(self.__chars))
        return self.__chars[index]

    @staticmethod
    def get_source_run_pr_or_default(source: RichChar) -> RunPr:
        return source.run_pr if source is not None else RunPr()

    @overload
    def insert(self, index: int, c: str, source: IChar, /) -> IStringBuilder: ...
    @overload
    def insert(self, index: int, s: str, count: int, sources: list[IChar], /) -> IStringBuilder: ...
    def insert(self, index: int, c: str, source: IChar | int, sources: list[IChar] = ..., /) -> IStringBuilder:
        if sources is not ...:
            return self.insert_internal(index, c, source, sources)
        return self.insert_internal(index, c, source)

    @overload
    def insert_internal(self, index: int, c: str, source: RichChar, /) -> RichStringBuilder: ...
    @overload
    def insert_internal(self, index: int, s: str, count: int, sources: list[IChar], /) -> RichStringBuilder: ...
    def insert_internal(
        self, index: int, c: str, source: RichChar | int = ..., sources: list[IChar] = ..., /
    ) -> RichStringBuilder:
        if sources is not ...:
            for j in range(source):
                source_j = sources[j] if (sources is not None and j < len(sources)) else None
                index = _insert_units(self.__chars, index, c, self.get_source_run_pr_or_default(source_j))
            return self
        index = _insert_units(self.__chars, index, c, self.get_source_run_pr_or_default(source))
        return self

    @property
    def length(self) -> int:
        return len(self.__chars)

    @length.setter
    def length(self, value: int) -> None:
        if value < 0:
            raise IndexError(
                "Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')"
            )
        if len(self.__chars) == value:
            return
        if len(self.__chars) > value:
            del self.__chars[value:]
        else:
            while len(self.__chars) != value:
                self.append_internal(RichChar.NullChar)

    def remove(self, startIndex: int, length: int) -> IStringBuilder:
        return self.remove_internal(startIndex, length)

    def remove_internal(self, startIndex: int, length: int) -> RichStringBuilder:
        if startIndex < 0 or length < 0 or startIndex + length > len(self.__chars):
            raise IndexError("Index and count must refer to a location within the list. (Parameter 'index')")
        del self.__chars[startIndex:startIndex + length]
        return self

    @overload
    def replace(self, oldValue: str, newValue: str, /) -> IStringBuilder: ...
    @overload
    def replace(self, index: int, c: str, source: IChar, /) -> IStringBuilder: ...
    def replace(self, oldValue: str | int, newValue: str, source: IChar = ..., /) -> IStringBuilder:
        if source is ...:
            return self.replace_internal(oldValue, newValue)
        return self.replace_internal(oldValue, newValue, source)

    @overload
    def replace_internal(self, oldValue: str, newValue: str, /) -> RichStringBuilder: ...
    @overload
    def replace_internal(self, index: int, c: str, source: RichChar, /) -> RichStringBuilder: ...
    def replace_internal(self, oldValue: str | int, newValue: str, source: RichChar = ..., /) -> RichStringBuilder:
        if source is not ...:
            index = oldValue
            _check_index(index, len(self.__chars))
            self.__chars[index] = RichChar(newValue, self.get_source_run_pr_or_default(source))
            return self
        if not oldValue:
            return self
        old_units = _utf16_units(oldValue)
        new_length = len(_utf16_units(newValue))
        index = 0
        while True:
            system_string = self.to_rich_string().to_system_string()
            index = _index_of_units(_utf16_units(system_string), old_units, index)
            if index == -1:
                return self
            source_char = self.get_internal(index)
            self.remove_internal(index, len(old_units))
            self.insert_internal(index, newValue, source_char)
            index += new_length

    def set_internal(self, index: int, value: RichChar) -> None:
        _check_index(index, len(self.__chars))
        self.__chars[index] = value

    def to_i_string(self) -> IString:
        return self.to_rich_string()

    def to_rich_string(self) -> "RichString":
        from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString

        return RichString(list(self.__chars))

    def __getitem__(self, index: int) -> IChar:
        return self.get_internal(index)