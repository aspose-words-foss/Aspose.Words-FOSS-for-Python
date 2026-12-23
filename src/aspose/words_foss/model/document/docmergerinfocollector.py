from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.nodes.node import Node
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')

if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag


class DocMergerInfoCollector(INodeCloningListener):
    def __init__(self) -> None:
        self.__core_prop_sdts = HashSetGeneric()
        self.__has_footnotes = False
        self.__has_form_fields = False

    @property
    def core_prop_sdts(self) -> "HashSetGeneric[StructuredDocumentTag]":
        return self.__core_prop_sdts

    @property
    def has_footnotes(self) -> bool:
        return self.__has_footnotes

    @has_footnotes.setter
    def has_footnotes(self, value: bool) -> None:
        self.__has_footnotes = value

    @property
    def has_form_fields(self) -> bool:
        return self.__has_form_fields

    @has_form_fields.setter
    def has_form_fields(self, value: bool) -> None:
        self.__has_form_fields = value

    def notify_node_cloned(self, source: Node, clone: Node) -> None:
        node_type = clone.node_type
        if node_type == NodeType.StructuredDocumentTag:
            sdt = clone
            xml_mapping = sdt.xml_mapping
            if xml_mapping is not None and xml_mapping.is_core_properties:
                self.__core_prop_sdts.add(sdt)
        elif node_type == NodeType.Footnote:
            self.__has_footnotes = True
        elif node_type == NodeType.FormField:
            self.__has_form_fields = True