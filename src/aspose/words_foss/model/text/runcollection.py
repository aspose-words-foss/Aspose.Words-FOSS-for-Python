from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodecollection import NodeCollection
from aspose.words_foss.model.nodes.nodetype import NodeType

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.text.run import Run


class RunCollection(NodeCollection):
    def __init__(self, parent: CompositeNode) -> None:
        super().__init__(parent, NodeType.Run, False)

    def to_array(self) -> list[Run]:
        return list(self.to_list())

    def __getitem__(self, index: int) -> Run:
        return super().__getitem__(index)