from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodeutil import can_insert_into_markup_node
    from aspose.words_foss.model.nodes.nodeutil import is_bookmark_node
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.markup.sdt.sdtcombobox import SdtComboBox
    from aspose.words_foss.model.markup.sdt.sdtdropdownlist import SdtDropDownList
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangeend import StructuredDocumentTagRangeEnd
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    CompositeNode = _lazy_import(globals(), 'CompositeNode', 'aspose.words_foss.model.nodes.compositenode', 'CompositeNode')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    can_insert_into_markup_node = _lazy_import(globals(), 'can_insert_into_markup_node', 'aspose.words_foss.model.nodes.nodeutil', 'can_insert_into_markup_node')
    is_bookmark_node = _lazy_import(globals(), 'is_bookmark_node', 'aspose.words_foss.model.nodes.nodeutil', 'is_bookmark_node')
    SdtComboBox = _lazy_import(globals(), 'SdtComboBox', 'aspose.words_foss.model.markup.sdt.sdtcombobox', 'SdtComboBox')
    SdtDropDownList = _lazy_import(globals(), 'SdtDropDownList', 'aspose.words_foss.model.markup.sdt.sdtdropdownlist', 'SdtDropDownList')
    StructuredDocumentTagRangeEnd = _lazy_import(globals(), 'StructuredDocumentTagRangeEnd', 'aspose.words_foss.model.markup.sdt.structureddocumenttagrangeend', 'StructuredDocumentTagRangeEnd')

if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag


