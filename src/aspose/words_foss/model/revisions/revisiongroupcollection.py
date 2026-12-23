from __future__ import annotations
from typing import Iterator, overload

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.story import Story
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.editrevisiontype import EditRevisionType
    from aspose.words_foss.model.revisions.formatrevision import FormatRevision
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.revisions.imovetrackablenode import IMoveTrackableNode
    from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
    from aspose.words_foss.model.revisions.moverevision.moverangestart import MoveRangeStart
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.revisions.moverevisiontype import MoveRevisionType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.revisions.revisionbase import RevisionBase
    from aspose.words_foss.model.revisions.revisiongroup import RevisionGroup
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    EditRevision = _lazy_import(globals(), 'EditRevision', 'aspose.words_foss.model.revisions.editrevision', 'EditRevision')
    EditRevisionType = _lazy_import(globals(), 'EditRevisionType', 'aspose.words_foss.model.revisions.editrevisiontype', 'EditRevisionType')
    FormatRevision = _lazy_import(globals(), 'FormatRevision', 'aspose.words_foss.model.revisions.formatrevision', 'FormatRevision')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    IMoveTrackableNode = _lazy_import(globals(), 'IMoveTrackableNode', 'aspose.words_foss.model.revisions.imovetrackablenode', 'IMoveTrackableNode')
    ITrackableNode = _lazy_import(globals(), 'ITrackableNode', 'aspose.words_foss.model.revisions.itrackablenode', 'ITrackableNode')
    MoveRevision = _lazy_import(globals(), 'MoveRevision', 'aspose.words_foss.model.revisions.moverevision.moverevision', 'MoveRevision')
    MoveRevisionType = _lazy_import(globals(), 'MoveRevisionType', 'aspose.words_foss.model.revisions.moverevisiontype', 'MoveRevisionType')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    RevisionGroup = _lazy_import(globals(), 'RevisionGroup', 'aspose.words_foss.model.revisions.revisiongroup', 'RevisionGroup')
    ShapeBase = _lazy_import(globals(), 'ShapeBase', 'aspose.words_foss.model.drawing.shapebase', 'ShapeBase')


