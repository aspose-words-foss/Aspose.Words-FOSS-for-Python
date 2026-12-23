from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier
from aspose.words_foss.model.nodes.nodetype import NodeType
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shape import Shape


class ImageResultFieldMergeFormatApplier(IFieldResultFormatApplier):
    def __init__(self, oldResultNodes: list[Node]) -> None:
        self.__old_result_nodes: list[Node] = oldResultNodes

    def apply_format(self, result: NodeRange) -> None:
        old_result_shape = self.get_shape_node(self.__old_result_nodes)
        new_result_shape = self.get_shape_node(result)

        if old_result_shape is not None and new_result_shape is not None:
            new_result_shape.set_width_safe(old_result_shape.width)
            new_result_shape.set_height_safe(old_result_shape.height)

    @staticmethod
    def get_shape_node(range: list[Node]) -> "Shape":
        for node in range:
            if node.node_type == NodeType.Shape:
                return node

        return None