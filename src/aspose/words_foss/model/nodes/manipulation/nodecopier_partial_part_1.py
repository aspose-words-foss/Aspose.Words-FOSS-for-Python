from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.nodes.navigation.documentpositionmovement import DocumentPositionMovement
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    DocumentPositionMovement = _lazy_import(globals(), 'DocumentPositionMovement', 'aspose.words_foss.model.nodes.navigation.documentpositionmovement', 'DocumentPositionMovement')
    NodeEnumerator = _lazy_import(globals(), 'NodeEnumerator', 'aspose.words_foss.model.nodes.navigation.nodeenumerator', 'NodeEnumerator')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')


class NodeCopier_partial_part_1:
    def clone_and_insert(self, node: Node) -> None:
        from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier

        # WORDSNET-11803 Do not insert paragraph with section break, because extra paragraph already has been inserted in SeparateReferenceNodeWithPageBreak.
        if self._NodeCopier__is_page_break_inserted and NodeCopier.is_section_break_paragraph(node):
            return

        node_to_insert = self.extract_range_node(node, True)
        self.insert_node(node, node_to_insert)

    def clone_and_insert_edge_node_ancestor(self, ancestor: Node) -> None:
        ancestor_to_insert = self.extract_range_node(ancestor, False)
        # Note, that at the moment there is no INodeModifier implementation which can reject wrapping nodes' copying.
        # If this will be changed then the class should be reworked to reject wrapped nodes' copying also for example.

        self.prepare_ancestor_node_insertion(ancestor)
        self.insert_node(ancestor, ancestor_to_insert)
        self._NodeCopier__current_reference_parent_node = ancestor_to_insert

    def copy_middle_node(self, node: Node) -> None:
        # Clone and insert the encountered ancestor node.
        self.prepare_ancestor_node_insertion(node)
        self.clone_and_insert(node)

    def copy_start_node_ancestors(self) -> None:
        from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier

        # SPEED Do not traverse through the range if it is surely unneeded.
        if not self.has_possible_start_node_ancestor_to_copy():
            return

        # Find the top start node ancestor encountered while traversal.
        with NodeCopier.TopStartNodeAncestorFinder(self.range) as finder:
            top_ancestor = finder.get_top_start_node_ancestor()

        # If it is not found then simply return as we deal with a plain node range.
        if top_ancestor is None:
            return

        # Exclude ancestors that are not used as wrappers.
        start_node = self.range.start.node
        while (top_ancestor is not start_node) and not NodeCopier.need_copy_edge_node_ancestor(top_ancestor):
            top_ancestor = self.get_top_ancestor_node_below(start_node, top_ancestor)

        # If wrapping is not required, return.
        if top_ancestor is start_node:
            return

        # Include ancestors to perform additional wrapping if needed.
        while self.need_wrap_edge_node_ancestor_by_parent(top_ancestor):
            top_ancestor = top_ancestor.parent_node

        # Insert valid wrapping ancestors from the top to the bottom.
        ancestor = top_ancestor
        while (ancestor is not start_node) and self.is_range_node_valid(ancestor):
            self.clone_and_insert_edge_node_ancestor(ancestor)
            ancestor = self.get_top_ancestor_node_below(start_node, ancestor)

        self._NodeCopier__top_start_node_ancestor = top_ancestor

    @overload
    def find_valid_reference_node(self) -> Node: ...

    @overload
    def find_valid_reference_node(self, sourceNode: Node, /) -> Node: ...

    def find_valid_reference_node(self, sourceNode: Node = ..., /) -> Node:
        if sourceNode is ...:
            # Node sourceNode = (CurrentNode != null) ? CurrentNode : Range.Start.Node;
            if self.current_node is not None:
                sourceNode = self.current_node
            else:
                sourceNode = self.range.start.node

        if self._NodeCopier__current_reference_node is None:
            self._NodeCopier__current_reference_node = self._NodeCopier__reference_node

        if sourceNode.node_level == self._NodeCopier__current_reference_node.node_level:
            return self._NodeCopier__current_reference_node

        if self.is_current_reference_valid_for_cross_structure_annotation(sourceNode):
            return self._NodeCopier__current_reference_node

        if not self._NodeCopier__is_in_last_parent:
            reference_node = self.find_valid_reference_node_above(
                sourceNode, self._NodeCopier__current_reference_node)
            if reference_node is not None:
                return reference_node
            return self.find_valid_reference_node_below(
                sourceNode, self._NodeCopier__current_reference_node)
        else:
            return self.find_valid_reference_node_above(
                sourceNode, self._NodeCopier__reference_node)

    @staticmethod
    def find_valid_reference_node_above(sourceNode: Node, referenceNode: Node) -> Node:
        while (referenceNode is not None) and (referenceNode.node_level != sourceNode.node_level):
            # WORDSNET-24236 Place SDT ranges to appropriate parent.
            if (sourceNode.node_level == NodeLevel.Other) and referenceNode.parent_node.can_insert(sourceNode):
                return referenceNode

            referenceNode = NodeEnumerator.get_valid_parent(referenceNode.parent_node)

        return referenceNode

    @staticmethod
    def find_valid_reference_node_below(sourceNode: Node, referenceNode: Node) -> Node:
        while ((referenceNode is not None) and referenceNode.is_composite
               and (referenceNode.node_level != sourceNode.node_level)):
            referenceNode = NodeEnumerator.get_valid_child(referenceNode.last_child)

        return referenceNode

    @staticmethod
    def get_top_ancestor_node_below(descendant: Node, topAncestor: Node) -> Node:
        node = descendant
        while node.parent_node is not topAncestor:
            node = node.parent_node

        return node

    def has_possible_start_node_ancestor_to_copy(self) -> bool:
        from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier

        ancestor = self.range.start.node
        while ancestor is not None:
            if NodeCopier.need_copy_edge_node_ancestor(ancestor):
                return True
            ancestor = ancestor.parent_node

        return False

    def insert_child_node(self, nodeToInsert: Node) -> None:
        self._NodeCopier__current_reference_parent_node.append_child(nodeToInsert)

    def insert_node(self, sourceNode: Node, nodeToInsert: Node) -> None:
        if nodeToInsert is None:
            return

        if self.has_current_reference_parent_node:
            self.insert_child_node(nodeToInsert)
        elif (self._NodeCopier__current_reference_node is None) or self._NodeCopier__is_in_last_parent:
            self.insert_sibling_node_before(sourceNode, nodeToInsert)
        else:
            self.insert_sibling_node_after(sourceNode, nodeToInsert)

    def insert_sibling_node_after(self, sourceNode: Node, nodeToInsert: Node) -> None:
        self._NodeCopier__current_reference_node = self.find_valid_reference_node(sourceNode)
        self._NodeCopier__current_reference_node = self._NodeCopier__current_reference_node.insert_next(nodeToInsert)

    def insert_sibling_node_before(self, sourceNode: Node, nodeToInsert: Node) -> None:
        is_first_child = (self._NodeCopier__current_reference_node is None)

        self._NodeCopier__current_reference_node = self.find_valid_reference_node(sourceNode)
        self._NodeCopier__current_reference_node.insert_previous(nodeToInsert)

        if is_first_child:
            self._NodeCopier__current_reference_node = nodeToInsert

    @staticmethod
    def is_default_header_footer_content(headerFooter: HeaderFooter) -> bool:
        if not headerFooter.has_child_nodes:
            return False

        if headerFooter.count != 1:
            return False

        paragraph = headerFooter.first_paragraph
        if paragraph is None:
            return False

        return not paragraph.has_child_nodes

    def on_end_node_ancestor(self) -> None:
        from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier

        # Stop traversal if the current node is invalid as all of its descendants are invalid either.
        if not self.is_current_node_valid():
            self.stop_traverse()
            return

        # If the current end node ancestor's descendants should be wrapped by the ancestor,
        # clone and insert it where appropriate.
        if self.has_current_reference_parent_node or NodeCopier.need_copy_edge_node_ancestor(self.current_node):
            self.clone_and_insert_edge_node_ancestor(self.current_node)
            return

        start_node = self.range.start.node
        if not (self.process_bound_block_annotation_as_inline
                and nodeutil.is_cross_structure_annotation(start_node)
                and (start_node.node_level == NodeLevel.Block)
                and (start_node.next_non_annotation_sibling is self.current_node)):
            self.separate_reference_node(self.current_node)

    def on_middle_node_ancestor(self) -> None:
        # Do not process an invalid node.
        if not self.is_current_node_valid():
            return

        if self.need_to_move_to_inline_level():
            # Move to compatible node level (to inline) on start of copying only.
            self._NodeCopier__move_to_inline_level = False

            for node in self.current_node.get_child_nodes(NodeType.Any, False):
                if node.is_composite:
                    self.copy_middle_node(node)
                else:
                    self.clone_and_insert(node)

            self.separate_reference_node(self.current_node)
        else:
            self.copy_middle_node(self.current_node)

    def on_moved(self, movement: DocumentPositionMovement) -> None:
        if self.has_current_reference_parent_node:
            return

        if movement in (DocumentPositionMovement.Above, DocumentPositionMovement.Below):
            self._NodeCopier__current_reference_node = self.find_valid_reference_node()

    def on_non_composite_node(self) -> None:
        self.clone_and_insert(self.current_node)

    def on_start_node_ancestor(self) -> None:
        # Do not process an invalid node.
        if not self.is_current_node_valid():
            return

        # Do not process a start node ancestor if wrapping is not required.
        if not self.has_current_reference_parent_node:
            end_node = self.range.end.node
            if (self.process_bound_block_annotation_as_inline
                    and nodeutil.is_cross_structure_annotation(end_node)
                    and (end_node.previous_non_annotation_sibling is self.current_node)):
                self.separate_reference_node(self.current_node)

            return

        # Set the current reference node for a sibling node if no more wrapping is required.
        self._NodeCopier__current_reference_node = self._NodeCopier__current_reference_parent_node

        # Set the current parent reference node to wrap a sibling node if needed.
        if self.current_node is not self._NodeCopier__top_start_node_ancestor:
            self._NodeCopier__current_reference_parent_node = self._NodeCopier__current_reference_parent_node.parent_node
        else:
            self._NodeCopier__current_reference_parent_node = None

    def prepare_ancestor_node_insertion(self, sourceAncestor: Node) -> None:
        if self.has_current_reference_parent_node:
            return

        node_type = sourceAncestor.node_type
        if node_type in (NodeType.Paragraph, NodeType.Table, NodeType.StructuredDocumentTag):
            if not self.range.is_in_same_ancestor_or_self(NodeType.Section):
                # andrnosk: We should not insert section break if the current node is last child of source section,
                # or it is inline node (!IsComposite - it means that reference node is Field or Bookmark)
                if (sourceAncestor.next_non_annotation_sibling is not None) or not self._NodeCopier__reference_node.is_composite:
                    # The current node is in the middle, and it seems like the end node of source
                    # range is in another section. Insert a section break before the reference node if needed.
                    self.separate_reference_node_with_section_break()
            else:
                # The current node is in the middle, and it seems like the end node of source
                # range is in the same section. Insert a paragraph break before the reference node if needed.
                self.separate_reference_node_with_paragraph_break(sourceAncestor)
        elif node_type == NodeType.Section:
            # The current section is in the middle, insert a section break before the reference node if needed.
            self.separate_reference_node_with_section_break()
        else:
            # Do nothing.
            pass

    def separate_reference_node(self, closedSourceNode: Node) -> None:
        node_type = closedSourceNode.node_type
        if node_type == NodeType.Paragraph:
            self.separate_reference_node_with_paragraph_break(closedSourceNode)
            self._NodeCopier__current_reference_node = self._NodeCopier__reference_node
            self._NodeCopier__current_reference_node = self.find_valid_reference_node()
            self._NodeCopier__is_in_last_parent = True
        elif node_type == NodeType.Section:
            self.separate_reference_node_with_section_break()
            self._NodeCopier__current_reference_node = self._NodeCopier__reference_node
            self._NodeCopier__current_reference_node = self.find_valid_reference_node()
            self._NodeCopier__is_in_last_parent = True
        else:
            # Do nothing.
            pass

    def separate_reference_node_with_page_break(self, insertParagraph: bool) -> None:
        if self._NodeCopier__is_reference_node_separated:
            return

        builder = self._NodeCopier__builder
        builder.move_to(self._NodeCopier__reference_node)

        if insertParagraph:
            builder.insert_paragraph()

        builder.write(controlchar.PageBreak)

        self._NodeCopier__is_reference_node_separated = True
        self._NodeCopier__is_page_break_inserted = True

    def separate_reference_node_with_paragraph_break(self, sourceNode: Node) -> None:
        # andrnosk: do not insert paragraph, if source node type is the same as reference node type,
        # for example inserting run inside paragraph. And also if reference node is the only one run inside paragraph.
        if (self._NodeCopier__is_reference_node_separated
                or (self._NodeCopier__reference_node.node_level == sourceNode.node_level)
                or ((self._NodeCopier__reference_node.node_type == NodeType.Run)
                    and self._NodeCopier__reference_node.is_first_child)):
            return

        builder = self._NodeCopier__builder
        builder.move_to(self._NodeCopier__reference_node)

        # WORDSNET-16519 Workaround. The DocumentBuilder.InsertParagraph loses ParagraphBreakRunPr.
        current_para_break_pr = attrcollectionextension.clone(builder.current_paragraph.paragraph_break_run_pr)
        builder.insert_paragraph()
        builder.current_paragraph.paragraph_break_run_pr = current_para_break_pr

        self.set_start_para_pr(builder.current_paragraph.previous_non_annotation_sibling)

        self._NodeCopier__is_reference_node_separated = True

    def separate_reference_node_with_section_break(self) -> None:
        if self._NodeCopier__reference_node.get_ancestor(NodeType.Body) is None:
            return

        if self._NodeCopier__reference_node.get_ancestor(NodeType.Footnote) is not None:
            # WORDSNET-11803 MS Word does not insert section break inside footnotes. Insert page break instead.
            self.separate_reference_node_with_page_break(True)
            return

        if self._NodeCopier__reference_node.get_ancestor(NodeType.Shape) is not None:
            # WORDSNET-21966 MS Word does not insert section break inside shape. Insert page break instead.
            self.separate_reference_node_with_page_break(False)
            return

        if self._NodeCopier__is_reference_node_separated:
            return

        builder = self._NodeCopier__builder
        builder.move_to(self._NodeCopier__reference_node)

        # We have to detect the section start type of the last source section.
        section = nodeutil.get_ancestor_or_self(self.range.end.node, NodeType.Section)
        section_start = section.page_setup.section_start

        builder.insert_section(section_start)

        if self.prolong_range_start_section_headers_footers:
            start_section = nodeutil.get_ancestor_or_self(self.range.start.node, NodeType.Section)

            if section is not start_section:
                for header_footer in section.headers_footers.to_array():
                    builder.current_section.headers_footers.add(header_footer)

                for header_footer in start_section.headers_footers.to_array():
                    if not self.is_default_header_footer_content(header_footer):
                        section.headers_footers.add(header_footer.clone(True))

        # andrnosk: When we move cursor to paragraph, its placed at the end of paragraph,
        # that is why section break is inserted at the end of paragraph,
        # but we need to insert section break before the paragraph, so move reference paragraph to the next (inserted) section.
        if self._NodeCopier__reference_node.node_type == NodeType.Paragraph:
            builder.current_section.body.prepend_child(self._NodeCopier__reference_node)

        self.set_start_sect_pr()

        # andrnosk: Remove empty paragraph which was created upon inserting new section.
        if not builder.current_paragraph.has_child_nodes:
            builder.current_paragraph.remove()

        self._NodeCopier__is_reference_node_separated = True

    def set_start_sect_pr(self) -> None:
        if not self.use_source_start_ancestor_pr:
            return

        start_section = self._NodeCopier__builder.current_section.previous_sibling
        if start_section is None:
            return

        source_start_section = nodeutil.get_ancestor_or_self(self.range.start.node, NodeType.Section)
        start_section.sect_pr = attrcollectionextension.clone(source_start_section.sect_pr)

        # If the last child of the start section is a paragraph, set its properties either.
        self.set_start_para_pr(start_section.body.last_non_annotation_child)