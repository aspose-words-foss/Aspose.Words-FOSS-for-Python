from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.model.text.commentrangestart import CommentRangeStart


class CommentRangeFinder(DocumentVisitor):
    def __init__(self) -> None:
        super().__init__()
        self.__comment_id: int = 0
        self.__range_start: "CommentRangeStart" = None
        self.__range_end: "CommentRangeEnd" = None

    def find(self, node: Node, commentId: int) -> bool:
        self.__comment_id = commentId

        node.accept(self)

        if (self.__range_start is not None) != (self.__range_end is not None):
            raise InvalidOperationException(f"Wrong comment range (ID = {commentId}).")

        return self.__range_start is not None

    @property
    def range_end(self) -> "CommentRangeEnd":
        return self.__range_end

    @property
    def range_start(self) -> "CommentRangeStart":
        return self.__range_start

    def visit_comment_range_end(self, commentRangeEnd: "CommentRangeEnd") -> VisitorAction:
        if commentRangeEnd.id == self.__comment_id:
            if self.__range_end is not None:
                raise InvalidOperationException(f"Wrong comment range (ID = {self.__comment_id}).")

            self.__range_end = commentRangeEnd
            if self.__range_start is not None:
                return VisitorAction.Stop
        return VisitorAction.Continue

    def visit_comment_range_start(self, commentRangeStart: "CommentRangeStart") -> VisitorAction:
        if commentRangeStart.id == self.__comment_id:
            if self.__range_start is not None:
                raise InvalidOperationException(f"Wrong comment range (ID = {self.__comment_id}).")

            self.__range_start = commentRangeStart
            if self.__range_end is not None:
                return VisitorAction.Stop
        return VisitorAction.Continue