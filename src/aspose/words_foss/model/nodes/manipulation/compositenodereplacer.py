from __future__ import annotations
from aspose.words_foss.model.nodes.manipulation.nodereplacer import NodeReplacer
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node


class CompositeNodeReplacer(NodeReplacer):
    def __init__(self, *nodeTypes: NodeType) -> None:
        super().__init__(*nodeTypes)

    def replace_collected_node(self, node: Node) -> None:
        composite_node = node
        while composite_node.first_child is not None:
            composite_node.insert_previous(composite_node.first_child)
        composite_node.remove()