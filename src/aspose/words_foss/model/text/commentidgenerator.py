from __future__ import annotations
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.text.comment import Comment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.model.text.commentrangestart import CommentRangeStart
else:
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class CommentIdGenerator(DocumentVisitor):
    def __init__(self) -> None:
        super().__init__()
        self.__max_id: int = -1

    @staticmethod
    def generate(document: DocumentBase) -> int:
        generator = CommentIdGenerator()
        document.accept(generator)
        return generator.__max_id + 1

    def visit_comment_range_end(self, commentRangeEnd: CommentRangeEnd) -> VisitorAction:
        if commentRangeEnd.id > self.__max_id:
            self.__max_id = commentRangeEnd.id
        return VisitorAction.Continue

    def visit_comment_range_start(self, commentRangeStart: CommentRangeStart) -> VisitorAction:
        if commentRangeStart.id > self.__max_id:
            self.__max_id = commentRangeStart.id
        return VisitorAction.Continue

    def visit_comment_start(self, comment: Comment) -> VisitorAction:
        if comment.id > self.__max_id:
            self.__max_id = comment.id
        return VisitorAction.Continue