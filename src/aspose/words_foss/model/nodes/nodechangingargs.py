from __future__ import annotations
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodechangingaction import NodeChangingAction


class NodeChangingArgs:
    def __init__(self, node: Node, oldParent: Node, newParent: Node, action: NodeChangingAction) -> None:
        self.__node: Node = node
        self.__old_parent: Node = oldParent
        self.__new_parent: Node = newParent
        self.__action: NodeChangingAction = action

    @property
    def action(self) -> NodeChangingAction:
        return self.__action

    @property
    def new_parent(self) -> Node:
        return self.__new_parent

    @property
    def node(self) -> Node:
        return self.__node

    @property
    def old_parent(self) -> Node:
        return self.__old_parent


from inspect import getattr_static as _static

NodeChangingArgs.__init__ = _api.keywords(_static(NodeChangingArgs, '__init__'), False, [['node', 'oldParent', 'newParent', 'action']])
