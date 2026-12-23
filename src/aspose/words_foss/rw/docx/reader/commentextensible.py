from __future__ import annotations
import datetime

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.text.commentreactioncollection import CommentReactionCollection


class CommentExtensible:
    def __init__(self, paraId: int, durableId: int) -> None:
        self.__utc_date_time: datetime.datetime = datetime.datetime.min
        self.__para_id: int = 0
        self.__durable_id: int = 0
        self.__is_intelligent_placeholder: bool = False
        self.__reactions: CommentReactionCollection = None
        self.para_id = paraId
        self.durable_id = durableId

    @property
    def durable_id(self) -> int:
        return self.__durable_id

    @durable_id.setter
    def durable_id(self, value: int) -> None:
        self.__durable_id = value

    @property
    def is_intelligent_placeholder(self) -> bool:
        return self.__is_intelligent_placeholder

    @is_intelligent_placeholder.setter
    def is_intelligent_placeholder(self, value: bool) -> None:
        self.__is_intelligent_placeholder = value

    @property
    def para_id(self) -> int:
        return self.__para_id

    @para_id.setter
    def para_id(self, value: int) -> None:
        self.__para_id = value

    @property
    def reactions(self) -> CommentReactionCollection:
        return self.__reactions

    @reactions.setter
    def reactions(self, value: CommentReactionCollection) -> None:
        self.__reactions = value

    @property
    def utc_date_time(self) -> datetime.datetime:
        return self.__utc_date_time

    @utc_date_time.setter
    def utc_date_time(self, value: datetime.datetime) -> None:
        self.__utc_date_time = value