from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodecollection import NodeCollection
from aspose.words_foss.model.nodes.nodetype import NodeType

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.drawing.shape import Shape


class ShapeCollection(NodeCollection):
    def __init__(self, parent: "CompositeNode") -> None:
        super().__init__(parent, NodeType.Shape, True)

    def to_array(self) -> "list[Shape]":
        return self.to_list()

    def __getitem__(self, index: int) -> "Shape":
        return super().__getitem__(index)