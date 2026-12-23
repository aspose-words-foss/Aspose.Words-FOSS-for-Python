from __future__ import annotations

import datetime
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.sections.storytype import StoryType
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.comment import Comment
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.model.text.commentrangestart import CommentRangeStart
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.document.visitoraction import VisitorAction


class Comment_partial_part_1:
    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_comment_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_comment_start(self)

    def add_reply(self, author: str, initial: str, dateTime: datetime.datetime, text: str) -> Comment:
        from aspose.words_foss.model.text.comment import Comment
        from aspose.words_foss.model.text.commentidgenerator import CommentIdGenerator
        from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
        from aspose.words_foss.model.text.commentrangefinder import CommentRangeFinder
        from aspose.words_foss.model.text.commentrangestart import CommentRangeStart

        if self.parent_id != Comment.NoParent:
            raise InvalidOperationException("Cannot add a reply to another reply.")

        if self.parent_node is None:
            raise InvalidOperationException("No parent node.")

        comment = Comment(self.document, author, initial, dateTime)
        comment.id_internal = CommentIdGenerator.generate(self.document)
        comment.parent_id = self._Comment__id
        comment.set_text(text)

        # Insert the new reply after the last reply, or after the comment itself if there is none.
        insert_after_node = self
        next_comment = self.next_non_annotation_sibling
        next_comment = next_comment if isinstance(next_comment, Comment) else None
        while next_comment is not None and next_comment.parent_id == self._Comment__id:
            insert_after_node = next_comment
            next_comment = next_comment.next_non_annotation_sibling
            next_comment = next_comment if isinstance(next_comment, Comment) else None

        self.parent_node.insert_after(comment, insert_after_node)

        finder = CommentRangeFinder()
        if finder.find(self.document, self._Comment__id):  # Comment may have no range nodes.
            self.insert_reply_range_start_node(
                finder.range_start, CommentRangeStart(self.document, comment.id))
            self.insert_reply_range_end_node(
                finder.range_end, CommentRangeEnd(self.document, comment.id))

        return comment

    @property
    def ancestor(self) -> Comment:
        from aspose.words_foss.model.text.comment import Comment

        if self.document is None or self.parent_id == Comment.NoParent:
            return None

        # Make simplest implementation for a while.
        for comment in self.document.get_child_nodes(NodeType.Comment, True):
            if comment.id == self.parent_id:
                return comment

        return None

    @property
    def id_internal(self) -> int:
        return self.id

    @id_internal.setter
    def id_internal(self, value: int) -> None:
        self.id = value

    def insert_reply_range_end_node(self, parentRangeEnd: CommentRangeEnd, insertingRangeEnd: CommentRangeEnd) -> None:
        # A range end node of a reply is inserted after the corresponding node of the comment or after
        # the comment node itself if it is the next sibling of the comment range end node. If the comment
        # already has other replies, a range end is inserted after the corresponding nodes of the replies.

        reply_ids = []
        for reply in self.replies:
            if reply.id != insertingRangeEnd.id:
                reply_ids.append(reply.id)

        end = parentRangeEnd
        while end.next_sibling is not None:
            next_node = end.next_sibling

            node_id = -1
            if next_node.node_type == NodeType.CommentRangeEnd:
                node_id = next_node.id
            elif next_node.node_type == NodeType.Comment:
                node_id = next_node.id
            else:
                break

            if node_id in reply_ids or node_id == self._Comment__id:
                end = next_node
            else:
                break
        end.insert_next(insertingRangeEnd)

    def insert_reply_range_start_node(self, parentRangeStart: CommentRangeStart, insertingRangeStart: CommentRangeStart) -> None:
        # A range start node of a reply is inserted after the corresponding node of the comment or after
        # the corresponding node of the last reply if any is present.
        # If commentRangeStart node of the comment has displacedByCustomXml attribute with the 'prev' value,
        # MS Word inserts commentRangeStart node of the reply before the corresponding node of the comment.
        # It is ignored now since we do not read the displacedByCustomXml attribute of the node.

        reply_ids = []
        for reply in self.replies:
            reply_ids.append(reply.id)

        start = parentRangeStart
        while start.next_sibling is not None:
            next_node = start.next_sibling
            if next_node.node_type == NodeType.CommentRangeStart and next_node.id in reply_ids:
                start = next_node
            else:
                break

        start.insert_next(insertingRangeStart)

    @property
    def node_type(self) -> NodeType:
        return NodeType.Comment

    @property
    def parent_id_internal(self) -> int:
        return self.parent_id

    @parent_id_internal.setter
    def parent_id_internal(self, value: int) -> None:
        self.parent_id = value

    def remove_all_replies(self) -> None:
        for reply in self.replies.to_list():
            self.remove_reply(reply)

    def remove_reply(self, reply: Comment) -> None:
        from aspose.words_foss.model.text.commentrangefinder import CommentRangeFinder

        finder = CommentRangeFinder()
        if finder.find(self.document, reply.id):
            finder.range_start.remove()
            finder.range_end.remove()
        reply.remove()

    @property
    def story_type(self) -> StoryType:
        return StoryType.Comments


from inspect import getattr_static as _static

Comment_partial_part_1.add_reply = _api.keywords(_static(Comment_partial_part_1, 'add_reply'), False, [['author', 'initial', 'dateTime', 'text']])
