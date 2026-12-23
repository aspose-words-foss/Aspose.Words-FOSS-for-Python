from __future__ import annotations
from aspose.words_foss.model.nodes.manipulation.inodecopierlistener import INodeCopierListener
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange


class NodeReplacer(INodeCopierListener):
    def __init__(self, *nodeTypes: NodeType) -> None:
        self.__node_types: list[NodeType] = list(nodeTypes)
        self.__clones: list[Node] | None = None

    @property
    def has_clones(self) -> bool:
        return self.__clones is not None

    def collect_clone(self, source: Node, clone: Node) -> None:
        if not self.has_clones:
            self.__clones = []
        self.__clones.append(clone)

    def finalize_replace(self) -> None:
        pass

    def notify_node_cloned(self, source: Node, clone: Node) -> None:
        if source.node_type not in self.__node_types:
            return
        self.collect_clone(source, clone)

    def notify_node_range_copied(self, sourceRange: NodeRange, insertedRange: NodeRange) -> None:
        if not self.has_clones:
            return
        for node in self.__clones:
            self.replace_collected_node(node)
        self.finalize_replace()

    def replace_collected_node(self, node: Node) -> None:
        raise NotImplementedError