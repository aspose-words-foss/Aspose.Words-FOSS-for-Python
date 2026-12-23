"""Bookmark, part 1: the members that read and set a bookmark's text."""
from __future__ import annotations

from aspose.foundation.base import debug
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes import annotationutil
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.document import wordutil
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.nodes.manipulation.bookmarksafenoderemover import BookmarkSafeNodeRemover
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.bookmarks.ibookmarknode import IBookmarkNode
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.manipulation.nodejoinmode import NodeJoinMode
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.rangebound import RangeBound
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
else:
    annotationutil = _lazy_import(globals(), 'annotationutil', 'aspose.words_foss.model.nodes', 'annotationutil')
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BookmarkSafeNodeRemover = _lazy_import(globals(), 'BookmarkSafeNodeRemover', 'aspose.words_foss.model.nodes.manipulation.bookmarksafenoderemover', 'BookmarkSafeNodeRemover')
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')
    IBookmarkNode = _lazy_import(globals(), 'IBookmarkNode', 'aspose.words_foss.model.bookmarks.ibookmarknode', 'IBookmarkNode')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    NodeJoinMode = _lazy_import(globals(), 'NodeJoinMode', 'aspose.words_foss.model.nodes.manipulation.nodejoinmode', 'NodeJoinMode')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')


