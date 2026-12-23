from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.navigation.nodetraverser import NodeTraverser
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.sections.section import Section
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.manipulation.nodejoinmode import NodeJoinMode
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    ITrackableNode = _lazy_import(globals(), 'ITrackableNode', 'aspose.words_foss.model.revisions.itrackablenode', 'ITrackableNode')
    NodeJoinMode = _lazy_import(globals(), 'NodeJoinMode', 'aspose.words_foss.model.nodes.manipulation.nodejoinmode', 'NodeJoinMode')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')


class NodeRemover(NodeTraverser):
    def __init__(self, range: NodeRange, joinMode: NodeJoinMode, processBoundBlockAnnotationAsInline: bool) -> None:
        super().__init__(range)
        # The only place where a bookmark range can be removed at the moment is Bookmark.Text setter.
        # Table column bookmark range processing is not provided at the moment.
        if range.is_table_column_bookmark_range:
            raise ArgumentException("Table column bookmark range removal is not supported.", "range")

        self.__join_mode: NodeJoinMode = joinMode
        self.__nodes_to_remove: list[Node] = []
        self.__nodes_to_join: list[CompositeNode] = []
        self.__process_bound_block_annotation_as_inline: bool = processBoundBlockAnnotationAsInline
        self.__is_remove_locked: bool = False

    def add_node_to_remove(self, node: Node) -> None:
        self.__nodes_to_remove.append(node)

    def is_logical_ancestor_of_start_node(self, node: Node) -> bool:
        start_node = self.range.start.node
        return bool(
            self.__process_bound_block_annotation_as_inline
            and nodeutil.is_cross_structure_annotation(start_node)
            and (start_node.next_non_annotation_sibling is node)
            and (start_node.node_level != NodeLevel.Inline)
        )

    @staticmethod
    def join_node_to_next_sibling(removingNode: CompositeNode, nextNode: CompositeNode) -> None:
        # Move annotations that are located between the merged nodes.
        if nextNode.node_level != NodeLevel.Inline:
            nextNode.insert_before(removingNode.next_sibling, nextNode, nextNode.first_child)

        # Do not join a paragraph with a SmartTag. (Fix for TestBookmarksRunner.UnifiedTestDefect4691.)
        if (nextNode.node_type == NodeType.SmartTag) and (removingNode is nextNode.parent_node):
            with SuspendTrackRevisionsDocument(nextNode.document):
                removingNode.insert_before(nextNode.first_child, None, nextNode)

            nextNode.remove()
        else:
            NodeRemover.move_children_and_remove_node(removingNode, nextNode)

    def join_nodes(self, joinMode: NodeJoinMode) -> None:
        if joinMode == NodeJoinMode.DontJoin:
            # Do nothing.
            pass
        elif joinMode == NodeJoinMode.JoinToPreviousSibling:
            self.join_to_previous_sibling()
        elif joinMode == NodeJoinMode.JoinToNextSibling:
            self.join_to_next_sibling()
        else:
            raise ArgumentOutOfRangeException("joinMode")

    @staticmethod
    def join_section_header_footers_to_next_sibling(source: Section, destination: Section) -> None:
        source_header_footers = source.headers_footers.to_array()
        for source_header_footer in source_header_footers:
            destination_header_footer = destination.headers_footers[source_header_footer.header_footer_type]
            if destination_header_footer is not None and not destination_header_footer.is_linked_to_previous:
                continue

            if destination_header_footer is not None:
                destination_header_footer.remove()

            destination.headers_footers.add(source_header_footer)

    @staticmethod
    def join_section_to_next_sibling(removingSection: Section, nextSection: Section) -> None:
        # We join section bodies, headers and footers. And then remove the source section with all its stories.
        source_body = removingSection.body
        destination_body = nextSection.body

        destination_body.insert_before(source_body.first_child, None, destination_body.first_child)
        NodeRemover.join_section_header_footers_to_next_sibling(removingSection, nextSection)

        removingSection.remove()

    def join_to_next_sibling(self) -> None:
        # In mNodesToJoin we have the last paragraph or the last section, then last paragraph.
        # They will be joined with their previous siblings.
        for join_node in self.__nodes_to_join:
            if join_node.node_level != NodeLevel.Inline:
                previous_sibling = join_node.previous_non_annotation_sibling
            else:
                previous_sibling = join_node.previous_sibling

            if join_node.parent_node is None or previous_sibling is None:
                continue

            # Not sure that we need to join with tables.
            if (join_node.node_type == NodeType.Table) or (previous_sibling.node_type == NodeType.Table):
                continue

            # Do not join paragraph with StructuredDocumentTag.
            if join_node.node_type == NodeType.StructuredDocumentTag:
                continue

            # WORDSNET-25105 Do not join OfficeMath.
            if join_node.node_type == NodeType.OfficeMath:
                continue

            # RESILIENCY WORDSNET-4691: make sure the previous sibling is composite,
            # if not join content of source node to the parent of previous sibling.
            if not previous_sibling.is_composite:
                previous_sibling = previous_sibling.parent_node

            if join_node.node_type == NodeType.Section:
                NodeRemover.join_section_to_next_sibling(previous_sibling, join_node)
            else:
                NodeRemover.join_node_to_next_sibling(previous_sibling, join_node)

    def join_to_previous_sibling(self) -> None:
        # In mNodesToJoin we have the last paragraph or the last section, then last paragraph.
        # They will be joined with their previous siblings.
        for source_node in self.__nodes_to_join:
            if source_node.parent_node is None:
                continue

            if source_node.node_level != NodeLevel.Inline:
                prev_sibling = source_node.previous_non_annotation_sibling
            else:
                prev_sibling = source_node.previous_sibling

            if prev_sibling is None:
                continue

            # Not sure that we need to join with tables.
            if (prev_sibling.node_type == NodeType.Table) or (source_node.node_type == NodeType.Table):
                continue

            # WORDSNET-15194 Do not join paragraph with StructuredDocumentTag.
            if prev_sibling.node_type == NodeType.StructuredDocumentTag:
                continue

            # RESILIENCY WORDSNET-4691: make sure the previous sibling is composite,
            # if not join content of source node to the parent of previous sibling.
            if prev_sibling.is_composite:
                insert_after_node = prev_sibling.last_child
            else:
                insert_after_node = prev_sibling
                prev_sibling = prev_sibling.parent_node

            if source_node.node_type == NodeType.Section:
                # We join section bodies and then remove the source section with all its stories.
                destination_section = prev_sibling
                source_section = source_node
                source_body = source_section.body
                destination_body = destination_section.body

                destination_body.insert_after(source_body.first_child, None, destination_body.last_child)

                if source_section.next_sibling is not None:
                    NodeRemover.join_section_header_footers_to_next_sibling(
                        source_section, source_section.next_sibling)
            else:
                composite = prev_sibling
                composite.insert_after(source_node.first_child, None, insert_after_node)

                # Move annotations that are located between merged nodes.
                if source_node.node_level != NodeLevel.Inline:
                    composite.insert_after(
                        source_node.previous_non_annotation_sibling.next_sibling,
                        source_node,
                        insert_after_node)

            source_node.remove()

    def lock_remove(self) -> None:
        self.__is_remove_locked = True

    @staticmethod
    def move_children_and_remove_node(node: CompositeNode, childrenDestination: CompositeNode) -> None:
        document = node.fetch_document()
        use_delete_revision = document.is_track_revisions_enabled and isinstance(node, ITrackableNode)
        if not use_delete_revision:
            with SuspendTrackRevisionsDocument(document):
                childrenDestination.insert_before(node.first_child, None, childrenDestination.first_child)

            node.remove()
        else:
            from aspose.words_foss.model.revisions import revisiontrackingutil
            revisiontrackingutil.add_delete_revision(node, document.edit_session)

    @property
    def nodes_to_remove(self) -> list[Node]:
        return self.__nodes_to_remove

    def on_end_node_ancestor(self) -> None:
        # Last parent node is joined except if start bound is expected to be a child of it.
        # Last section is joined with its previous sibling (more precisely, their bodies are joined),
        # last paragraph is joined with its previous sibling.
        if not self.is_logical_ancestor_of_start_node(self.current_node):
            self.__nodes_to_join.append(self.current_node)

    def on_middle_node_ancestor(self) -> None:
        if self.__is_remove_locked:
            return

        # Middle parent nodes are removed except if start bound is expected to be a child of it.
        if self.is_logical_ancestor_of_start_node(self.current_node):
            deepest_composite = self.current_node
            while True:
                node = deepest_composite.first_non_annotation_child
                if node is not None and node.is_composite and node.node_level != NodeLevel.Inline:
                    deepest_composite = node
                else:
                    break

                # Remove non-first children.
                node = node.next_sibling
                while node is not None:
                    self.add_node_to_remove(node)
                    node = node.next_sibling

            # Remove every child of the deepest composite node.
            node = deepest_composite.first_child
            while node is not None:
                self.add_node_to_remove(node)
                node = node.next_sibling
        else:
            self.add_node_to_remove(self.current_node)

    def on_non_composite_node(self) -> None:
        if self.__is_remove_locked:
            return

        # Child nodes are always removed.
        self.add_node_to_remove(self.current_node)

    @overload
    @staticmethod
    def remove(start: Node, end: Node, /) -> None: ...
    @overload
    @staticmethod
    def remove(start: Node, isRemoveStart: bool, end: Node, isRemoveEnd: bool, /) -> None: ...
    @overload
    @staticmethod
    def remove(start: Node, isRemoveStart: bool, end: Node, isRemoveEnd: bool, joinMode: NodeJoinMode, /) -> None: ...
    @overload
    @staticmethod
    def remove(range: NodeRange, joinMode: NodeJoinMode, processBoundBlockAnnotationAsInline: bool, /) -> None: ...
    @staticmethod
    def remove(start: Node | NodeRange, end: Node | bool | NodeJoinMode, processBoundBlockAnnotationAsInline: Node | bool = ..., isRemoveEnd: bool = ..., joinMode: NodeJoinMode = ..., /) -> None:
        if isinstance(start, NodeRange):
            # remove(range, joinMode, processBoundBlockAnnotationAsInline)
            range_ = start
            join_mode = end
            process_bound_block_annotation_as_inline = processBoundBlockAnnotationAsInline
        elif processBoundBlockAnnotationAsInline is ...:
            # remove(start, end): both ends are removed, nodes joined to the previous sibling.
            range_ = NodeRange(start, True, end, True)
            join_mode = NodeJoinMode.JoinToPreviousSibling
            process_bound_block_annotation_as_inline = False
        else:
            # remove(start, isRemoveStart, end, isRemoveEnd[, joinMode])
            range_ = NodeRange(start, end, processBoundBlockAnnotationAsInline, isRemoveEnd)
            join_mode = NodeJoinMode.JoinToPreviousSibling if joinMode is ... else joinMode
            process_bound_block_annotation_as_inline = False

        remover = NodeRemover(range_, join_mode, process_bound_block_annotation_as_inline)
        remover.remove_core()

    def remove_core(self) -> None:
        self.traverse()
        self.remove_nodes()
        self.join_nodes(self.__join_mode)

    def remove_nodes(self) -> None:
        # Remove everything except last parent nodes, if present.
        for node in self.__nodes_to_remove:
            node.remove()

    @staticmethod
    def remove_same_parent(start: Node, end: Node) -> None:
        if (end is not None) and (end.parent_node is not start.parent_node):
            raise ArgumentException("Start and end nodes must have the same parent.")

        cur_child = start
        while cur_child is not end:
            next_child = cur_child.next_sibling
            cur_child.remove()
            cur_child = next_child

    def unlock_remove(self) -> None:
        self.__is_remove_locked = False