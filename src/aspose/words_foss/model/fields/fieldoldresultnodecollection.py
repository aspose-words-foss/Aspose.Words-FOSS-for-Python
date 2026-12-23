from __future__ import annotations

from typing import overload

from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.collections.generic.isetgeneric import ISetGeneric
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')


class FieldOldResultNodeCollection:
    class EdgeCloningListener(INodeCloningListener):
        def __init__(self, start: Node, end: Node) -> None:
            self.__start_source = start
            self.__end_source = end
            self.__start_clone = None
            self.__end_clone = None

        @property
        def end_clone(self) -> Node:
            return self.__end_clone

        @end_clone.setter
        def end_clone(self, value: Node) -> None:
            self.__end_clone = value

        @property
        def start_clone(self) -> Node:
            return self.__start_clone

        @start_clone.setter
        def start_clone(self, value: Node) -> None:
            self.__start_clone = value

        def notify_node_cloned(self, source: Node, clone: Node) -> None:
            if source is self.__start_source:
                self.start_clone = clone
            if source is self.__end_source:
                self.end_clone = clone

    def __init__(self, field: 'Field') -> None:
        self.__cloned_root = None
        node_range = field.get_field_result_range()
        if node_range.is_void:
            self.__range = NodeRange.Void
            return

        start = node_range.start.node
        end = node_range.end.node

        listener = FieldOldResultNodeCollection.EdgeCloningListener(start, end)

        self.__cloned_root = FieldOldResultNodeCollection.clone_sub_tree(start, end, listener)

        self.__range = NodeRange(listener.start_clone, False, listener.end_clone, False)

    @overload
    @staticmethod
    def clone_sub_tree(start: Node, end: Node, listener: INodeCloningListener, /) -> Node: ...
    @overload
    @staticmethod
    def clone_sub_tree(node: Node, startAncestors: ISetGeneric[Node], endAncestors: ISetGeneric[Node], listener: INodeCloningListener, /) -> Node: ...
    @staticmethod
    def clone_sub_tree(start: Node, end: Node | ISetGeneric[Node], listener: INodeCloningListener | ISetGeneric[Node], listener_4: INodeCloningListener = ..., /) -> Node:
        if listener_4 is Ellipsis:
            root = Node.get_common_ancestor(start, end)

            start_ancestors = FieldOldResultNodeCollection.get_ancestors(start, root)
            end_ancestors = FieldOldResultNodeCollection.get_ancestors(end, root)

            return FieldOldResultNodeCollection.clone_sub_tree(root, start_ancestors, end_ancestors, listener)

        node = start
        start_ancestors = end
        end_ancestors = listener
        listener = listener_4

        node_clone = node.clone(False, listener)

        if node.is_composite:
            composite_node = node
            composite_clone = node_clone

            is_start_branch_found = start_ancestors is None
            child = composite_node.first_child
            while child is not None:
                if is_start_branch_found:
                    if end_ancestors is not None and end_ancestors.contains(child):
                        composite_clone.append_child_for_load(
                            FieldOldResultNodeCollection.clone_sub_tree(child, None, end_ancestors, listener))
                        break

                    composite_clone.append_child_for_load(child.clone(True))
                else:
                    if start_ancestors.contains(child):
                        composite_clone.append_child_for_load(
                            FieldOldResultNodeCollection.clone_sub_tree(child, start_ancestors, None, listener))
                        is_start_branch_found = True

                child = child.next_sibling

        return node_clone

    @staticmethod
    def create(field: 'Field') -> FieldOldResultNodeCollection:
        return FieldOldResultNodeCollection(field)

    @staticmethod
    def get_ancestors(node: Node, root: Node) -> ISetGeneric[Node]:
        ancestors = HashSetGeneric()

        current_node = node
        while current_node is not None:
            ancestors.add(current_node)

            if current_node is root:
                break

            current_node = current_node.parent_node

        return ancestors

    @property
    def range(self) -> NodeRange:
        return self.__range