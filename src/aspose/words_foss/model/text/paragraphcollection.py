from aspose.words_foss.model.nodes.nodecollection import NodeCollection
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.text.paragraph import Paragraph


class ParagraphCollection(NodeCollection):
    def __init__(self, parent: "CompositeNode") -> None:
        super().__init__(parent, NodeType.Paragraph, False)

    def to_array(self) -> list["Paragraph"]:
        return list(self.to_list())

    def __getitem__(self, index: int) -> "Paragraph":
        return super().__getitem__(index)