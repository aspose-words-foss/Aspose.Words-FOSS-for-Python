from __future__ import annotations
from aspose.words_foss.model.nodes.nodecollection import NodeCollection
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode


class RowCollection(NodeCollection):
    def __init__(self, parent: CompositeNode) -> None:
        super().__init__(parent, NodeType.Row, False)

    def to_array(self) -> "list[Row]":
        return list(self.to_list())

    def __getitem__(self, index: int) -> "Row":
        return super().__getitem__(index)