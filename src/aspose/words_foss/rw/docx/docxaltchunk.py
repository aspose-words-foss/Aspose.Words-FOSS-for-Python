from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document


class DocxAltChunk:
    def __init__(self, referenceParagraph: CompositeNode, referenceNode: Node, altChunkDocument: "Document", importFormatMode: ImportFormatMode, isInline: bool) -> None:
        self.__reference_container: CompositeNode = referenceParagraph
        self.__reference_node: Node = referenceNode
        self.__alt_chunk_document: "Document" = altChunkDocument
        self.__import_format_mode: ImportFormatMode = importFormatMode
        self.__is_inline: bool = isInline

    @property
    def alt_chunk_document(self) -> "Document":
        return self.__alt_chunk_document

    @property
    def import_format_mode(self) -> ImportFormatMode:
        return self.__import_format_mode

    @property
    def is_inline(self) -> bool:
        return self.__is_inline

    @property
    def reference_container(self) -> CompositeNode:
        return self.__reference_container

    @property
    def reference_node(self) -> Node:
        return self.__reference_node