class Bookmark_partial_part_1:
    def get_source_run_pr(self) -> RunPr:
        bookmark_start = self._Bookmark__bookmark_start
        if bookmark_start.node_level != NodeLevel.Inline:
            parent_paragraph = nodeutil.find_next_paragraph(bookmark_start)
            if parent_paragraph is None:
                return RunPr()

            node = parent_paragraph.first_non_markup_descendant
        else:
            parent_paragraph = bookmark_start.get_ancestor(NodeType.Paragraph)
            node = bookmark_start.next_non_markup_node_limited

        while node is not None and not isinstance(node, Inline):
            node = node.next_non_markup_node_limited

        if node is not None:
            return node.run_pr

        return parent_paragraph.paragraph_break_run_pr

    @staticmethod
    def insert_at_displaced_sdt(bookmarkNode: Node, sdt: CompositeNode, asChild: bool) -> None:
        displaced_by = bookmarkNode.displaced_by_custom_xml
        if displaced_by in (DisplacedByType.Next, DisplacedByType.Prev):
            if asChild:
                sdt.insert(bookmarkNode, None, displaced_by == DisplacedByType.Prev)
            else:
                sdt.parent_node.insert(bookmarkNode, sdt, displaced_by == DisplacedByType.Prev)
        else:
            pass

    @staticmethod
    def insert_paragraph(builder: 'DocumentBuilder') -> None:
        from aspose.words_foss.model.revisions import revisionutil

        document = builder.document
        current_paragraph = builder.current_paragraph

        # New paragraph gets a copy of the current paragraph attributes.
        new_para = Paragraph(document, builder.get_para_pr_copy(), builder.get_run_pr_copy())
        revisionutil.remove_edit_revisions(new_para.paragraph_break_run_pr)

        # Add new paragraph node before the current paragraph.
        current_paragraph.insert_previous(new_para)

        # Move nodes before the insertion point to the new paragraph.
        with SuspendTrackRevisionsDocument(document):
            new_para.insert_before(current_paragraph.first_child, builder.current_node, None)

    @staticmethod
    def insert_text(builder: 'DocumentBuilder', text: str) -> None:
        # DocumentBuilder.Write(String) is not used for the entire text as it inserts new paragraphs after the
        # current one, but to mimic MS Word, new paragraphs should be inserted before the current one. Also special
        # processing for revision tracking is needed.

        # Convert CrLf and Lf into Crs.
        normalized_text = wordutil.normalize_to_word(text)

        # Each paragraph break character ends a paragraph: write the text before it, then insert a new paragraph.
        pieces = normalized_text.split(controlchar.ParagraphBreakChar)
        last_index = len(pieces) - 1
        for index, piece in enumerate(pieces):
            if len(piece) > 0:
                builder.write(piece)
            if index < last_index:
                Bookmark_partial_part_1.insert_paragraph(builder)

    def is_bookmark_node_to_skip(self, node: Node) -> bool:
        other_bookmark = node if isinstance(node, IBookmarkNode) else None
        return other_bookmark is not None and not stringutil.equals_ignore_case(self.name, other_bookmark.name)

    @staticmethod
    def is_node_removed(node: Node) -> bool:
        return node.get_ancestor(NodeType.Document) is None

    @staticmethod
    def move_annotations_to_next_paragraph(annotation: Node) -> None:

        # Get interval of annotation nodes in this position.
        previous_non_annotation = annotation.previous_non_annotation_sibling
        if previous_non_annotation is None:
            start_annotation = annotation.parent_node.first_child
        else:
            start_annotation = previous_non_annotation.next_sibling
        next_non_annotation = annotation.next_non_annotation_sibling

        # Find destination node.
        next_node = annotation.next_non_markup_composite_limited
        new_position_node = (
            annotationutil.get_deepest_child(next_node, True) if next_node is not None else None
        )
        if new_position_node is not None:
            # Insert into a composite node (e.g. a paragraph or inline SDT), but not into a shape or comment.
            if new_position_node.is_composite and not nodeutil.is_story_node_type(new_position_node):
                new_position_node.insert_after(start_annotation, next_non_annotation, None)
            else:
                new_position_node.insert_previous(start_annotation, next_non_annotation)

    def prepare_text_insert_position(self) -> Node:
        bookmark_end = self.bookmark_end
        bookmark_start = self.bookmark_start
        insert_position = bookmark_end

        # Move in accordance with DisplacedBy.
        if bookmark_end.displaced_by != DisplacedByType.Unspecified:
            end_bound = annotationutil.get_annotation_range_bound(bookmark_end, False)
            if end_bound is not None:
                end_node = end_bound.node
                is_after_end_node = end_bound.is_node_included

                if end_node is not bookmark_end:
                    need_move_end = (
                        (bookmark_end.displaced_by == DisplacedByType.Next)
                        and (end_bound.displacing_node is not None)
                        and not bookmark_end.is_ancestor_node(end_bound.displacing_node)
                    ) or (
                        (bookmark_end.displaced_by == DisplacedByType.Prev)
                        and (end_bound.displacing_node is not None)
                        and bookmark_end.is_ancestor_node(end_bound.displacing_node)
                    )
                    if need_move_end:
                        end_node.parent_node.insert(bookmark_end, end_node, is_after_end_node)
                        bookmark_end.displaced_by = DisplacedByType.Unspecified
                    else:
                        insert_position = end_bound.node
                        if is_after_end_node:
                            insert_position = insert_position.next_or_parent

        # Move bookmark start for inserting text to be after it.
        start_bound = annotationutil.get_annotation_range_bound(bookmark_start, True)
        if start_bound is not None:
            if start_bound.is_node_included:
                start_node = start_bound.node
            else:
                start_node = start_bound.node.next_or_parent

            need_move_start = insert_position.is_above(start_node) and not start_node.is_ancestor_node(insert_position)
            if not need_move_start and insert_position is start_node:
                need_move_start = (
                    (bookmark_start.displaced_by == DisplacedByType.Prev)
                    and (start_bound.displacing_node is not None)
                    and not bookmark_start.is_ancestor_node(start_bound.displacing_node)
                ) or (
                    (bookmark_start.displaced_by == DisplacedByType.Next)
                    and (start_bound.displacing_node is not None)
                    and bookmark_start.is_ancestor_node(start_bound.displacing_node)
                )

            if need_move_start:
                if insert_position.is_composite:
                    insert_position.append_child(bookmark_start)
                else:
                    insert_position.parent_node.insert(bookmark_start, insert_position, False)

                bookmark_start.displaced_by = DisplacedByType.Unspecified

        # Move to inline level.
        if insert_position.node_type != NodeType.Paragraph and insert_position.node_level != NodeLevel.Inline:
            paragraph = nodeutil.find_next_paragraph(insert_position)
            if paragraph is None:
                story = insert_position.get_story_ancestor(NodeType.Body)
                if story is None:
                    story = insert_position.get_story_ancestor(NodeType.Any)

                if story is not None and story.is_composite:
                    paragraph = Paragraph(bookmark_end.document)
                    if story.can_insert(paragraph):
                        story.append_child(paragraph)
                    else:
                        paragraph = None
            if paragraph is not None:
                paragraph.insert(bookmark_end, None, True)
                bookmark_end.displaced_by = DisplacedByType.Unspecified

        return insert_position

    def restore_removed_start_end(self, startOfRemovedRange: RangeBound, endOfRemovedRange: RangeBound) -> None:
        bookmark_start = self.bookmark_start
        if self.is_node_removed(bookmark_start):
            sdt_node = startOfRemovedRange.displacing_node
            if sdt_node is not None and not self.is_node_removed(sdt_node):
                if sdt_node.node_type == NodeType.StructuredDocumentTag:
                    # StructuredDocumentTag.
                    sdt = sdt_node
                    self.insert_at_displaced_sdt(
                        bookmark_start, sdt, startOfRemovedRange.is_annotation_a_child_of_sdt)
                else:
                    # StructuredDocumentTagRangeStart or StructuredDocumentTagRangeEnd.
                    sdt_node.parent_node.insert(
                        bookmark_start, sdt_node, bookmark_start.displaced_by == DisplacedByType.Prev)
            else:
                if startOfRemovedRange.is_node_included:
                    start_position = startOfRemovedRange.previous_sibling
                else:
                    start_position = startOfRemovedRange.node
                startOfRemovedRange.parent.insert(bookmark_start, start_position, True)

                bookmark_start.displaced_by = DisplacedByType.Unspecified

        bookmark_end = self.bookmark_end
        if self.is_node_removed(bookmark_end):
            sdt_node = endOfRemovedRange.displacing_node
            if sdt_node is not None and not self.is_node_removed(sdt_node):
                if sdt_node.node_type == NodeType.StructuredDocumentTag:
                    # StructuredDocumentTag.
                    sdt = sdt_node
                    self.insert_at_displaced_sdt(
                        bookmark_end, sdt, endOfRemovedRange.is_annotation_a_child_of_sdt)
                else:
                    # StructuredDocumentTagRangeStart or StructuredDocumentTagRangeEnd.
                    sdt_node.parent_node.insert(
                        bookmark_end, sdt_node, bookmark_end.displaced_by == DisplacedByType.Prev)
            else:
                if endOfRemovedRange.is_node_included:
                    end_position = endOfRemovedRange.next_sibling
                else:
                    end_position = endOfRemovedRange.node
                endOfRemovedRange.parent.insert(bookmark_end, end_position, False)

                bookmark_end.displaced_by = DisplacedByType.Unspecified

    def set_text_internal(self, text: str) -> None:
        from aspose.words_foss.model.bookmarks.bookmark import Bookmark
        from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
        from aspose.words_foss.model.revisions import revisionutil

        self.untangle_start()
        self.untangle_end()

        source_run_pr = self.get_source_run_pr()

        start_bound = annotationutil.get_annotation_range_bound(self.bookmark_start, True)
        # If DisplacedBy has incorrect value, just reset it for now.
        if start_bound is None:
            self.bookmark_start.displaced_by = DisplacedByType.Unspecified
            start_bound = annotationutil.get_annotation_range_bound(self.bookmark_start, True)

        end_bound = annotationutil.get_annotation_range_bound(self.bookmark_end, False)
        # If DisplacedBy has incorrect value, just reset it for now.
        if end_bound is None:
            self.bookmark_end.displaced_by = DisplacedByType.Unspecified
            end_bound = annotationutil.get_annotation_range_bound(self.bookmark_end, False)

        insert_position = self.bookmark_end
        node_range = Bookmark.create_node_range(start_bound, end_bound, None)

        if start_bound is not None and end_bound is not None:
            # Position before paragraph equals position at first child of paragraph, so move end into nearest
            # paragraph for correct paragraph removal and merging like in inline bookmarks mode.
            # (Bookmark end is expected to be at inline level at this case in result.)
            # Do the same with all other annotations at this position to prevent them from being removed.
            if (
                end_bound.node is self.bookmark_end
                and self.bookmark_end.displaced_by == DisplacedByType.Unspecified
                and self.bookmark_end.node_level != NodeLevel.Inline
                and end_bound.node.next_non_annotation_sibling is not start_bound.node.next_non_annotation_sibling
            ):
                self.move_annotations_to_next_paragraph(self.bookmark_end)

            remover = BookmarkSafeNodeRemover(node_range, NodeJoinMode.JoinToNextSibling, True)
            remover.remove_core()
            self.restore_removed_start_end(start_bound, end_bound)
            insert_position = self.prepare_text_insert_position()

        # Insert the new text.
        # todo 0 rk document builder does not work with glossary yet
        builder = DocumentBuilder(self.bookmark_start.fetch_document())
        builder.move_to(insert_position)

        source_run_pr = attrcollectionextension.clone(source_run_pr)
        revisionutil.remove_edit_revisions(source_run_pr)
        builder.set_font(source_run_pr, False)

        self.insert_text(builder, text)

    @property
    def text(self) -> str:
        return self.get_text(False)

    @text.setter
    def text(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")

        if self.is_column:
            self.set_column_bookmark_text(value)
        else:
            self.set_text_internal(value)

    def untangle_end(self) -> None:
        cur_node = self.bookmark_end.previous_sibling
        while cur_node is not None and self.is_bookmark_node_to_skip(cur_node):
            cur_node = cur_node.previous_sibling

        if self.bookmark_end.previous_sibling is not cur_node:
            self.bookmark_end.parent_node.insert_after(self.bookmark_end, cur_node)

    def untangle_start(self) -> None:
        bookmark_start = self.bookmark_start
        if bookmark_start is None:
            return

        # Loop forward until we reach end of a parent or a non bookmark node.
        cur_node = bookmark_start.next_sibling
        while cur_node is not None and self.is_bookmark_node_to_skip(cur_node):
            cur_node = cur_node.next_sibling

        # CurNode is now pointing to a first non-bookmark node or end of parent.
        # Move the bookmark start to be just before that node unless it is already there.
        if bookmark_start.next_sibling is not cur_node:
            bookmark_start.parent_node.insert_before(bookmark_start, cur_node)

    # Private members of Bookmark, also reached under their Python class-body names.
    _Bookmark__get_source_run_pr = get_source_run_pr
    _Bookmark__insert_at_displaced_sdt = insert_at_displaced_sdt
    _Bookmark__insert_paragraph = insert_paragraph
    _Bookmark__insert_text = insert_text
    _Bookmark__is_bookmark_node_to_skip = is_bookmark_node_to_skip
    _Bookmark__is_node_removed = is_node_removed
    _Bookmark__move_annotations_to_next_paragraph = move_annotations_to_next_paragraph
    _Bookmark__prepare_text_insert_position = prepare_text_insert_position
    _Bookmark__restore_removed_start_end = restore_removed_start_end
    _Bookmark__set_text_internal = set_text_internal
    _Bookmark__untangle_end = untangle_end
    _Bookmark__untangle_start = untangle_start