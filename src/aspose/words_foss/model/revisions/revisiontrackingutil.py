from __future__ import annotations
import datetime

from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.common import randomutil
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.editrevisiontype import EditRevisionType
    from aspose.words_foss.model.revisions.editsession import EditSession
    from aspose.words_foss.model.bookmarks.ibookmarknode import IBookmarkNode
    from aspose.words_foss.model.revisions.imovetrackablenode import IMoveTrackableNode
    from aspose.words_foss.model.text.inlinestory import InlineStory
    from aspose.words_foss.model.text.inodewithannotationid import INodeWithAnnotationId
    from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
    from aspose.words_foss.model.revisions.moverevision.movefromrangeend import MoveFromRangeEnd
    from aspose.words_foss.model.revisions.moverevision.movefromrangestart import MoveFromRangeStart
    from aspose.words_foss.model.revisions.moverevision.moverangefinder import MoveRangeFinder
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.revisions.moverevisiontype import MoveRevisionType
    from aspose.words_foss.model.revisions.moverevision.movetorangeend import MoveToRangeEnd
    from aspose.words_foss.model.revisions.moverevision.movetorangestart import MoveToRangeStart
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    randomutil = _lazy_import(globals(), 'randomutil', 'aspose.foundation.common', 'randomutil')
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')
    EditRevision = _lazy_import(globals(), 'EditRevision', 'aspose.words_foss.model.revisions.editrevision', 'EditRevision')
    EditRevisionType = _lazy_import(globals(), 'EditRevisionType', 'aspose.words_foss.model.revisions.editrevisiontype', 'EditRevisionType')
    IBookmarkNode = _lazy_import(globals(), 'IBookmarkNode', 'aspose.words_foss.model.bookmarks.ibookmarknode', 'IBookmarkNode')
    IMoveTrackableNode = _lazy_import(globals(), 'IMoveTrackableNode', 'aspose.words_foss.model.revisions.imovetrackablenode', 'IMoveTrackableNode')
    InlineStory = _lazy_import(globals(), 'InlineStory', 'aspose.words_foss.model.text.inlinestory', 'InlineStory')
    INodeWithAnnotationId = _lazy_import(globals(), 'INodeWithAnnotationId', 'aspose.words_foss.model.text.inodewithannotationid', 'INodeWithAnnotationId')
    ITrackableNode = _lazy_import(globals(), 'ITrackableNode', 'aspose.words_foss.model.revisions.itrackablenode', 'ITrackableNode')
    MoveFromRangeEnd = _lazy_import(globals(), 'MoveFromRangeEnd', 'aspose.words_foss.model.revisions.moverevision.movefromrangeend', 'MoveFromRangeEnd')
    MoveFromRangeStart = _lazy_import(globals(), 'MoveFromRangeStart', 'aspose.words_foss.model.revisions.moverevision.movefromrangestart', 'MoveFromRangeStart')
    MoveRangeFinder = _lazy_import(globals(), 'MoveRangeFinder', 'aspose.words_foss.model.revisions.moverevision.moverangefinder', 'MoveRangeFinder')
    MoveRevision = _lazy_import(globals(), 'MoveRevision', 'aspose.words_foss.model.revisions.moverevision.moverevision', 'MoveRevision')
    MoveRevisionType = _lazy_import(globals(), 'MoveRevisionType', 'aspose.words_foss.model.revisions.moverevisiontype', 'MoveRevisionType')
    MoveToRangeEnd = _lazy_import(globals(), 'MoveToRangeEnd', 'aspose.words_foss.model.revisions.moverevision.movetorangeend', 'MoveToRangeEnd')
    MoveToRangeStart = _lazy_import(globals(), 'MoveToRangeStart', 'aspose.words_foss.model.revisions.moverevision.movetorangestart', 'MoveToRangeStart')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    ShapeBase = _lazy_import(globals(), 'ShapeBase', 'aspose.words_foss.model.drawing.shapebase', 'ShapeBase')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')


def add_delete_revision(node: ITrackableNode, editSession: EditSession) -> None:
    edit_revision = EditRevision(EditRevisionType.Deletion, editSession.author, editSession.date_time)
    node.delete_revision = edit_revision


