from __future__ import annotations
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodecollection import NodeCollection
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode


class CellCollection(NodeCollection):
    def __init__(self, parent: CompositeNode) -> None:
        super().__init__(parent, NodeType.Cell, False)

    @property
    def has_format_revision(self) -> bool:
        for cell in self:
            if cell.cell_pr.has_format_revision:
                return True

        return False

    def to_array(self) -> list[Cell]:
        return list(self.to_list())

    def __getitem__(self, index: int) -> Cell:
        return super().__getitem__(index)