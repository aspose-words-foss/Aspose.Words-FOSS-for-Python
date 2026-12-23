from __future__ import annotations

from typing import Iterator, TypeVar, overload

from aspose.words_foss.model.nodes.inodecollection import INodeCollection
from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.nodes.nodecollectionenumerator import NodeCollectionEnumerator
    from aspose.words_foss.model.nodes.nodematchers.nodematcher import NodeMatcher
    from aspose.words_foss.model.nodes.nodematchers.nodetypematcher import NodeTypeMatcher
    from aspose.words_foss.model.nodes import nodeutil
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    NodeCollectionEnumerator = _lazy_import(globals(), 'NodeCollectionEnumerator', 'aspose.words_foss.model.nodes.nodecollectionenumerator', 'NodeCollectionEnumerator')
    NodeTypeMatcher = _lazy_import(globals(), 'NodeTypeMatcher', 'aspose.words_foss.model.nodes.nodematchers.nodetypematcher', 'NodeTypeMatcher')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')

TNode = TypeVar("TNode", bound=Node)
TValue = TypeVar("TValue")


class NodeCollection(INodeCollection):

    @overload
    def __init__(self, container: CompositeNode, nodeType: NodeType, isDeep: bool, /) -> None: ...
    @overload
    def __init__(self, container: CompositeNode, nodeTypes: list[NodeType], isDeep: bool, /) -> None: ...
    @overload
    def __init__(self, container: CompositeNode, matcher: NodeMatcher, isDeep: bool, /) -> None: ...
    def __init__(self, container: CompositeNode, nodeType: NodeType | list[NodeType] | NodeMatcher, isDeep: bool, /) -> None:
        if isinstance(nodeType, NodeType):
            matcher = NodeTypeMatcher.get_matcher(nodeType)
        elif isinstance(nodeType, list):
            matcher = NodeTypeMatcher(nodeType)
        else:
            matcher = nodeType
        if container is None:
            raise ArgumentNullException("container")
        if matcher is None:
            raise ArgumentNullException("matcher")
        self.__current = None
        self.__container = container
        # SPEED Get the document only once.
        self.__document = container.document
        self.__matcher = matcher
        self.__is_deep = isDeep
        self.invalidate()

    def add(self, node: Node) -> None:
        if self.__is_deep:
            raise NotSupportedException("Adding nodes is not yet supported for deep node collections.")
        self.__container.append_child(node)

    def check_invalidate(self) -> None:
        if self.__initial_change_count != self.document_tree_change_count:
            self.invalidate()

    def clear(self) -> None:
        # When a node is removed, the enumerator remembers the previous node visited in the container
        # and so continues iterating from that node, not from the beginning of the container.
        for node in self:
            node.remove()

    @property
    def container(self) -> CompositeNode:
        return self.__container

    def contains(self, node: Node) -> bool:
        return self.index_of(node) != -1

    @property
    def count(self) -> int:
        self.check_invalidate()
        if self.__count == -1:
            self.__count = NodeCollectionEnumerator.get_count(self)
        return self.__count

    @property
    def document_tree_change_count(self) -> int:
        # The document is None when the container is an EmptyCompositeNode, so handle that properly.
        if self.__document is not None:
            return self.__document.tree_change_count
        return 0

    def find_matching_node(self, curNode: Node, isForward: bool) -> Node:
        while True:
            if self.__is_deep:
                curNode = self.traverse_deep(isForward, curNode)
            elif self.__matcher.is_skip_markup_nodes:
                curNode = self.traverse_flat_skip_markup_nodes(isForward, curNode)
            else:
                curNode = self.traverse_flat(isForward, curNode)
            if curNode is None or self.__matcher.is_match(curNode):
                break
        return curNode

    def get_current_node(self) -> Node:
        return self.__current

    def get_enumerator(self) -> Iterator[Node]:
        return NodeCollectionEnumerator(self)

    def __iter__(self) -> Iterator[Node]:
        return iter(self.get_enumerator())

    def get_matching_node(self, curNode: Node, isForward: bool) -> Node:
        self.__current = curNode
        while True:
            prev_visited = self.__current
            # WORDSNET-27401 Markup nodes are not skipped for subobjects of the parent markup node.
            is_skip_markup_nodes = (
                nodeutil.is_skip_markup_nodes_in_flat_enumeration(self.__container.node_type)
                and self.__matcher.is_skip_markup_nodes
            )
            if self.__is_deep:
                self.__current = self.traverse_deep(isForward, self.__current)
            elif is_skip_markup_nodes:
                self.__current = self.traverse_flat_skip_markup_nodes(isForward, self.__current)
            else:
                self.__current = self.traverse_flat(isForward, self.__current)
            if self.__current is None or self.__matcher.is_match(self.__current):
                break
        return prev_visited

    def get_next_matching_node(self, curNode: Node) -> Node:
        return self.get_matching_node(curNode, True)

    def get_node_enumerator(self) -> NodeCollectionEnumerator[TNode]:
        return NodeCollectionEnumerator(self)

    def get_nth_matching_node(self, startNode: Node, count: int) -> Node:
        # Decide whether we traverse forward or backward.
        is_forward = count > 0

        # Normalize count to positive.
        if count < 0:
            count = -count

        node = startNode
        for _ in range(count):
            node = self.find_matching_node(node, is_forward)
            if node is None:
                return None
        return node

    def index_of(self, node: Node) -> int:
        i = 0
        for cur_node in self:
            if node is cur_node:
                return i
            i += 1
        return -1

    def insert(self, index: int, node: Node) -> None:
        if self.__is_deep:
            raise NotSupportedException("Inserting nodes is not yet supported for deep node collections.")
        self.__container.insert_before(node, self[index])

    def invalidate(self) -> None:
        self.__initial_change_count = self.document_tree_change_count
        self.__cur_index = -1
        self.__cur_node = self.__container
        self.__count = -1

    def remove(self, node: Node) -> None:
        node.remove()

    def remove_at(self, index: int) -> None:
        self[index].remove()

    def to_array(self) -> list[Node]:
        return self.to_list()

    def to_list(self) -> list[TValue]:
        result: list[TValue] = []
        for node in self:
            result.append(node)
        return result

    def to_node_list(self) -> list[Node]:
        return self.to_list()

    def traverse_deep(self, isForward: bool, node: Node) -> Node:
        if isForward:
            return node.next_pre_order(self.__container)
        return node.previous_pre_order(self.__container)

    def traverse_flat(self, isForward: bool, node: Node) -> Node:
        if isForward:
            return self.__container.first_child if node is self.__container else node.next_sibling
        return self.__container.last_child if node is self.__container else node.previous_sibling

    def traverse_flat_skip_markup_nodes(self, isForward: bool, node: Node) -> Node:
        if isForward:
            result_node = (
                self.__container.first_non_markup_descendant
                if node is self.__container
                else node.next_non_markup_node_limited
            )
        else:
            result_node = (
                self.__container.last_non_markup_descendant
                if node is self.__container
                else node.previous_non_markup_node_limited
            )

        # WORDSNET-15251 It's a sibling traversal, so we should stay on a descendant's line.
        if result_node is self.__container.next_sibling or result_node is self.__container.previous_sibling:
            result_node = None

        return result_node

    def __getitem__(self, index: int) -> Node:
        self.check_invalidate()

        if index < 0:
            # Access from the end: convert the index into a positive index.
            index = self.count + index

            # If it is still negative, this means out of range.
            if index < 0:
                return None

        # Optimization: direct hit on the most recently accessed element.
        if self.__cur_index == index:
            return self.__cur_node

        # Optimization: navigate only the difference between the last and the new index.
        # mCurIndex is reset to -1 by invalidate, so 0 - (-1) gives 1, the index of the first child.
        diff = index - self.__cur_index
        node = self.get_nth_matching_node(self.__cur_node, diff)

        # Save results for the next optimization.
        if node is not None:
            self.__cur_index = index
            self.__cur_node = node

        return node


from inspect import getattr_static as _static

NodeCollection.__init__ = _api.keywords(_static(NodeCollection, '__init__'), False, [['container', 'nodeType', 'isDeep'], ['container', 'nodeTypes', 'isDeep'], ['container', 'matcher', 'isDeep']])
