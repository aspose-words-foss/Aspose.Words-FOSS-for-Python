from __future__ import annotations

from typing import TYPE_CHECKING, TypeVar, overload


from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nodes import compositenodehelper
    from aspose.words_foss.model.nodes import node as node_mod
    from aspose.words_foss.model.nodes import nodechangingaction
    from aspose.words_foss.model.nodes import nodetype
    from aspose.words_foss.model.document import suspendtrackrevisionsdocument
    from aspose.words_foss.model.document import visitoraction
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    compositenodehelper = _lazy_import(globals(), 'compositenodehelper', 'aspose.words_foss.model.nodes', 'compositenodehelper')
    node_mod = _lazy_import(globals(), 'node_mod', 'aspose.words_foss.model.nodes', 'node')
    nodechangingaction = _lazy_import(globals(), 'nodechangingaction', 'aspose.words_foss.model.nodes', 'nodechangingaction')
    nodetype = _lazy_import(globals(), 'nodetype', 'aspose.words_foss.model.nodes', 'nodetype')
    suspendtrackrevisionsdocument = _lazy_import(globals(), 'suspendtrackrevisionsdocument', 'aspose.words_foss.model.document', 'suspendtrackrevisionsdocument')
    visitoraction = _lazy_import(globals(), 'visitoraction', 'aspose.words_foss.model.document', 'visitoraction')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
    from aspose.words_foss.model.nodes.nodetype import NodeType
    from aspose.words_foss.model.document.visitoraction import VisitorAction

T = TypeVar("T", bound="Node")


