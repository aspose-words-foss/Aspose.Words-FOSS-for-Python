from __future__ import annotations
from aspose.words_foss.model.fields.fieldbuilder.blocks.ifieldbuildingblock import IFieldBuildingBlock
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.nodes.node import Node


class NodeFieldBuildingBlock(IFieldBuildingBlock):
    def __init__(self, node: Node) -> None:
        self.__node: Node = node

    def build_block(self, documentBuilder: DocumentBuilder) -> None:
        documentBuilder.insert_node(self.__node)