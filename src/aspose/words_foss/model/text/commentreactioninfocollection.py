from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.commentreactioninfo import CommentReactionInfo
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class CommentReactionInfoCollection:
    def __init__(self) -> None:
        self.__reaction_infos: list[CommentReactionInfo] = []

    def add(self, reactionInfo: CommentReactionInfo) -> None:
        self.__reaction_infos.append(reactionInfo)

    @property
    def count(self) -> int:
        return len(self.__reaction_infos)

    def get_enumerator(self) -> Iterator[CommentReactionInfo]:
        return iter(self.__reaction_infos)

    def __iter__(self) -> Iterator[CommentReactionInfo]:
        return iter(self.get_enumerator())

    def __getitem__(self, index: int) -> CommentReactionInfo:
        if not 0 <= index < len(self.__reaction_infos):
            raise ArgumentOutOfRangeException(
                "index",
                "Index was out of range. Must be non-negative and less than the size of the collection.",
            )
        return self.__reaction_infos[index]