from __future__ import annotations
from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nodes.idisplaceablebycustomxml import IDisplaceableByCustomXml
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.sections.story import Story
else:
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    IDisplaceableByCustomXml = _lazy_import(globals(), 'IDisplaceableByCustomXml', 'aspose.words_foss.model.nodes.idisplaceablebycustomxml', 'IDisplaceableByCustomXml')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    Story = _lazy_import(globals(), 'Story', 'aspose.words_foss.model.sections.story', 'Story')


class NrxDocumentReaderBase_partial_part_4:
    def add_child(self, node: Node) -> None:
        cur = self.cur_container
        self.insert_child_after(cur, node, cur.last_child)

    def add_cross_structure_annotation(self, node: Node) -> None:
        if self.cur_container.can_insert(node):
            self.add_child(node)

            # A block level SDT may be started/ended with an annotation, not only with a paragraph.
            if node.node_level != NodeLevel.Inline:
                self.flush_pending_markup(node)

                self.xml_reader.possible_sdt_end = node
        else:
            # WORDSNET-16477 If the node is a bookmark that is displaced by a previous SDT, move it to real position
            # inside the SDT in disabled block bookmarks mode.
            if not self.insert_annotation_displaced_by_previous_sdt(node):
                self._NrxDocumentReaderBase__pending_cross_structure_annotations.append(node)

    def add_pending_block(self, node: Node, pendingBlockDestination: CompositeNode) -> None:
        # The pending blocks are block nodes that are unexpectedly located within another block node in the document
        # being read. pendingBlockDestination is expected to be a correct parent for the pending blocks.
        destination = self._NrxDocumentReaderBase__pending_block_destination
        self._NrxDocumentReaderBase__pending_block_destination = pendingBlockDestination

        self._NrxDocumentReaderBase__pending_blocks.append(node)

    def ensure_body_end(self, body: Body) -> None:
        last_composite = body.last_non_annotation_child
        if (isinstance(last_composite, Paragraph)
                and len(self._NrxDocumentReaderBase__pending_inlines) == 0
                and len(self._NrxDocumentReaderBase__pending_cross_structure_annotations) == 0):
            return

        self.add_and_push_container(Paragraph(body.document))

        self.flush_pending_inlines()
        self.flush_pending_cross_structure_annotations()

        self.pop_container(NodeType.Paragraph)

    def flush_displaced_cross_structure_annotations_on_sdt_end(self, sdt: StructuredDocumentTag) -> None:
        pending = self._NrxDocumentReaderBase__pending_cross_structure_annotations

        # Collect annotations to flush.
        displaced_annotations = []
        for node in pending:
            displaceable_node = node if isinstance(node, IDisplaceableByCustomXml) else None
            if (displaceable_node is not None
                    and displaceable_node.displaced_by_custom_xml == DisplacedByType.Next):
                displaced_annotations.append(node)

        if len(displaced_annotations) == 0:
            return

        # Get paragraph (last) to flush to.
        composite = self.get_last_paragraph_of_sdt(sdt)

        # Flush.
        if composite is not None:
            for node in displaced_annotations:
                composite.append_child(node)
                pending.remove(node)

    def flush_pending_blocks(self) -> None:
        pending_blocks = self._NrxDocumentReaderBase__pending_blocks
        if len(pending_blocks) == 0:
            return

        cur = self.cur_container
        if (cur is not self._NrxDocumentReaderBase__pending_block_destination
                and not isinstance(cur, Story)):
            return

        last_para = cur.get_child(NodeType.Paragraph, -1, False)

        # It seems that Word inserts content of first paragraph into last paragraph and copy formatting.
        if last_para is not None and pending_blocks[0].node_type == NodeType.Paragraph:
            pending_para = pending_blocks[0]
            while pending_para.has_child_nodes:
                last_para.append_child(pending_para.first_child)

            pending_para.para_pr.expand_to(last_para.para_pr)
            pending_para.paragraph_break_run_pr.expand_to(last_para.paragraph_break_run_pr)
            del pending_blocks[0]

        # Other paragraphs is just appended.
        for node in pending_blocks:
            cur.append_child(node)

        pending_blocks.clear()
        self._NrxDocumentReaderBase__pending_block_destination = None

    def flush_pending_cross_structure_annotations(self) -> None:
        if len(self._NrxDocumentReaderBase__pending_cross_structure_annotations) == 0:
            return

        # If current container is paragraph we can flush annotations there,
        # otherwise we try to get a last paragraph inside current container to flush.
        cur = self.cur_container
        para = cur if cur.node_type == NodeType.Paragraph else cur.get_child(NodeType.Paragraph, -1, False)

        self.flush_pending_cross_structure_annotations_core(para)

    def flush_pending_cross_structure_annotations_core(self, para: Paragraph) -> None:
        # WORDSNET-5758 We should make sure that there is paragraph
        # where we can flush pending inline content.
        if para is None:
            para = Paragraph(self.document)
            self.cur_container.append_child(para)

        pending = self._NrxDocumentReaderBase__pending_cross_structure_annotations
        for node in pending:
            self.reset_displaced_by_if_moved_into_sdt(node)

            para.append_child_for_load(node)

        pending.clear()

    def flush_pending_inlines(self) -> None:
        para = self.cur_container
        if not isinstance(para, Paragraph):
            return

        # Return if the current container is a temporary paragraph.
        story = para.get_story_ancestor(NodeType.Any)
        if story is None:
            return

        # WORDSNET-22783 Flush only inlines that can be inserted into current paragraph.
        pending = self._NrxDocumentReaderBase__pending_inlines
        i = 0
        while i < len(pending):
            node = pending[i].inline
            if pending[i].story is story and para.can_insert(node):
                para.append_child(node)
                del pending[i]
            else:
                i += 1

    def flush_pending_paragraphs(self, container: CompositeNode) -> None:
        pending = self._NrxDocumentReaderBase__pending_paragraphs
        if (container is None
                or len(pending) == 0
                or (container.node_type != NodeType.Row and container.node_type != NodeType.Cell)):
            return

        cell_to_flush = container if container.node_type == NodeType.Cell else Cell(container.document)

        for para in pending:
            cell_to_flush.prepend_child(para)

        if cell_to_flush.parent_node is None:
            container.append_child(cell_to_flush)

        pending.clear()

    def insert_annotation_displaced_by_previous_sdt(self, node: Node) -> bool:
        displaceable_node = node if isinstance(node, IDisplaceableByCustomXml) else None
        resolver = self._NrxDocumentReaderBase__markup_resolver
        if (displaceable_node is None
                or displaceable_node.displaced_by_custom_xml != DisplacedByType.Prev
                or resolver.is_in_starting_markup):
            return False

        last = self.cur_container.last_child
        if last is None or last is not resolver.end_node_of_last_markup:
            return False

        composite = self.get_last_paragraph_of_sdt(resolver.last_markup)
        if composite is not None:
            composite.append_child(node)
            # Need to reset DisplacedBy since node place is incorrect for displacing.
            displaceable_node.displaced_by_custom_xml = DisplacedByType.Unspecified
            return True

        return False

    def insert_child_after(self, parent: CompositeNode, newChild: Node, refChild: Node) -> None:
        self.insert_child_core(parent, newChild, refChild, True)

    def insert_child_before(self, parent: CompositeNode, newChild: Node, refChild: Node) -> None:
        self.insert_child_core(parent, newChild, refChild, False)

    def insert_child_core(self, parent: CompositeNode, newChild: Node, refChild: Node, isAfter: bool) -> None:
        # Add the new node to the tree.
        if isAfter:
            # Speed optimization: during load, AppendChildForLoad is used when possible.
            if refChild is parent.last_child:
                parent.append_child_for_load(newChild)
            else:
                parent.insert_after(newChild, refChild)
        else:
            # Quite slow, but not used often. Only for synthesized field nodes.
            parent.insert_before(newChild, refChild)

        # Apply any current delete or insert revision.
        inline = newChild if isinstance(newChild, IInline) else None
        if inline is not None:
            run_pr = inline.run_pr_i_inline
            self.StoryRevisionStack.apply(run_pr, newChild)

    def markup_end(self, sdt: StructuredDocumentTag, node: Node) -> None:
        if sdt.level == MarkupLevel.Inline:
            self.pop_container(sdt.node_type)

        self._NrxDocumentReaderBase__markup_resolver.process_end(sdt, node)

        if sdt.level != MarkupLevel.Inline:
            self.flush_displaced_cross_structure_annotations_on_sdt_end(sdt)

    def pop_container(self, expectedNodeType: NodeType) -> None:
        cur = self.cur_container
        if cur.node_type != expectedNodeType:
            raise InvalidOperationException(
                f"End of node is out of sync. Expected {expectedNodeType.name} but got {cur.node_type.name}.")

        # WORDSNET-19626 Inline content that is a direct child of body is added to the last paragraph of body.
        if (cur.node_type == NodeType.Body
                and (len(self._NrxDocumentReaderBase__pending_inlines) > 0
                     or len(self._NrxDocumentReaderBase__pending_cross_structure_annotations) > 0)):
            self.ensure_body_end(cur)

        self._NrxDocumentReaderBase__cur_container = self._NrxDocumentReaderBase__cur_container.parent_node

    def read_story(self, story: CompositeNode) -> None:
        # Flush pending annotations to the current story before started
        # to read new one (this is the end of previous store).
        self.flush_pending_cross_structure_annotations()

        # Save and restore the current container.
        saved_container = self.cur_container
        self._NrxDocumentReaderBase__cur_container = story

        self._NrxDocumentReaderBase__story_reader.read_children(self)

        # Flush pending annotations to the current story as we finished
        # to read it here (this is the end of current store).
        self.flush_pending_cross_structure_annotations()

        # Restore container.
        self._NrxDocumentReaderBase__cur_container = saved_container

    def reset_displaced_by_if_moved_into_sdt(self, annotationNode: Node) -> None:
        displaceable_annotation_node = annotationNode if isinstance(annotationNode, IDisplaceableByCustomXml) else None

        if (displaceable_annotation_node is None
                or not self._NrxDocumentReaderBase__markup_resolver.is_in_starting_markup):
            return

        displaceable_annotation_node.displaced_by_custom_xml = DisplacedByType.Unspecified

    def start_new_section(self) -> None:
        # End current section.
        self.pop_container(NodeType.Body)
        self.pop_container(NodeType.Section)

        # Start new section.
        self.add_and_push_container(Section(self.document))
        self.add_and_push_container(Body(self.document))

    @property
    def xml_reader(self) -> NrxXmlReader:
        raise NotImplementedError