from __future__ import annotations
from aspose.words_foss.model.nodes.navigation.nodetraverser import NodeTraverser
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange


class NodeModifierApplier(NodeTraverser):
    def __init__(self, range: NodeRange, modifier: INodeModifier) -> None:
        super().__init__(range)
        self.__modifier: INodeModifier = modifier

    def apply_modifier(self) -> None:
        self.traverse()

    def on_middle_node_ancestor(self) -> None:
        self.process_current_node()

    def on_non_composite_node(self) -> None:
        self.process_current_node()

    def process_current_node(self) -> None:
        # Apply the modifier to the range through NodeEnumerator.ExtractCurrentNode()
        # as it correctly cuts runs and clones them if needed.
        self.extract_range_node(self.current_node, self.__modifier, None, False, True)