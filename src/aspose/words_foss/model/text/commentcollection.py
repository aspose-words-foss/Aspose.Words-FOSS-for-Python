from __future__ import annotations
from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.nodes.nodecollection import NodeCollection
from aspose.words_foss.model.nodes.nodematchers.nodematcher import NodeMatcher
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.nodes.node import Node


class CommentCollection(NodeCollection):

    class CommentReplyMatcher(NodeMatcher):

        def __init__(self, parentComment: Comment) -> None:
            self.__parent_comment: Comment = parentComment

        def is_match(self, node: Node) -> bool:
            if node.node_type != NodeType.Comment:
                return False

            comment: Comment = node
            return comment.parent_id == self.__parent_comment.id

        @property
        def is_skip_markup_nodes(self) -> bool:
            return True

    def __init__(self, doc: DocumentBase, parentComment: Comment) -> None:
        super().__init__(doc, CommentCollection.CommentReplyMatcher(parentComment), True)

    def __getitem__(self, index: int) -> Comment:
        return super().__getitem__(index)


from inspect import getattr_static as _static

CommentCollection.__init__ = _api.keywords(_static(CommentCollection, '__init__'), False, [['doc', 'parentComment']])
