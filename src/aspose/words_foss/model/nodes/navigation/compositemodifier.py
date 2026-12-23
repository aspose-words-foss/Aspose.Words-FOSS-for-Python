from __future__ import annotations
from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node


class CompositeModifier(INodeModifier):
    def __init__(self, *modifiers: INodeModifier) -> None:
        self.__modifiers: list[INodeModifier] = []
        for modifier in modifiers:
            self.add_modifier(modifier)

    def add_modifier(self, modifier: INodeModifier) -> None:
        if modifier is not None:
            self.__modifiers.append(modifier)

    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool, cloningListener: INodeCloningListener) -> Node:
        for modifier in self.__modifiers:
            if nodeToModify is not None:
                nodeToModify = modifier.modify(referenceNode, nodeToModify, modifyChildren, cloningListener)
        return nodeToModify