class RevisionGroupCollection:
    __effect_keys: list[int] = [810, 815, 820, 825, 830, 835, 840]
    __ignore_keys: list[int] = [30, 40, 250, 260, 270, 350, 810, 815, 820, 825, 830, 835, 840, 1580]

    def __init__(self, doc: DocumentBase) -> None:
        self.__revision_base_to_group_map: dict[RevisionBase, RevisionGroup] = {}
        self.__items: list[RevisionGroup] = []

        # Collect style definition revisions.
        for style in doc.styles:
            if style.has_revisions:
                revision_group = RevisionGroup(style)
                self.__items.append(revision_group)

        self.collect_edit_revisions(doc, EditRevisionType.Deletion, True)
        self.collect_edit_revisions(doc, EditRevisionType.Insertion, True)
        self.collect_move_revisions(doc)
        self.collect_format_revisions(doc, NodeType.Run)
        self.collect_format_revisions(doc, NodeType.Paragraph)
        self.collect_format_revisions(doc, NodeType.Section)
        self.collect_table_revisions(doc)

        self.collect_extra_edit_revisions(doc)

    @overload
    @staticmethod
    def are_equal(formatRevision1: FormatRevision, formatRevision2: FormatRevision, /) -> bool: ...
    @overload
    @staticmethod
    def are_equal(editRevision1: EditRevision, editRevision2: EditRevision, /) -> bool: ...
    @staticmethod
    def are_equal(formatRevision1: FormatRevision | EditRevision, formatRevision2: FormatRevision | EditRevision, /) -> bool:
        if isinstance(formatRevision1, EditRevision):
            return (formatRevision1.type_ == formatRevision2.type_) and stringutil.equals_ignore_case(
                formatRevision1.author, formatRevision2.author)

        if not stringutil.equals_ignore_case(formatRevision1.author, formatRevision2.author):
            return False

        rev_pr1 = RevisionGroupCollection.theme_collapse_hack(formatRevision1.rev_pr)
        rev_pr2 = RevisionGroupCollection.theme_collapse_hack(formatRevision2.rev_pr)

        if not rev_pr1.equals(rev_pr2, RevisionGroupCollection.__ignore_keys):
            return False

        # There should equality operator for effect attribute values.
        # Postpone for a while and compare presence of these attributes only.
        for effect_key in RevisionGroupCollection.__effect_keys:
            contains1 = rev_pr1.contains(effect_key)
            contains2 = rev_pr2.contains(effect_key)
            if contains1 != contains2:
                return False

        return True

    @staticmethod
    def calculate_list_revision(p: Paragraph) -> ParaPr:
        original_flags = ParaPrExpandFlags.Normal
        final_flags = ParaPrExpandFlags.Revised | ParaPrExpandFlags.RemoveClearTabStops

        original = p.get_expanded_para_pr(original_flags)
        original_inherited = p.get_expanded_para_pr(original_flags | ParaPrExpandFlags.NoDirectFormatting)
        original.remove_equals(original_inherited)

        final_revision = p.get_expanded_para_pr(final_flags)
        final_inherited = p.get_expanded_para_pr(final_flags | ParaPrExpandFlags.NoDirectFormatting)
        final_revision.remove_equals(final_inherited)

        final_revision.remove_equals(original)

        if final_revision.is_explicitly_not_list_item:
            # When paragraph is set to explicitly not list we expand zero left indent and zero first line indent.
            # Remove this to get bare revision changes.
            if final_revision.left_indent == 0:
                final_revision.remove(paraattr.LeftIndent)

            if final_revision.first_line_indent == 0:
                final_revision.remove(paraattr.FirstLineIndent)

        return final_revision

    def collect_edit_revisions(self, doc: Node, type: EditRevisionType, ignoreGroupShapeContent: bool) -> None:
        node = RevisionGroupCollection.deepest_node(doc, ignoreGroupShapeContent)
        while node is not None and node is not doc:
            revision = None
            if isinstance(node, ITrackableNode):
                revision = RevisionGroupCollection.get_edit_revision(node, type)
            if revision is not None:
                node = self.extract_revision_group(node, doc, revision, ignoreGroupShapeContent)
            else:
                node = RevisionGroupCollection.next_node(node, ignoreGroupShapeContent)

    def collect_extra_edit_revisions(self, doc: DocumentBase) -> None:
        # Collect extra revisions from group shapes.
        all_group_shapes = doc.get_child_nodes(NodeType.GroupShape, True).to_list()
        top_group_shapes = []

        # Filter nested group shapes.
        for group_shape in all_group_shapes:
            if RevisionGroupCollection.get_shape_container(group_shape) is group_shape:
                top_group_shapes.append(group_shape)

        for group_shape in top_group_shapes:
            self.collect_edit_revisions(group_shape, EditRevisionType.Insertion, False)
            self.collect_edit_revisions(group_shape, EditRevisionType.Deletion, False)

        # Collect extra revisions from textboxes.
        all_shapes = doc.get_child_nodes(NodeType.Shape, True).to_list()
        top_textboxes = []

        # Filter out nested textboxes.
        for shape in all_shapes:
            if shape.has_textbox and RevisionGroupCollection.get_shape_container(shape) is shape:
                top_textboxes.append(shape)

        for textbox in top_textboxes:
            if textbox.run_pr.has_insert_revision:
                self.collect_edit_revisions(textbox, EditRevisionType.Insertion, False)
            if textbox.run_pr.has_delete_revision:
                self.collect_edit_revisions(textbox, EditRevisionType.Deletion, False)

    def collect_format_revisions(self, doc: DocumentBase, nodeType: NodeType) -> None:
        node = RevisionGroupCollection.deepest_node(doc, False)

        while node is not None:
            pr = RevisionGroupCollection.get_pr(node, nodeType)

            if pr is not None and pr.has_format_revision:
                node = self.extract_revision_group(node, pr.format_revision, nodeType)
            else:
                node = RevisionGroupCollection.next_node(node)

    def collect_move_revisions(self, doc: DocumentBase) -> None:
        # In contrast with edit revision groups, a move group may contain an edit revision group inside, nodes of
        # which have no move revisions. Also, row and cell nodes in a move range may have no revisions. But a move
        # range has a start and end nodes: moveFromRangeStart/moveToRangeStart and moveFromRangeEnd/moveToRangeEnd.
        # Let's use them to get move group boundary.

        # Order of move groups is important for DocumentSpanConverter.

        node = RevisionGroupCollection.deepest_node(doc, False)
        while node is not None:
            if node.node_type == NodeType.MoveFromRangeStart or node.node_type == NodeType.MoveToRangeStart:
                node = self.extract_move_revision_group(node)
            else:
                node = RevisionGroupCollection.next_node(node)

    def collect_table_revisions(self, doc: DocumentBase) -> None:
        for table in doc.get_child_nodes(NodeType.Table, True).to_list():
            rev_list = RevisionGroupCollection.get_format_revisions(table)
            if len(rev_list) > 0:
                node_list: list[Node] = [table]

                # Create group with first occurred revision.
                revision_group = RevisionGroup(node_list, rev_list[0])
                self.__items.append(revision_group)

                self.map_revisions(rev_list, revision_group)

    @property
    def count(self) -> int:
        return len(self.__items)

    @staticmethod
    def deepest_node(node: Node, ignoreGroupShapeContent: bool) -> Node:
        # AM. MS Word has strange logic for group shapes revision groups.
        # It seems it is collected separately but for top level group shapes only.
        if node.node_type == NodeType.GroupShape and ignoreGroupShapeContent:
            return node

        if node.is_composite and node.has_child_nodes:
            return RevisionGroupCollection.deepest_node(node.first_child, ignoreGroupShapeContent)

        return node

    def extract_move_revision_group(self, moveStartNode: MoveRangeStart) -> Node:
        node_list: list[Node] = []
        is_move_from = moveStartNode.node_type == NodeType.MoveFromRangeStart
        end_node_type = NodeType.MoveFromRangeEnd if is_move_from else NodeType.MoveToRangeEnd
        node = RevisionGroupCollection.next_node(moveStartNode)

        while node is not None and (node.node_type != end_node_type or node.id != moveStartNode.id):
            has_revision = False
            if isinstance(node, IMoveTrackableNode):
                has_revision = (node.move_from_revision is not None) or (
                    node.move_to_revision is not None) or isinstance(node, Paragraph)

            if not has_revision and isinstance(node, ITrackableNode):
                has_revision = (node.delete_revision is not None) or (node.insert_revision is not None)

            if has_revision:
                node_list.append(node)

            node = RevisionGroupCollection.next_node(node)

        # If the extraction is successful: range end node is found, create and add a revision group.
        if node is not None and len(node_list) > 0:
            revision = MoveRevision(
                MoveRevisionType.MoveFrom if is_move_from else MoveRevisionType.MoveTo,
                moveStartNode.author,
                moveStartNode.date)
            self.__items.append(RevisionGroup(node_list, revision, moveStartNode.name))
            return RevisionGroupCollection.next_node(node)
        else:
            return RevisionGroupCollection.next_node(moveStartNode)

    @overload
    def extract_revision_group(self, node: Node, root: Node, revision: EditRevision, ignoreGroupShapeContent: bool, /) -> Node: ...
    @overload
    def extract_revision_group(self, node: Node, revision: FormatRevision, desiredNodeType: NodeType, /) -> Node: ...
    def extract_revision_group(self, node: Node, root: Node | FormatRevision, revision: EditRevision | NodeType, ignoreGroupShapeContent: bool = ..., /) -> Node:
        if isinstance(root, FormatRevision):
            format_revision = root
            desired_node_type = revision
            format_node_list: list[Node] = []
            format_rev_list: list[RevisionBase] = []

            while node is not None:
                pr = RevisionGroupCollection.get_pr(node, desired_node_type)

                if pr is not None:
                    if pr.has_format_revision and RevisionGroupCollection.are_equal(format_revision, pr.format_revision):
                        format_node_list.append(node)
                        format_rev_list.append(pr.format_revision)
                    else:
                        break

                prev_node = node
                node = RevisionGroupCollection.next_node(node)

                # Looks like the Word splits revision group when a content related to different rows.
                if RevisionGroupCollection.is_row_changed(prev_node, node):
                    break

            # Process list revision in special way.
            if desired_node_type == NodeType.Paragraph and format_revision.rev_pr.contains(paraattr.ListId):
                if len(format_node_list) == 0:
                    raise ArgumentOutOfRangeException(
                        "index",
                        "Index was out of range. Must be non-negative and less than the size of the collection.")
                format_revision = FormatRevision(
                    RevisionGroupCollection.calculate_list_revision(format_node_list[0]),
                    format_revision.author,
                    format_revision.date_time)

            format_group = RevisionGroup(format_node_list, format_revision)
            self.__items.append(format_group)

            self.map_revisions(format_rev_list, format_group)

            return node

        edit_node_list: list[Node] = []
        is_start_of_row = False
        take_entire_row = False

        last_story = None

        edit_rev_list: list[RevisionBase] = []

        while node is not None and node is not root:
            trackable = node if isinstance(node, ITrackableNode) else None
            if trackable is not None:
                node_revision = RevisionGroupCollection.get_edit_revision(trackable, revision.type_)
                edit_rev_list.append(node_revision)

                is_equal_revision = (node_revision is not None) and RevisionGroupCollection.are_equal(
                    node_revision, revision)
                if not (is_equal_revision or take_entire_row):
                    break

                if node.node_type == NodeType.Row:
                    is_start_of_row = True  # next row is being started
                    take_entire_row = False
                elif is_start_of_row:
                    is_start_of_row = False
                    # If the first run of a row next to a deleted/inserted row is deleted/inserted,
                    # the entire row is included into the same revision group.
                    take_entire_row = isinstance(node, IInline)

                edit_node_list.append(node)
                last_story = node.get_ancestor(Story)

            node = RevisionGroupCollection.next_node(node, ignoreGroupShapeContent)
            curr_story = node.get_ancestor(Story)
            # WORDSNET-28956 Break group when story type is changed.
            if curr_story is not None and last_story is not None and curr_story.node_type != last_story.node_type:
                break

        edit_group = RevisionGroup(edit_node_list, revision)
        self.__items.append(edit_group)

        self.map_revisions(edit_rev_list, edit_group)

        return node

    @staticmethod
    def get_edit_revision(trackable: ITrackableNode, type: EditRevisionType) -> EditRevision:
        revision = trackable.delete_revision if type == EditRevisionType.Deletion else trackable.insert_revision

        # Special case for cells. It seems that edit revisions might be inherited from parent row.
        if revision is None and isinstance(trackable, Cell):
            revision = RevisionGroupCollection.get_edit_revision(trackable.parent_row, type)

        return revision

    def get_enumerator(self) -> Iterator[RevisionGroup]:
        return iter(self.__items)

    def __iter__(self):
        return iter(self.get_enumerator())

    @staticmethod
    def get_format_revisions(table: Table) -> list[RevisionBase]:
        rev_list: list[RevisionBase] = []

        for row in table.rows:
            # WORDSNET-23305 Ignore empty format revisions.
            if row.table_pr.format_revision is not None and row.table_pr.format_revision.rev_pr.count > 0:
                rev_list.append(row.table_pr.format_revision)

            for cell in row.cells:
                if cell.cell_pr.format_revision is not None:
                    rev_list.append(cell.cell_pr.format_revision)

        return rev_list

    @staticmethod
    def get_pr(node: Node, desiredNodeType: NodeType) -> WordAttrCollection:
        if desiredNodeType == NodeType.Paragraph:
            return node.para_pr if node.node_type == NodeType.Paragraph else None

        if desiredNodeType == NodeType.Section:
            return node.sect_pr if node.node_type == NodeType.Section else None

        if desiredNodeType == NodeType.Run:
            if isinstance(node, IInline):
                return node.run_pr_i_inline

            if node.node_type == NodeType.Paragraph:
                return node.paragraph_break_run_pr

            return None

        # Unexpected desired node type.
        raise InvalidOperationException()

    @staticmethod
    def get_shape_container(shape: ShapeBase) -> ShapeBase:
        while True:
            parent_shape = shape.parent_node

            if not isinstance(parent_shape, ShapeBase):
                return shape

            shape = parent_shape

    @staticmethod
    def is_ignorable_node(node: Node) -> bool:
        # Skip annotations.
        return node.node_type in (
            NodeType.BookmarkStart,
            NodeType.BookmarkEnd,
            NodeType.CommentRangeStart,
            NodeType.CommentRangeEnd,
            # We cannot have revisions in comments so skip it entirely to do not break revision chain.
            NodeType.Comment,
        )

    @staticmethod
    def is_row_changed(node: Node, nextNode: Node) -> bool:
        if node is None or nextNode is None:
            return False

        node_parent_row = node if node.node_type == NodeType.Row else node.get_ancestor(NodeType.Row)
        if node_parent_row is None:  # I.e. there is not a row among parents and the node is not a row.
            return False

        # Next node is a row i.e. specified nodes can not be related with as one row.
        if nextNode.node_type == NodeType.Row:
            return False

        next_node_parent_row = nextNode.get_ancestor(NodeType.Row)
        # Parent row for the next node was not found or parent rows are different.
        if next_node_parent_row is None or node_parent_row is next_node_parent_row:
            return False

        return True

    def map_revisions(self, revisions: list[RevisionBase], revisionGroup: RevisionGroup) -> None:
        for revision in revisions:
            if revision is not None:
                self.__revision_base_to_group_map[revision] = revisionGroup

    @overload
    @staticmethod
    def next_node(node: Node, /) -> Node: ...
    @overload
    @staticmethod
    def next_node(node: Node, ignoreGroupShapeContent: bool, /) -> Node: ...
    @staticmethod
    def next_node(node: Node, ignoreGroupShapeContent: bool = ..., /) -> Node:
        ignore = False if ignoreGroupShapeContent is ... else ignoreGroupShapeContent

        next_sibling = node.next_sibling

        # Look for the first not ignorable next sibling.
        while next_sibling is not None and RevisionGroupCollection.is_ignorable_node(next_sibling):
            next_sibling = next_sibling.next_sibling

        # If no sibling go to parent node.
        if next_sibling is None:
            return node.parent_node

        if next_sibling.is_composite:
            return RevisionGroupCollection.deepest_node(next_sibling, ignore)
        return next_sibling

    @staticmethod
    def theme_collapse_hack(revPr: WordAttrCollection) -> WordAttrCollection:
        if revPr.contains_key(fontattr.Color) and revPr.contains_key(fontattr.ThemeColor) and (
                revPr[fontattr.ThemeColor] == ""):
            revPr = attrcollectionextension.clone(revPr)
            revPr.remove(fontattr.ThemeColor)

        return revPr

    def __getitem__(self, index: int | RevisionBase) -> RevisionGroup:
        if isinstance(index, int):
            if not (0 <= index < len(self.__items)):
                raise ArgumentOutOfRangeException(
                    "index",
                    "Index was out of range. Must be non-negative and less than the size of the collection.")
            return self.__items[index]

        if index is None:
            raise ArgumentNullException("key")

        if index in self.__revision_base_to_group_map:
            return self.__revision_base_to_group_map[index]

        return None