class StructuredDocumentTag_partial_part_1:

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_structured_document_tag_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_structured_document_tag_start(self)

    @property
    def can_be_updated(self) -> bool:
        # WORDSNET-20475 Do not update data bound SDT in AlternateContent i.e outside of Document.
        doc = self.get_ancestor(NodeType.Document)
        if doc is None:
            return False

        return self.document.node_type != NodeType.GlossaryDocument

    def can_insert(self, newChild: Node) -> bool:
        return can_insert_into_markup_node(self, newChild)

    @staticmethod
    def check_and_set(value: MarkupLevel, sdtToCheck: 'StructuredDocumentTag', sdt: 'StructuredDocumentTag') -> None:
        for node in sdt.get_child_nodes(NodeType.Any, False):
            if (node.node_type != NodeType.StructuredDocumentTag) and not sdtToCheck.can_insert(node):
                raise InvalidOperationException("Cannot change markup level.")

        sdt._StructuredDocumentTag__level = value

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...

    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag

        lhs = CompositeNode.clone(self, isCloneChildren, cloningListener)

        lhs._StructuredDocumentTag__control_properties = self._StructuredDocumentTag__control_properties.clone()

        # AM. Temporarily make link to parent SDT in simplest way.
        # Later we need to think how it can be refactored.
        if isinstance(lhs._StructuredDocumentTag__control_properties, (SdtDropDownList, SdtComboBox)):
            lhs._StructuredDocumentTag__control_properties.list_items.set_parent_sdt(lhs)

        lhs._StructuredDocumentTag__contents_run_pr = attrcollectionextension.clone(
            self._StructuredDocumentTag__contents_run_pr)
        lhs._StructuredDocumentTag__end_char_run_pr = attrcollectionextension.clone(
            self._StructuredDocumentTag__end_char_run_pr)

        if self._StructuredDocumentTag__placeholder is not None:  # we reuse blocks, not clone.
            lhs._StructuredDocumentTag__placeholder = self._StructuredDocumentTag__placeholder

        if self._StructuredDocumentTag__id != StructuredDocumentTag._StructuredDocumentTag__unused_sdt_id:  # happens during testing
            lhs._StructuredDocumentTag__id = lhs.document.sdt_id_manager.add_unique_id(
                self._StructuredDocumentTag__id)

        lhs._StructuredDocumentTag__xml_mapping = self._StructuredDocumentTag__xml_mapping.clone(lhs)

        lhs._StructuredDocumentTag__contents_font = None  # created on demand

        return lhs

    @property
    def contents_font(self) -> Font:
        if self._StructuredDocumentTag__contents_font is None:
            self._StructuredDocumentTag__contents_font = Font(self, self.document)

        return self._StructuredDocumentTag__contents_font

    @property
    def contents_run_pr(self) -> RunPr:
        return self._StructuredDocumentTag__contents_run_pr

    @contents_run_pr.setter
    def contents_run_pr(self, value: RunPr) -> None:
        self._StructuredDocumentTag__contents_run_pr = value

    @staticmethod
    def convert_outer_sdts_to_ranges(node: Node) -> None:
        outer_sdts = []

        # Collect all STD ancestors in topmost-first order.
        cur_node = node
        while cur_node is not None:
            if cur_node.node_type == NodeType.StructuredDocumentTag:
                outer_sdts.insert(0, cur_node)

            cur_node = cur_node.parent_node

        # And convert them all to ranged SDTs.
        for sdt in outer_sdts:
            sdt.convert_to_range(sdt.last_child, True)

    def convert_to_block(self) -> None:

        parent_paragraph = self.get_ancestor(NodeType.Paragraph)

        # Check if any content before SDT.
        if not self.is_first_or_bookmarks_before(self):
            # Extract part before SDT to separate paragraph.
            before = Paragraph(parent_paragraph.document)
            while not self.is_first_child:
                before.append_child(parent_paragraph.first_child)

            parent_paragraph.insert_previous(before)

        # Check if any content after SDT.
        if not self.is_last_or_bookmarks_after(self):
            # Extract part after SDT to separate paragraph.
            after = parent_paragraph.clone(False)
            while not self.is_last_child:
                after.append_child(self.next_sibling)

            parent_paragraph.insert_next(after)

        # Here we can have only bookmarks before SDT, move them.
        while not self.is_first_child:
            parent_paragraph.insert_previous(parent_paragraph.first_child)

        # Here we can have only bookmarks after SDT, move them.
        node_after = parent_paragraph
        while not self.is_last_child:
            node_after = parent_paragraph.parent_node.insert_after(self.next_sibling, node_after)

        # Change SDT level, we have to remove SDT to do this.
        parent_paragraph.insert_after(self.first_child, None, None)
        self.remove()
        self.set_level(MarkupLevel.Block)

        parent_paragraph.insert_previous(self)
        self.append_child(parent_paragraph)

    def convert_to_range(self, refRangeEnd: Node, isAfter: bool) -> 'StructuredDocumentTagRangeStart':
        from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart

        range_start = StructuredDocumentTagRangeStart(self.document, self)

        # Insert range right after original SDT.
        self.parent_node.insert_after(range_start, self)

        # Move out content of original SDT.
        ref_node = range_start
        while self.get_child_nodes(NodeType.Any, False).count > 0:
            ref_node = ref_node.insert_next(self.first_child)

        # Now original SDT can be removed from document tree.
        self.remove()

        range_end = StructuredDocumentTagRangeEnd(range_start.document, range_start.id)
        refRangeEnd.parent_node.insert(range_end, refRangeEnd, isAfter)

        return range_start

    @property
    def end_character_run_pr(self) -> RunPr:
        return self._StructuredDocumentTag__end_char_run_pr

    @end_character_run_pr.setter
    def end_character_run_pr(self, value: RunPr) -> None:
        self._StructuredDocumentTag__end_char_run_pr = value

    def ensure_correct_last_child(self) -> None:
        last_child = self.last_non_annotation_child

        # WORDSNET-18147 A rare case when a SDT content's last child is a specific table.
        if (last_child is not None) and (last_child.node_type == NodeType.Table):
            table = last_child

            if ((table.rows.count > 0) and (table.last_row.cells.count == 1) and
                    table.last_row.first_cell.cell_pr.is_merged_to_previous):
                self.append_child(Paragraph(self.document))

    @property
    def id(self) -> int:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag

        return self._StructuredDocumentTag__id

    @staticmethod
    def is_first_or_bookmarks_before(sdt: 'StructuredDocumentTag') -> bool:
        if sdt.is_first_child:
            return True

        node = sdt.previous_sibling
        while node is not None:
            if not is_bookmark_node(node):
                return False

            node = node.previous_sibling

        return True

    @staticmethod
    def is_last_or_bookmarks_after(sdt: 'StructuredDocumentTag') -> bool:
        if sdt.is_last_child:
            return True

        node = sdt.next_sibling
        while node is not None:
            if not is_bookmark_node(node):
                return False

            node = node.next_sibling

        return True

    @property
    def is_multi_section(self) -> bool:
        return False

    @staticmethod
    def is_range_valid(rangeStart: Node, rangeEnd: Node) -> bool:
        # Make severe restrictions for range location for a while. Later we can weaken it if needed.

        if rangeStart.parent_node.node_type != NodeType.Body:
            return False

        if rangeEnd.parent_node.node_type != NodeType.Body:
            return False

        return True

    @property
    def level(self) -> MarkupLevel:
        return self._StructuredDocumentTag__level

    @property
    def level_i_markup_node(self) -> MarkupLevel:
        return self.level

    @property
    def node(self) -> Node:
        return self

    @property
    def node_type(self) -> NodeType:
        return NodeType.StructuredDocumentTag

    def set_id(self, id: int) -> None:
        self._StructuredDocumentTag__id = self.document.sdt_id_manager.add_unique_id(id)

    def set_id_explicitly(self, id: int) -> None:
        self._StructuredDocumentTag__id = id

    def set_level(self, value: MarkupLevel) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag

        sdt_to_check = StructuredDocumentTag(self.document, value)
        if (self.parent_node is not None) and not self.parent_node.can_insert(sdt_to_check):
            raise InvalidOperationException("Cannot change markup level.")

        nodes = self.get_child_nodes(NodeType.StructuredDocumentTag, True)

        for sdt in nodes:
            self.check_and_set(value, sdt_to_check, sdt)

        # The same for this node.
        self.check_and_set(value, sdt_to_check, self)

    def update_id(self) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag

        if self._StructuredDocumentTag__id == StructuredDocumentTag._StructuredDocumentTag__unused_sdt_id:
            self._StructuredDocumentTag__id = self.document.sdt_id_manager.get_unique_id()


from inspect import getattr_static as _static

StructuredDocumentTag_partial_part_1.clone = _api.keywords(_static(StructuredDocumentTag_partial_part_1, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
