from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
else:
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')


class FieldRefNodeModifier(INodeModifier):
    def __init__(self, includeNoteOrComment: bool) -> None:
        self.__include_note_or_comment: bool = includeNoteOrComment

    @overload
    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def modify(self, node: Node, modifyChildren: bool, /) -> Node: ...
    def modify(self, referenceNode: Node, nodeToModify: Node | bool, modifyChildren: bool = ..., cloningListener: INodeCloningListener = ..., /) -> Node:
        if not isinstance(nodeToModify, bool):
            # INodeModifier.Modify: the reference node is not used.
            return self.modify(nodeToModify, modifyChildren)

        # The private Modify(Node node, bool modifyChildren).
        node: Node = referenceNode
        modify_children: bool = nodeToModify
        if self.need_remove_node(node):
            return None

        if modify_children and node.is_composite:
            # (CompositeNode)node: the cast is the type of node in Python.
            parent_node = node
            child_node = parent_node.first_child
            while child_node is not None:
                # Remember the child node.
                child_node_to_modify = child_node
                # The child node can be removed below so advance to the next one here.
                child_node = child_node.next_sibling

                # If the child node should not appear in a REF field result remove it from a parent node.
                if self.modify(child_node_to_modify, True) is None:
                    child_node_to_modify.remove()

        return node

    def need_remove_node(self, node: Node) -> bool:
        # WORDSNET-11235 Skip comment ranges, comments and footnote nodes.
        if self.need_remove_node_type(node.node_type):
            return True

        # Nodes other than drawing objects should not be removed.
        if not nodeutil.is_drawing_object(node):
            return False

        # Get the topmost drawing object for the given one.
        topmost_drawing_object = node
        while topmost_drawing_object.parent_node is not None and nodeutil.is_drawing_object(topmost_drawing_object.parent_node):
            topmost_drawing_object = topmost_drawing_object.parent_node

        # Determine whether the drawing object is inlined with text.
        # Note, that it makes sense only for the topmost drawing object.
        is_inline = topmost_drawing_object.is_inline

        # If the drawing object is not inlined with text it should be removed.
        return not is_inline

    def need_remove_node_type(self, nodeType: NodeType) -> bool:
        if nodeType in (NodeType.CommentRangeStart, NodeType.CommentRangeEnd, NodeType.Comment, NodeType.Footnote):
            return not self.__include_note_or_comment
        return nodeutil.is_cross_structure_annotation(nodeType)