def add_insert_revision(node: ITrackableNode, editSession: EditSession) -> None:
    edit_revision = EditRevision(EditRevisionType.Insertion, editSession.author, editSession.date_time)
    node.insert_revision = edit_revision


def add_move_revision(node: IMoveTrackableNode, editSession: EditSession, revisionType: MoveRevisionType) -> None:
    revision = MoveRevision(revisionType, editSession.author, editSession.date_time)

    if revisionType == MoveRevisionType.MoveTo:
        node.move_to_revision = revision
    else:
        node.move_from_revision = revision


def are_corresponding_ranges_of_current_tracking(moveToRangeBound: Node, moveFromRangeBound: Node) -> bool:
    if moveToRangeBound is None or moveFromRangeBound is None:
        return False

    if moveToRangeBound.node_type == NodeType.MoveToRangeEnd:
        move_to_range_start = MoveRangeFinder.find_move_range_start(moveToRangeBound, True)
    else:
        move_to_range_start = moveToRangeBound

    if moveFromRangeBound.node_type == NodeType.MoveFromRangeEnd:
        move_from_range_start = MoveRangeFinder.find_move_range_start(moveFromRangeBound, False)
    else:
        move_from_range_start = moveFromRangeBound

    doc = moveToRangeBound.document

    return (
        move_to_range_start.name == move_from_range_start.name
        and move_to_range_start.author == doc.edit_session.author
        and move_to_range_start.date == doc.edit_session.date_time
    )


def create_move_ranges(moveToNodeRange: NodeRange, moveFromNodeRange: NodeRange, author: str, dateTime: datetime.datetime) -> None:
    doc = moveToNodeRange.document
    # It is needed to generate unique move range name. When generating name included entire GUID number,
    # MS Word causes errors on accepting/rejecting changes. So, let's generate name using 16-digit hex.
    name = ("move"
            + format(randomutil.guid_hash_code(randomutil.new_guid()) & 0xFFFFFFFF, "08X")
            + format(randomutil.guid_hash_code(randomutil.new_guid()) & 0xFFFFFFFF, "08X"))

    move_from_range_id = doc.get_next_annotation_id()
    move_from_range_start = MoveFromRangeStart(
        doc, move_from_range_id, author, name, dateTime, DisplacedByType.Unspecified)
    insert_move_range_node(move_from_range_start, moveFromNodeRange.start.node, False)

    move_from_range_end = MoveFromRangeEnd(doc, move_from_range_id, DisplacedByType.Unspecified)
    insert_move_range_node(move_from_range_end, moveFromNodeRange.end.node, True)

    move_to_range_id = doc.get_next_annotation_id()
    move_to_range_start = MoveToRangeStart(
        doc, move_to_range_id, author, name, dateTime, DisplacedByType.Unspecified)
    insert_move_range_node(move_to_range_start, moveToNodeRange.start.node, False)

    move_to_range_end = MoveToRangeEnd(doc, move_to_range_id, DisplacedByType.Unspecified)
    insert_move_range_node(move_to_range_end, moveToNodeRange.end.node, True)


def get_first_descendant_or_self(node: Node) -> Node:
    while node.is_composite and node.has_child_nodes:
        node = node.first_child

    return node


def get_next_node(node: Node) -> Node:
    next_node = node.next_sibling
    return get_first_descendant_or_self(next_node) if next_node is not None else node.parent_node


def get_next_trackable_or_move_range(node: Node, includeNode: bool) -> Node:
    next_node = get_first_descendant_or_self(node) if includeNode else get_next_node(node)

    while next_node is not None:
        if (next_node.node_type == NodeType.MoveFromRangeStart
                or next_node.node_type == NodeType.MoveFromRangeEnd
                or next_node.node_type == NodeType.MoveToRangeStart
                or next_node.node_type == NodeType.MoveToRangeEnd
                or isinstance(next_node, ITrackableNode)):
            return next_node

        next_node = get_next_node(next_node)

    return None


def get_previous_node(node: Node) -> Node:
    if node.is_composite and node.has_child_nodes:
        return node.last_child

    while node.previous_sibling is None and node.parent_node is not None:
        node = node.parent_node

    return node.previous_sibling


