from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodecollection import NodeCollection
from aspose.words_foss.model.nodes.nodetype import NodeType
if TYPE_CHECKING:
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock

if TYPE_CHECKING:
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument


class BuildingBlockCollection(NodeCollection):
    def __init__(self, parent: "GlossaryDocument") -> None:
        super().__init__(parent, NodeType.BuildingBlock, False)

    def to_array(self) -> list[BuildingBlock]:
        return self.to_list()

    def __getitem__(self, index: int) -> BuildingBlock:
        return super().__getitem__(index)