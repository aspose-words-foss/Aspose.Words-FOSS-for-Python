from __future__ import annotations
from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')


class NodeFinder(NodeEnumerator):
    def __init__(self, range: NodeRange, *nodeTypes: NodeType) -> None:
        super().__init__(range)
        self.__node_types: HashSetGeneric[NodeType] = HashSetGeneric(len(nodeTypes))
        for nodeType in nodeTypes:
            self.__node_types.add(nodeType)
        self.__nodes: list[Node] = []

    def find(self) -> list[Node]:
        self.__nodes.clear()
        self.reset()
        while self.move_to_next_node():
            if (self.__node_types.contains(self.current_node.node_type) or self.__node_types.contains(NodeType.Any)) and self.on_node_finding():
                self.__nodes.append(self.current_node)
        return list(self.__nodes)

    @staticmethod
    def find_nodes(range: NodeRange, *nodeTypes: NodeType) -> list[Node]:
        finder = NodeFinder(range, *nodeTypes)
        with finder:
            return finder.find()

    @property
    def nodes(self) -> list[Node]:
        return self.__nodes

    def on_node_finding(self) -> bool:
        return True