def get_previous_trackable_or_move_range(node: Node, includeNode: bool) -> Node:
    prev_node = node if includeNode else get_previous_node(get_first_descendant_or_self(node))

    while prev_node is not None:
        if (prev_node.node_type == NodeType.MoveFromRangeStart
                or prev_node.node_type == NodeType.MoveFromRangeEnd
                or prev_node.node_type == NodeType.MoveToRangeStart
                or prev_node.node_type == NodeType.MoveToRangeEnd
                or isinstance(prev_node, ITrackableNode)):
            return prev_node

        prev_node = get_previous_node(prev_node)

    return None


def has_any_move_revision(node: Node) -> bool:
    trackable = node if isinstance(node, IMoveTrackableNode) else None
    if trackable is None:
        return False

    return trackable.move_to_revision is not None or trackable.move_from_revision is not None


def insert_move_range_node(moveRangeNode: Node, revisionNode: Node, insertAfter: bool) -> None:
    if revisionNode is None:
        return

    parent = revisionNode.parent_node
    if not parent.can_insert(moveRangeNode) and revisionNode.is_composite:
        # E.g. for a section, we place move range node before/after the first/last paragraph of the section.
        parent = revisionNode
        while not parent.can_insert(moveRangeNode) and parent.first_child.is_composite:
            # Position of the move range node is expected before/after revisionNode. It would be incorrect if
            # we go through a trackable node end.
            parent = parent.last_child if insertAfter else parent.first_child

        # Position of the move range node is expected before/after revisionNode. It would be incorrect if
        # we go through a trackable node end.
        parent.insert(moveRangeNode, None, not insertAfter)
    else:
        parent.insert(moveRangeNode, revisionNode, insertAfter)


def is_in_move_range(prevNode: Node, nextNode: Node) -> bool:
    return (
        isinstance(prevNode, MoveToRangeStart)
        or isinstance(prevNode, MoveFromRangeStart)
        or isinstance(nextNode, MoveToRangeEnd)
        or isinstance(nextNode, MoveFromRangeEnd)
        or has_any_move_revision(prevNode)
        or has_any_move_revision(nextNode)
    )


def is_inserted_by_same_auhor(node: ITrackableNode, editSession: EditSession) -> bool:
    edit_revision = node.insert_revision

    if edit_revision is None:
        return False

    # Word just compares author names rather than Rsid as I thought before.
    return editSession.author == edit_revision.author


def mark_deleted(node: Node) -> None:
    if node.is_composite:
        composite_node = node
        for child_node in composite_node.get_child_nodes(NodeType.Any, False):
            mark_deleted(child_node)

    trackable = node if isinstance(node, ITrackableNode) else None
    if trackable is not None:
        add_delete_revision(trackable, node.document.edit_session)


def mark_inserted(node: Node) -> None:
    if node.is_composite:
        composite_node = node
        for child_node in composite_node.get_child_nodes(NodeType.Any, False):
            mark_inserted(child_node)

    trackable = node if isinstance(node, ITrackableNode) else None
    if trackable is None:
        return

    # Remove any move revisions if present. The 'node' may be moved to a place outside of a move range.
    trackable.remove_move_revisions()

    add_insert_revision(trackable, node.document.edit_session)


def mark_moved(node: Node, revisionType: MoveRevisionType) -> None:
    # MS Word does not generate revisions in comments on moving: do the same. At this case a comment is visible
    # as in move-from range as in move-to when opening in MS Word.
    # And MS Word does not generate revisions in contents of text box shapes.
    if node.is_composite and not isinstance(node, ShapeBase) and node.node_type != NodeType.Comment:
        composite_node = node

        for child_node in composite_node.get_child_nodes(NodeType.Any, False):
            if isinstance(composite_node, InlineStory):
                # This child node is located in another story than the move range: mark with
                # deletion/insertion instead.
                if revisionType == MoveRevisionType.MoveTo:
                    mark_inserted(child_node)
                else:
                    mark_deleted(child_node)
            else:
                mark_moved(child_node, revisionType)

    trackable = node if isinstance(node, ITrackableNode) else None
    if trackable is not None:
        add_move_revision(trackable, node.document.edit_session, revisionType)


