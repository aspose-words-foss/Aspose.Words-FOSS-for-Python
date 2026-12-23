from __future__ import annotations
from aspose.words_foss.model.nodes.nodematchers.nodematcher import NodeMatcher
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.revisions.revisionutil import has_revision
else:
    has_revision = _lazy_import(globals(), 'has_revision', 'aspose.words_foss.model.revisions.revisionutil', 'has_revision')


class RevisionNodeMatcher(NodeMatcher):
    def __init__(self) -> None:
        super().__init__()
        self.__parent_node = None

    def is_match(self, node: Node) -> bool:

        if (self.__parent_node is not None) and not (
            (self.__parent_node is node) or node.is_ancestor_node(self.__parent_node)
        ):
            return False

        return has_revision(node)

    @property
    def is_skip_markup_nodes(self) -> bool:
        return False

    @property
    def parent_node(self) -> Node:
        return self.__parent_node

    @parent_node.setter
    def parent_node(self, value: Node) -> None:
        self.__parent_node = value