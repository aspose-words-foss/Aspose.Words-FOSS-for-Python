from __future__ import annotations
from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes import nodeutil
else:
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')


class NodeTraverser(NodeEnumerator):
    def __init__(self, range: NodeRange) -> None:
        super().__init__(range, True)
        self.__need_stop_traverse: bool = False

    def on_end_node_ancestor(self) -> None:
        # Implementation is not required.
        pass

    def on_middle_node_ancestor(self) -> None:
        # Implementation is not required.
        pass

    def on_non_composite_node(self) -> None:
        # Implementation is not required.
        pass

    def on_start_node_ancestor(self) -> None:
        # Implementation is not required.
        pass

    def stop_traverse(self) -> None:
        self.__need_stop_traverse = True

    def traverse(self) -> None:
        self.__need_stop_traverse = False
        is_deep = True
        old_node = None

        # isByNode should be set to false we could stop at ends of composite nodes.
        while not self.__need_stop_traverse and self.move_to_next_node(is_deep, False):
            # Do not stop at the same node twice.
            if old_node is self.current_node:
                continue

            if self.current_position.is_end:
                if self.current_node.is_composite and nodeutil.is_ancestor_or_self(self.range.start.node, self.current_node):
                    self.on_start_node_ancestor()
            elif self.current_node.is_composite:
                if not nodeutil.is_ancestor_or_self(self.range.end.node, self.current_node):
                    self.on_middle_node_ancestor()
                    is_deep = False
                else:
                    self.on_end_node_ancestor()
                    is_deep = True
            else:
                self.on_non_composite_node()
                is_deep = False

            old_node = self.current_node