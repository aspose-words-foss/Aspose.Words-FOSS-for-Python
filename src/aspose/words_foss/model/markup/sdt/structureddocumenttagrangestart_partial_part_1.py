from __future__ import annotations
from typing import TYPE_CHECKING

from dotnet.drawing import Color
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
    from aspose.words_foss.model.markup.sdt.sdtappearance import SdtAppearance
else:
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    NodeCollection = _lazy_import(globals(), 'NodeCollection', 'aspose.words_foss.model.nodes.nodecollection', 'NodeCollection')

if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.xmlmapping import XmlMapping


class StructuredDocumentTagRangeStart_partial_part_1:
    def accept(self, visitor: DocumentVisitor) -> bool:
        return Node.visitor_action_to_bool(visitor.visit_structured_document_tag_range_start(self))

    def accept_as_composite_node(self, visitor: DocumentVisitor) -> bool:
        if not self.accept_pseudo_children(visitor):
            return False

        return Node.visitor_action_to_bool(visitor.visit_structured_document_tag_range_start(self))

    @property
    def appearance(self) -> SdtAppearance:
        return self.internal_sdt.appearance

    @appearance.setter
    def appearance(self, value: SdtAppearance) -> None:
        self.internal_sdt.appearance = value

        from aspose.words_foss.model.markup.sdt import sdtcontentupdater
        sdtcontentupdater.update_non_bound_data_content(self.internal_sdt)

    def append_child(self, newChild: Node) -> Node:
        last = self.last_child
        ref_node = last if last is not None else self
        return ref_node.insert_next(newChild)

    @property
    def child_nodes(self) -> NodeCollection:
        return self.get_child_nodes(NodeType.Any, False)

    @property
    def color(self) -> Color:
        return self.internal_sdt.color

    @color.setter
    def color(self, value: Color) -> None:
        self.internal_sdt.color = value

    def get_child_nodes(self, nodeType: NodeType, isDeep: bool) -> NodeCollection:
        from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart

        matcher = StructuredDocumentTagRangeStart.StructuredDocumentTagRangeMatcher(nodeType, self, isDeep)
        return NodeCollection(self.document, matcher, True)

    @property
    def is_showing_placeholder_text(self) -> bool:
        return self.internal_sdt.is_showing_placeholder_text

    @is_showing_placeholder_text.setter
    def is_showing_placeholder_text(self, value: bool) -> None:
        self.internal_sdt.is_showing_placeholder_text = value

    @property
    def last_child(self) -> Node:
        if self.range_end is not None:
            return self.range_end.previous_sibling

        return None

    @property
    def lock_content_control(self) -> bool:
        return self.internal_sdt.lock_content_control

    @lock_content_control.setter
    def lock_content_control(self, value: bool) -> None:
        self.internal_sdt.lock_content_control = value

    @property
    def lock_contents(self) -> bool:
        return self.internal_sdt.lock_contents

    @lock_contents.setter
    def lock_contents(self, value: bool) -> None:
        self.internal_sdt.lock_contents = value

    @property
    def placeholder(self) -> BuildingBlock:
        return self.internal_sdt.placeholder

    @property
    def placeholder_name(self) -> str:
        return self.internal_sdt.placeholder_name

    @placeholder_name.setter
    def placeholder_name(self, value: str) -> None:
        self.internal_sdt.placeholder_name = value

    def remove_all_children(self) -> None:
        # Do not start the removal process without making sure that we can totally complete it.
        range_end = self.range_end
        if range_end is None:
            return

        start_section = self.parent_node.parent_section if self.parent_node is not None else None
        end_section = range_end.parent_node.parent_section if range_end.parent_node is not None else None

        # Do not throw here to better follow CompositeNode pattern (composite node does not need parent to remove its child nodes).
        if start_section is None or end_section is None:
            return

        if start_section is end_section:
            # Just clear content between range nodes if any exists.
            if self.next_sibling is not range_end:
                self.remove_child_range(self.next_sibling, range_end.previous_sibling)
        else:
            # Clear first section content after range end.
            if self.next_sibling is not None:
                self.remove_child_range(self.next_sibling, start_section.body.last_child)

            # Clear end section content before range end.
            if range_end.previous_sibling is not None:
                self.remove_child_range(end_section.body.first_child, range_end.previous_sibling)

            # Move remaining content from first section to end section.
            while start_section.body.has_child_nodes:
                end_section.body.insert_before(start_section.body.first_child, range_end)

            # Remove sections between range nodes including starting section.
            self.remove_child_range(start_section, end_section.previous_sibling)

    @staticmethod
    def remove_child_range(first: Node, last: Node) -> None:

        parent = first.parent_node

        start_index = parent.index_of(first)
        count = parent.index_of(last) - start_index + 1

        for _ in range(count):
            parent.get_child_nodes(NodeType.Any, False).remove_at(start_index)

    def remove_self_only(self) -> None:
        if self.range_end is not None:
            self.range_end.remove()
        self.remove()

    def set_id(self, id: int) -> None:
        self.internal_sdt.set_id(id)

    @property
    def tag(self) -> str:
        return self.internal_sdt.tag

    @tag.setter
    def tag(self, value: str) -> None:
        self.internal_sdt.tag = value

    @property
    def title(self) -> str:
        return self.internal_sdt.title

    @title.setter
    def title(self, value: str) -> None:
        self.internal_sdt.title = value

    @property
    def word_open_xml(self) -> str:
        from aspose.words_foss.rw.docx.writer.opcdocumentfragmentwriter import OpcDocumentFragmentWriter

        writer = OpcDocumentFragmentWriter()
        return writer.save_to_string(self)

    @property
    def word_open_xml_minimal(self) -> str:
        from aspose.words_foss.rw.docx.writer.opcdocumentfragmentwriter import OpcDocumentFragmentWriter

        writer = OpcDocumentFragmentWriter(True)
        return writer.save_to_string(self)

    @property
    def xml_mapping(self) -> 'XmlMapping':
        return self.internal_sdt.xml_mapping


from inspect import getattr_static as _static

StructuredDocumentTagRangeStart_partial_part_1.append_child = _api.keywords(_static(StructuredDocumentTagRangeStart_partial_part_1, 'append_child'), False, [['newChild']])
StructuredDocumentTagRangeStart_partial_part_1.get_child_nodes = _api.keywords(_static(StructuredDocumentTagRangeStart_partial_part_1, 'get_child_nodes'), False, [['nodeType', 'isDeep']])
