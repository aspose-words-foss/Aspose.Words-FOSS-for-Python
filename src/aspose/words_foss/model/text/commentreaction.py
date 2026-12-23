from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.commentreactioninfocollection import CommentReactionInfoCollection
else:
    CommentReactionInfoCollection = _lazy_import(globals(), 'CommentReactionInfoCollection', 'aspose.words_foss.model.text.commentreactioninfocollection', 'CommentReactionInfoCollection')


class CommentReaction:
    def __init__(self) -> None:
        self.__reaction_type: int = 0
        self.reaction_infos = CommentReactionInfoCollection()

    @property
    def reaction_infos(self) -> CommentReactionInfoCollection:
        return self.__reaction_infos

    @reaction_infos.setter
    def reaction_infos(self, value: CommentReactionInfoCollection) -> None:
        self.__reaction_infos = value

    @property
    def reaction_type(self) -> int:
        return self.__reaction_type

    @reaction_type.setter
    def reaction_type(self, value: int) -> None:
        self.__reaction_type = value