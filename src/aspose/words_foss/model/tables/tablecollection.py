from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodecollection import NodeCollection
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes import nodetype
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
else:
    nodetype = _lazy_import(globals(), 'nodetype', 'aspose.words_foss.model.nodes', 'nodetype')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.table import Table


class TableCollection(NodeCollection):
    def __init__(self, parent: CompositeNode) -> None:
        super().__init__(parent, nodetype.NodeType.Table, False)

    def to_array(self) -> list["Table"]:
        return list(self.to_list())

    def __getitem__(self, index: int) -> "Table":
        return super().__getitem__(index)