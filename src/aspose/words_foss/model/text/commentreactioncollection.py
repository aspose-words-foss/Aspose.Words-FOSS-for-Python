from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.commentreaction import CommentReaction
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class CommentReactionCollection:
    def __init__(self) -> None:
        self.__reactions: list[CommentReaction] = []

    def add(self, reaction: CommentReaction) -> None:
        self.__reactions.append(reaction)

    @property
    def count(self) -> int:
        return len(self.__reactions)

    def get_enumerator(self) -> Iterator[CommentReaction]:
        return iter(self.__reactions)

    def __iter__(self) -> Iterator[CommentReaction]:
        return iter(self.get_enumerator())

    def __getitem__(self, index: int) -> CommentReaction:
        if not 0 <= index < len(self.__reactions):
            raise ArgumentOutOfRangeException("index")
        return self.__reactions[index]