class CompositeNode_partial_part_1:
    def accept_core(self, visitor: DocumentVisitor) -> bool:
        action = self.accept_start(visitor)
        if action == visitoraction.VisitorAction.Continue:
            pass
        elif action == visitoraction.VisitorAction.SkipThisNode:
            return True
        elif action == visitoraction.VisitorAction.Stop:
            return False
        else:
            raise InvalidOperationException("Unknown visitor action.")

        if not self.accept_children(visitor):
            return False

        return node_mod.Node.visitor_action_to_bool(self.accept_end(visitor))

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        raise NotImplementedError

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        raise NotImplementedError

    def append_child(self, newChild: T) -> T:
        return self.insert_after(newChild, self.last_child)

    def append_child_for_load(self, newChild: Node) -> Node:
        # RK But I can't improve RTF importer right now so I have to comment out this check.
        # Debug.Assert(CanInsert(newChild, mLastChild, true))

        if self._CompositeNode__last_child is None:
            # First child node to be added to the parent, it is linked to nothing.
            newChild.prev_node = None
            newChild.next_node = None
            self._CompositeNode__first_child = newChild
        else:
            newChild.prev_node = self._CompositeNode__last_child
            newChild.next_node = None
            self._CompositeNode__last_child.next_node = newChild

        self._CompositeNode__last_child = newChild
        newChild.set_parent(self)

        return newChild

    def can_insert(self, newChild: Node) -> bool:
        return True

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return node_mod.Node.clone(self, isCloneChildren)
        lhs = node_mod.Node.clone(self, isCloneChildren, cloningListener)

        lhs._CompositeNode__last_child = None
        lhs._CompositeNode__first_child = None

        if isCloneChildren:
            src_child = self.first_child
            while src_child is not None:
                lhs.append_child_for_load(src_child.clone(True, cloningListener))
                src_child = src_child.next_sibling

        return lhs

    def core_remove_self_only(self) -> None:
        from aspose.words_foss.model.document import suspendmappedcustomxmlupdatedocument

        if self.parent_node is None:
            raise InvalidOperationException("This node is not attached to any document")

        with suspendmappedcustomxmlupdatedocument.SuspendMappedCustomXmlUpdateDocument(self.document):
            while self.has_child_nodes:
                # Move all children on the same level to preserve them
                # in the document when their parent is deleted.
                self.parent_node.insert_after(self.last_child, self)

            self.parent_node.remove_child_core(self, True)

    def get_child(self, nodeType: NodeType, index: int, isDeep: bool) -> Node:
        if index >= 0 and not isDeep:
            from aspose.words_foss.model.nodes import nodeutil

            # Getting Nth flat child from the start could be used quite often, so this
            # is a simple inline performance optimization.

            # Need to repeat count times, for example 1 time for the first element (zero index).
            count = index + 1

            # This is the same technique as in NodeCollection when performing a flat enumeration.
            # We need to ignore sdt nodes if the user wants nodes of a specific type.
            is_skip_markup_nodes = nodeutil.is_skip_markup_nodes_in_flat_enumeration(nodeType)
            node = self.first_non_markup_descendant if is_skip_markup_nodes else self.first_child
            while node is not None:
                if node.node_type == nodeType or nodeType == nodetype.NodeType.Any:
                    count -= 1

                if count == 0:
                    return node

                node = node.next_non_markup_node_limited if is_skip_markup_nodes else node.next_sibling
        else:
            nodes = self.get_child_nodes(nodeType, isDeep)
            return nodes[index]

        return None

    @overload
    def get_child_nodes(self, nodeType: NodeType, isDeep: bool, /) -> NodeCollection: ...
    @overload
    def get_child_nodes(self, nodeTypes: list[NodeType], isDeep: bool, /) -> NodeCollection: ...
    def get_child_nodes(self, nodeType: NodeType | list[NodeType], isDeep: bool, /) -> NodeCollection:
        from aspose.words_foss.model.nodes import nodecollection

        return nodecollection.NodeCollection(self, nodeType, isDeep)

    def get_node_from_pos(self, position: int) -> Node:
        # This algorithm is adopted from the .NET BinarySearch function.
        lo = 0
        hi = self.index_of(self.last_child)

        while lo <= hi:
            i = (lo + hi) >> 1

            cur_node = self.get_child(nodetype.NodeType.Any, i, False)
            start = cur_node.get_start()
            end = start + cur_node.get_text_length()

            if position < start:
                # Position is before this node, make next iteration to look closer to the beginning.
                hi = i - 1
            elif position >= end:
                # Position is after this node, make next iteration to look close to the end.
                lo = i + 1
            else:
                # Position is between start and end, recurse into the children.
                return cur_node.get_node_from_pos(position)

        return None

    def get_text_length(self) -> int:
        result = 0
        src_child = self.first_child
        while src_child is not None:
            result += src_child.get_text_length()
            src_child = src_child.next_sibling

        end_text = self.get_end_text()
        result += len(end_text.encode("utf-16-le", "surrogatepass")) // 2
        return result

    def index_of(self, child: Node) -> int:
        index = 0
        cur_child = self.first_child
        while cur_child is not None:
            if cur_child is child:
                return index
            index += 1
            cur_child = cur_child.next_sibling
        return -1

    def insert(self, newChild: T, refChild: Node, isAfter: bool) -> T:
        from aspose.words_foss.model.revisions import revisiontrackingutil

        if refChild is not None and refChild.parent_node is not self:
            raise ArgumentException("The reference node is not a child of this node.")

        if newChild is None:
            raise ArgumentException("Cannot insert a null node.")

        if newChild is self:
            raise ArgumentException("Cannot add a node to self.")

        if self.is_ancestor_node(newChild):
            raise ArgumentException("The newChild is an ancestor of this node.")

        if newChild is refChild:
            raise ArgumentException("Cannot add a node before/after itself.")

        this_doc = self.document
        child_doc = newChild.document
        compositenodehelper.document_base_compare_exception(this_doc, child_doc)

        # System nodes (such as mail merge marker) are allowed to be inserted anywhere.
        if newChild.node_type != nodetype.NodeType.System and not self.can_insert(newChild):
            raise ArgumentException("Cannot insert a node of this type at this location.")

        old_parent = newChild.parent_node
        old_next_sibling = newChild.next_sibling

        # Remove the child from its current parent.
        if old_parent is not None:
            # Disable revision tracking to not generate Deletion revision for this node.
            # RevisionTrackingUtil.TrackInsertion is used below to generate necessary revisions.
            with suspendtrackrevisionsdocument.SuspendTrackRevisionsDocument(this_doc):
                old_parent.remove_child_core(newChild, True)

        args = compositenodehelper.document_base_internal_event(
            this_doc, newChild, None, self, nodechangingaction.NodeChangingAction.Insert)
        compositenodehelper.document_base_before_event(this_doc, args)

        # Insert the node into the linked list.
        if self._CompositeNode__last_child is None:
            # This is a first child node to be added to the parent, link it to nothing.
            newChild.prev_node = None
            newChild.next_node = None
            self._CompositeNode__first_child = newChild
            self._CompositeNode__last_child = newChild
        else:
            if isAfter:
                if refChild is not None:
                    # Normal insert after some node.
                    self.insert_after_core(newChild, refChild)
                else:
                    # Inserting after null means inserting before the first child.
                    self.insert_before_core(newChild, self._CompositeNode__first_child)
            else:
                if refChild is not None:
                    self.insert_before_core(newChild, refChild)
                else:
                    # Inserting before null means insert after the last child.
                    self.insert_after_core(newChild, self._CompositeNode__last_child)

        # Make the child aware it has a parent now.
        newChild.set_parent(self)

        compositenodehelper.document_base_after_event(this_doc, args)

        if compositenodehelper.document_base_is_track_revisions_enabled(this_doc):
            revisiontrackingutil.track_insertion(newChild, old_parent, old_next_sibling)

        return newChild

    @overload
    def insert_after(self, newChild: T, refChild: Node, /) -> T: ...
    @overload
    def insert_after(self, start: Node, end: Node, refNode: Node, /) -> None: ...
    def insert_after(self, newChild: T | Node, refChild: Node, refNode: Node = ..., /) -> T | None:
        if refNode is ...:
            return self.insert(newChild, refChild, True)

        start = newChild
        end = refChild
        if end is not None and end.parent_node is not start.parent_node:
            raise ArgumentException("The start and end nodes should have the same parent.")

        cur_node = start
        while cur_node is not end:
            next_node = cur_node.next_sibling
            refNode = self.insert_after(cur_node, refNode)
            cur_node = next_node
        return None

    def insert_after_core(self, newChild: Node, prevChild: Node) -> None:
        next_child = prevChild.next_node

        newChild.prev_node = prevChild
        newChild.next_node = next_child
        prevChild.next_node = newChild
        # If added to the end, change the new last child node.
        if next_child is None:
            self._CompositeNode__last_child = newChild
        else:
            next_child.prev_node = newChild

    @overload
    def insert_before(self, newChild: T, refChild: Node, /) -> T: ...
    @overload
    def insert_before(self, start: Node, end: Node, refNode: Node, /) -> None: ...
    @overload
    def insert_before(self, start: Node, end: Node, refNode: Node, safe: bool, /) -> None: ...
    def insert_before(self, newChild: T | Node, refChild: Node, refNode: Node = ..., safe: bool = ..., /) -> T | None:
        if refNode is ...:
            return self.insert(newChild, refChild, False)

        start = newChild
        end = refChild
        if safe is ...:
            safe = False

        if end is not None and end.parent_node is not start.parent_node:
            raise ArgumentException("The start and end nodes should have the same parent.")

        cur_node = start
        while cur_node is not end:
            next_node = cur_node.next_sibling

            if not safe or self.can_insert(cur_node):
                self.insert_before(cur_node, refNode)

            cur_node = next_node
        return None

    def insert_before_core(self, newChild: Node, nextChild: Node) -> None:
        prev_child = nextChild.prev_node

        newChild.prev_node = prev_child
        newChild.next_node = nextChild
        nextChild.prev_node = newChild

        # In inserted to the first position, change the first child node.
        if prev_child is None:
            self._CompositeNode__first_child = newChild
        else:
            prev_child.next_node = newChild

    def prepend_child(self, newChild: T) -> T:
        return self.insert_before(newChild, self.first_child)

    def remove_child(self, oldChild: T) -> T:
        return self.remove_child_core(oldChild, False)

    def remove_child_core(self, oldChild: T, skipUpdatingRelatedNodes: bool) -> T:
        from aspose.words_foss.model.nodes import nodeutil
        from aspose.words_foss.model.revisions import revisiontrackingutil

        if oldChild is None:
            raise ArgumentNullException("oldChild")

        if oldChild.parent_node is not self:
            raise ArgumentException("This node is not a parent of the oldChild node.")

        doc = self.document

        args = compositenodehelper.document_base_internal_event(
            doc, oldChild, self, None, nodechangingaction.NodeChangingAction.Remove)

        if compositenodehelper.document_base_is_track_revisions_enabled(doc):
            if revisiontrackingutil.track_deletion(oldChild):
                return oldChild

        compositenodehelper.document_base_before_event(doc, args)

        if not skipUpdatingRelatedNodes and nodeutil.is_structured_document_tag_node(oldChild):
            nodeutil.reset_displaced_annotation_references(oldChild, False)

        removed_node = self.remove_node(oldChild)

        compositenodehelper.document_base_after_event(doc, args)

        return removed_node

    def remove_node(self, oldChild: T) -> T:
        if oldChild is self._CompositeNode__first_child:
            if self._CompositeNode__first_child is self._CompositeNode__last_child:
                # The first and the only child is being deleted, set it to no child nodes at all.
                self._CompositeNode__first_child = None
                self._CompositeNode__last_child = None
            else:
                # The first child is being deleted.
                self._CompositeNode__first_child = oldChild.next_node
                self._CompositeNode__first_child.prev_node = None
        else:
            # Not a first node is being deleted, set the previous node to point to next sibling of the deleted node.
            prev_node = oldChild.prev_node
            next_node = oldChild.next_node
            prev_node.next_node = next_node
            # If removing the last node, update the last node pointer.
            if next_node is None:
                self._CompositeNode__last_child = prev_node
            else:
                next_node.prev_node = prev_node

        # Disconnect the removed node.
        oldChild.next_node = None
        oldChild.prev_node = None
        oldChild.set_parent(None)

        return oldChild

    def remove_smart_tags(self) -> None:
        for smart_tag in self.get_child_nodes(nodetype.NodeType.SmartTag, True):
            smart_tag.core_remove_self_only()