def remove_ancestors_from_delayed_deletion(node: Node, delayedDeletion: HashSetGeneric[Node]) -> None:
    while node.parent_node is not None:
        node = node.parent_node
        delayedDeletion.remove(node)


def track_deletion(node: Node) -> bool:
    # Changes are not tracked in comments.
    if node.get_ancestor(NodeType.Comment) is not None:
        return False

    if node.node_type == NodeType.Cell:
        return False

    delayed_deletion = HashSetGeneric()

    track_deletion_core(node, delayed_deletion)

    # If start node is in delayed node list we just return false and all subtree will be deleted.
    if delayed_deletion.contains(node):
        return False

    # Process delayed deletion.
    # Nodes should be actually deleted so suspend tracking during this operation.
    with SuspendTrackRevisionsDocument(node.document):
        for node_to_delete in delayed_deletion:
            node_to_delete.remove()

    return True


def track_deletion_core(node: Node, delayedDeletion: HashSetGeneric[Node]) -> None:
    # Special case. Do not mark nodes in comment.
    if node.get_ancestor(NodeType.Comment) is not None:
        return

    # Special case. Do not mark nodes in textbox.
    if node.parent_node.node_type == NodeType.Shape:
        return

    trackable_node = node if isinstance(node, ITrackableNode) else None
    if trackable_node is not None:
        edit_session = node.document.edit_session

        if is_inserted_by_same_auhor(trackable_node, edit_session):
            # Nodes were inserted by the same author should be deleted.
            delayedDeletion.add(node)
        else:
            # Otherwise mark node as deleted
            add_delete_revision(trackable_node, edit_session)

            # This node is preserved so all its parents should be preserved as well.
            remove_ancestors_from_delayed_deletion(node, delayedDeletion)

    if node.is_composite:
        composite_node = node
        for child_node in composite_node.get_child_nodes(NodeType.Any, False):
            track_deletion_core(child_node, delayedDeletion)


def track_insertion(node: Node, oldParent: CompositeNode, oldNextSibling: Node) -> None:
    if oldParent is None or oldParent.document is not node.document:
        # The old position of the node is not in the same document: just mark as inserted.
        mark_inserted(node)
        return

    # On moving cells with tracking changes in MS Word, it merges cells with generating deletion/insertion
    # revisions for cell contents. Now we generate move ranges on moving cell nodes.
    if node.document.is_move_revisions_tracked and track_moving(node, oldParent, oldNextSibling):
        return

    # This node insertion cannot be tracked as a move revision, so generate deletion + insertion revisions.
    if isinstance(node, ITrackableNode) or node.is_composite:
        # If trackable or may contain trackable children.
        # Create deletion revision node. Any move revision should be kept in the node.
        deletion_revision_node = node.clone(True)
        with SuspendTrackRevisionsDocument(node.document):
            oldParent.insert_before(deletion_revision_node, oldNextSibling)

        mark_deleted(deletion_revision_node)

    mark_inserted(node)


