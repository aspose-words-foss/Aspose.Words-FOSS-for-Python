from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node


class CommentIdsRegenerator:
    def __init__(self) -> None:
        self.__cloned_comment_id_map: dict[int, int] = None

    def regenerate_comment_ids(self, node: Node) -> None:
        if (node.node_type != NodeType.Comment and
                node.node_type != NodeType.CommentRangeStart and
                node.node_type != NodeType.CommentRangeEnd):
            return

        if self.__cloned_comment_id_map is None:
            self.__cloned_comment_id_map = {}

        old_id = node.id_internal
        if old_id in self.__cloned_comment_id_map:
            new_id = self.__cloned_comment_id_map[old_id]
        else:
            new_id = node.document.get_next_annotation_id()
            self.__cloned_comment_id_map[old_id] = new_id

        node.id_internal = new_id

        parent_old_id = node.parent_id_internal
        if parent_old_id in self.__cloned_comment_id_map:
            node.parent_id_internal = self.__cloned_comment_id_map[parent_old_id]