from inspect import getattr_static as _static

CompositeNode_partial_part_1.append_child = _api.keywords(_static(CompositeNode_partial_part_1, 'append_child'), False, [['newChild']])
CompositeNode_partial_part_1.clone = _api.keywords(_static(CompositeNode_partial_part_1, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
CompositeNode_partial_part_1.get_child = _api.keywords(_static(CompositeNode_partial_part_1, 'get_child'), False, [['nodeType', 'index', 'isDeep']])
CompositeNode_partial_part_1.get_child_nodes = _api.keywords(_static(CompositeNode_partial_part_1, 'get_child_nodes'), False, [['nodeType', 'isDeep'], ['nodeTypes', 'isDeep']])
CompositeNode_partial_part_1.insert_after = _api.keywords(_static(CompositeNode_partial_part_1, 'insert_after'), False, [['newChild', 'refChild'], ['start', 'end', 'refNode']])
CompositeNode_partial_part_1.insert_before = _api.keywords(_static(CompositeNode_partial_part_1, 'insert_before'), False, [['newChild', 'refChild'], ['start', 'end', 'refNode'], ['start', 'end', 'refNode', 'safe']])
CompositeNode_partial_part_1.prepend_child = _api.keywords(_static(CompositeNode_partial_part_1, 'prepend_child'), False, [['newChild']])
CompositeNode_partial_part_1.remove_child = _api.keywords(_static(CompositeNode_partial_part_1, 'remove_child'), False, [['oldChild']])
