from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodecollection import NodeCollection
from aspose.words_foss.model.nodes.nodetype import NodeType

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.sections.section import Section


class SectionCollection(NodeCollection):
    def __init__(self, parent: CompositeNode) -> None:
        super().__init__(parent, NodeType.Section, False)

    def to_array(self) -> list[Section]:
        from aspose.words_foss.model.sections.section import Section

        return [node for node in self.to_list() if isinstance(node, Section)]

    def __getitem__(self, index: int) -> Section:
        return super().__getitem__(index)