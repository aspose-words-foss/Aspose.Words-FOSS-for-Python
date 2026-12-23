from __future__ import annotations
from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.formatting.paraattr import ListId
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.sections.section import Section
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    NodeCollection = _lazy_import(globals(), 'NodeCollection', 'aspose.words_foss.model.nodes.nodecollection', 'NodeCollection')


class ImportInfoCollector(INodeCloningListener):
    def __init__(self) -> None:
        super().__init__()
        self.__is_in_body: bool = False
        self.__list_ids: HashSetGeneric[int] = HashSetGeneric()
        self.__src_styles_list_def_ids: HashSetGeneric[int] = None
        self.__src_doc: DocumentBase = None
        self.__body: Body = None
        self.__first_node: Node = None
        self.__last_node: Node = None
        self.__imported_paragraphs: NodeCollection = None
        self.__first_run: Run = None
        self.__has_style_list_in_direct_attrs: bool = False
        self.__is_first_section: bool = False
        self.__is_last_section: bool = False

    @property
    def first_node(self) -> Node:
        if self.__first_node is None and self.__body is not None:
            self.__first_node = self.__body.first_non_annotation_child
        return self.__first_node

    @property
    def first_run(self) -> Run:
        return self.__first_run

    @first_run.setter
    def first_run(self, value: Run) -> None:
        self.__first_run = value

    @property
    def has_lists(self) -> bool:
        return self.__list_ids.count > 0

    @property
    def has_single_list(self) -> bool:
        return self.__list_ids.count == 1

    @property
    def has_style_list_in_direct_attrs(self) -> bool:
        return self.__has_style_list_in_direct_attrs

    @has_style_list_in_direct_attrs.setter
    def has_style_list_in_direct_attrs(self, value: bool) -> None:
        self.__has_style_list_in_direct_attrs = value

    @property
    def imported_paragraphs(self) -> NodeCollection:
        if self.__imported_paragraphs is None and self.__body is not None:
            self.__imported_paragraphs = NodeCollection(self.__body, NodeType.Paragraph, True)
        return self.__imported_paragraphs

    def init(self) -> None:
        self.__is_in_body = False
        self.__body = None
        self.__first_node = None
        self.__last_node = None
        self.__imported_paragraphs = None
        self.__list_ids.clear()

    @property
    def is_first_node_sdt(self) -> bool:
        first = self.first_node
        return first is not None and first.node_type == NodeType.StructuredDocumentTag

    @property
    def is_first_node_table(self) -> bool:
        first = self.first_node
        return first is not None and first.node_type == NodeType.Table

    @property
    def is_first_section(self) -> bool:
        return self.__is_first_section

    @is_first_section.setter
    def is_first_section(self, value: bool) -> None:
        self.__is_first_section = value

    @property
    def is_last_node_sdt(self) -> bool:
        last = self.last_node
        return last is not None and last.node_type == NodeType.StructuredDocumentTag

    @property
    def is_last_section(self) -> bool:
        return self.__is_last_section

    @is_last_section.setter
    def is_last_section(self, value: bool) -> None:
        self.__is_last_section = value

    @property
    def last_node(self) -> Node:
        if self.__last_node is None and self.__body is not None:
            self.__last_node = self.__body.last_non_annotation_child
        return self.__last_node

    def notify_node_cloned(self, source: Node, clone: Node) -> None:
        node_type = clone.node_type
        if node_type == NodeType.Section:
            section: Section = source  # (Section)source
            if self.__src_doc is None:
                self.__src_doc = section.document
            # Initialize at each new section.
            self.init()
            self.is_last_section = section.is_last_section
            self.is_first_section = section.is_first_section
        elif node_type == NodeType.Body:
            body: Body = clone  # (Body)clone
            self.__body = body
            self.__is_in_body = True
        elif node_type == NodeType.HeaderFooter:
            self.__is_in_body = False
        elif node_type == NodeType.Paragraph:
            # WORDSNET-22709 Collect info about used in direct attributes ListDefIds within source document.
            src_para: Paragraph = source  # (Paragraph)source
            if not self.has_style_list_in_direct_attrs:
                src_list_id = src_para.para_pr[ListId]
                if src_list_id is not None:
                    lst = self.__src_doc.lists.get_list_by_list_id(int(src_list_id))
                    if lst is not None and self.src_styles_list_def_ids.contains(lst.list_def_id):
                        self.has_style_list_in_direct_attrs = True

            # We need info about nodes only inside a Body.
            if self.__is_in_body:
                para: Paragraph = clone  # (Paragraph)clone
                list_id = int(para.fetch_para_attr(ListId))
                if list_id != 0:
                    self.__list_ids.add(list_id)
        elif node_type == NodeType.Run:
            if self.first_run is None and self.__is_in_body:
                run: Run = clone  # (Run)clone
                self.first_run = run

    @property
    def src_styles_list_def_ids(self) -> HashSetGeneric[int]:
        if self.__src_styles_list_def_ids is None:
            self.__src_styles_list_def_ids = HashSetGeneric()
            for style in self.__src_doc.styles:
                src_list_id = style.para_pr[ListId]
                if src_list_id is not None:
                    lst = self.__src_doc.lists.get_list_by_list_id(int(src_list_id))
                    if lst is not None and not self.__src_styles_list_def_ids.contains(lst.list_def_id):
                        self.__src_styles_list_def_ids.add(lst.list_def_id)
        return self.__src_styles_list_def_ids