def track_moving(node: Node, oldParent: CompositeNode, oldNextSibling: Node) -> bool:
    # The following cases are checked:
    # 1. Whether the node is inserted before a move-to range or to start of a move-to range, and whether
    # its old position was before a move-from range or at start of a move-from range. If it is so, and
    # the move-to range have the same name as the move-from range, and the range is created at the current
    # revision tracking session, the node is added to the existing move range.
    # 2. The same as #1, but at the end of move-to and move-from ranges.
    # 3. If neither #1 nor #2 happens, and as the insertion position as the old position are outside of
    # any move range, a new move range is created.
    # Otherwise, Insert and Delete revisions are generated.

    # Get previous and next nodes (trackable or move range start/end). They are not nodes of the same level but
    # logically next/previous with child traversal at first, i.e. where a paragraph is after all its children.
    prev_node = get_previous_trackable_or_move_range(node, False)
    next_node = get_next_trackable_or_move_range(node, False)
    old_next_sibling_or_parent = oldNextSibling if oldNextSibling is not None else oldParent
    if oldNextSibling is None and oldParent.last_child is not None:
        old_prev_node = get_previous_trackable_or_move_range(oldParent.last_child, True)
    else:
        old_prev_node = get_previous_trackable_or_move_range(old_next_sibling_or_parent, False)
    old_next_node = get_next_trackable_or_move_range(old_next_sibling_or_parent, True)

    move_to_range_start = prev_node if isinstance(prev_node, MoveToRangeStart) else None
    if move_to_range_start is None:
        move_to_range_start = next_node if isinstance(next_node, MoveToRangeStart) else None

    move_from_range_start = old_prev_node if isinstance(old_prev_node, MoveFromRangeStart) else None
    if move_from_range_start is None:
        move_from_range_start = old_next_node if isinstance(old_next_node, MoveFromRangeStart) else None

    move_to_range_end = prev_node if isinstance(prev_node, MoveToRangeEnd) else None
    if move_to_range_end is None:
        move_to_range_end = next_node if isinstance(next_node, MoveToRangeEnd) else None

    move_from_range_end = old_prev_node if isinstance(old_prev_node, MoveFromRangeEnd) else None
    if move_from_range_end is None:
        move_from_range_end = old_next_node if isinstance(old_next_node, MoveFromRangeEnd) else None

    create_new_move_range = False
    need_move_move_to_range_start = False
    need_move_move_to_range_end = False
    need_move_move_from_range_start = False
    need_move_move_from_range_end = False

    # 1. Check whether the node is moved to the start of a move-to range.
    if are_corresponding_ranges_of_current_tracking(move_to_range_start, move_from_range_start):
        # If the node is inserted before the move-to range start node, move the range start to include
        # the node.
        need_move_move_to_range_start = move_to_range_start is next_node

        # If the node was located before the move-from range start node, move the range start to include
        # the move-from revision node.
        need_move_move_from_range_start = move_from_range_start is old_next_node
    # 2. Check whether the node is moved to the end of a move-to range.
    elif are_corresponding_ranges_of_current_tracking(move_to_range_end, move_from_range_end):
        # If the node is inserted after the move-to range end node, move the range end to include
        # the node.
        need_move_move_to_range_end = move_to_range_end is prev_node

        # If the node was located after the move-from range end node, move the range end to include
        # the move-from revision node.
        need_move_move_from_range_end = move_from_range_end is old_prev_node
    # 3. Check whether the node is not inserted into an existing move range.
    elif not is_in_move_range(prev_node, next_node) and not is_in_move_range(old_prev_node, old_next_node):
        # Let's do not create a move range if the node is not trackable and cannot contain trackable children.
        if not node.is_composite and not isinstance(node, IMoveTrackableNode):
            return False

        # If the node is not in a move range, a new move range will be created.
        create_new_move_range = True
    else:
        return False  # Insertion/Deletion revisions will be generated.

    # Let's skip generating move-from revision node for annotations at least for now. They need regenerating
    # IDs and keeping the same ID for start and end nodes. Also bookmarks need unique name.
    skip_move_from_revision = isinstance(node, INodeWithAnnotationId) or isinstance(node, IBookmarkNode)

    doc = node.document
    with SuspendTrackRevisionsDocument(doc):
        move_from_revision_node = None
        if not skip_move_from_revision:
            # Create move-from revision node.
            move_from_revision_node = node.clone(True)
            oldParent.insert_before(move_from_revision_node, oldNextSibling)
            mark_moved(move_from_revision_node, MoveRevisionType.MoveFrom)

        mark_moved(node, MoveRevisionType.MoveTo)

        # All movements are performed after cloning the 'node' since a move range node may be needed to place
        # into it. Without this the move range node might be cloned too.
        if need_move_move_to_range_start:
            insert_move_range_node(move_to_range_start, node, False)
        if need_move_move_to_range_end:
            insert_move_range_node(move_to_range_end, node, True)
        if need_move_move_from_range_start:
            insert_move_range_node(move_from_range_start, move_from_revision_node, False)
        if need_move_move_from_range_end:
            insert_move_range_node(move_from_range_end, move_from_revision_node, True)

        if create_new_move_range:
            create_move_ranges(
                NodeRange(node, node),
                NodeRange(move_from_revision_node, move_from_revision_node),
                doc.edit_session.author,
                doc.edit_session.date_time)

    return True