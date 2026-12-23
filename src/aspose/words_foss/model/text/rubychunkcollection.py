from __future__ import annotations

from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.text.rubychunk import RubyChunk
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    RubyChunk = _lazy_import(globals(), 'RubyChunk', 'aspose.words_foss.model.text.rubychunk', 'RubyChunk')


class RubyChunkCollection:
    def __init__(self) -> None:
        self.__items: list[RubyChunk] = []

    def add(self, item: RubyChunk) -> None:
        self.__items.append(item)

    def clear(self) -> None:
        self.__items.clear()

    def clone(self) -> RubyChunkCollection:
        cloned_collection = RubyChunkCollection()
        for chunk in self.__items:
            cloned_chunk = RubyChunk()
            cloned_chunk.Text = chunk.Text
            cloned_chunk.RunPr = attrcollectionextension.clone(chunk.RunPr)
            cloned_collection.add(cloned_chunk)
        return cloned_collection

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator[RubyChunk]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[RubyChunk]:
        return iter(self.get_enumerator())

    @property
    def text(self) -> str:
        sb = StringBuilder()
        for ruby_chunk in self.__items:
            sb.append(ruby_chunk.Text)
        return sb.to_string()

    def __getitem__(self, index: int) -> RubyChunk:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException(
                "index",
                "Index was out of range. Must be non-negative and less than the size of the collection.",
            )
        return self.__items[index]