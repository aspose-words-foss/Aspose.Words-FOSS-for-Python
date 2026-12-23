from __future__ import annotations

from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.words_foss.model.nodes.indexing.chunkedstring import ChunkedString
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.nodes.indexing.indexeraction import IndexerAction
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.indexing.nodeindex import NodeIndex
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    ChunkedString = _lazy_import(globals(), 'ChunkedString', 'aspose.words_foss.model.nodes.indexing.chunkedstring', 'ChunkedString')
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    IndexerAction = _lazy_import(globals(), 'IndexerAction', 'aspose.words_foss.model.nodes.indexing.indexeraction', 'IndexerAction')
    NodeIndex = _lazy_import(globals(), 'NodeIndex', 'aspose.words_foss.model.nodes.indexing.nodeindex', 'NodeIndex')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')


def _utf16_length(text: str) -> int:
    # C# Length counts UTF-16 code units; a character outside the BMP is two.
    return len(text.encode("utf-16-le", "surrogatepass")) // 2


class NodeIndexer:
    @overload
    def __init__(self, rootNode: Node, /) -> None: ...
    @overload
    def __init__(self, nodeList: list[Node], /) -> None: ...
    @overload
    def __init__(self, nodeRange: NodeRange, /) -> None: ...
    @overload
    def __init__(self, nodeRange: NodeRange, rootNode: Node, /) -> None: ...
    def __init__(self, rootNode: Node | list[Node] | NodeRange, rootNode_2: Node = ..., /) -> None:
        self.__cached_position: int = -1
        self.__cached_index: int = -1
        self.__positions: NodeIndex = NodeIndex()
        self.__sb: StringBuilder = StringBuilder()
        self.__text: ChunkedString = None
        self.__root_node: Node = None
        self.__list: list[Node] = None
        self.__node_range: NodeRange = None

        if rootNode_2 is not ...:
            self.__node_range = rootNode
            self.root_node = rootNode_2
        elif isinstance(rootNode, NodeRange):
            self.__node_range = rootNode
            self.root_node = None
        elif isinstance(rootNode, list):
            self.__list = rootNode
        else:
            self.root_node = rootNode

    @overload
    def add(self, key: int, value: Node, /) -> None: ...
    @overload
    def add(self, position: int, node: Node, text: str, /) -> None: ...
    def add(self, key: int, value: Node, text: str = ..., /) -> None:
        if text is ...:
            self.__positions.add(key, value)
            self.invalidate_cache()
        else:
            self.__sb.append(text)
            self.__positions.add(key, value)

    def build_index(self, node: Node, position: int) -> int:
        action = self.on_node(node)

        # Ignore node completely.
        if action == IndexerAction.Ignore:
            return 0

        # Whole node is collapsed.
        if action == IndexerAction.Collapse:
            node_text = self.get_text(node)
            self.add(position, node, node_text)
            return _utf16_length(node_text)

        if node.is_composite:
            composite_length = 0

            composite_node = node

            for child_node in composite_node.get_child_nodes(NodeType.Any, False):
                length = self.build_index(child_node, position)

                position += length
                composite_length += length

            action = self.on_node(composite_node)
            if action != IndexerAction.Skip:
                end_text = self.get_end_text(composite_node)
                end_length = _utf16_length(end_text)
                if end_length > 0:
                    self.add(position, composite_node, end_text)
                    composite_length += end_length

            return composite_length
        else:
            if action != IndexerAction.Skip:
                text = self.get_text(node)
                text_length = _utf16_length(text)

                if text_length > 0:
                    self.add(position, node, text)

                return text_length

            return 0

    def get_cached_index_from_position(self, position: int) -> int:
        if position != self.__cached_position:
            self.__cached_position = position
            self.__cached_index = self.get_index_from_position(position)

        return self.__cached_index

    def get_end_text(self, node: CompositeNode) -> str:
        return node.get_end_text()

    def get_index_from_position(self, position: int) -> int:
        # This algorithm is adopted from the .NET BinarySearch function.
        lo = 0
        hi = self.__positions.count

        while lo <= hi:
            i = (lo + hi) >> 1

            start = self.__positions.get_key(i)
            end = self.__positions.get_key(i + 1) if (i + 1) < self.__positions.count else 2147483647

            if position < start:
                # Position is before this node, make next iteration to look closer to the beginning.
                hi = i - 1
            elif position >= end:
                # Position is after this node, make next iteration to look close to the end.
                lo = i + 1
            else:
                # Return position.
                return i

        return 0

    def get_node_by_position(self, position: int) -> Node:
        return self.__positions.get_by_index(self.get_cached_index_from_position(position))

    def get_node_start_by_position(self, position: int) -> int:
        return self.__positions.get_key(self.get_cached_index_from_position(position))

    def get_text(self, node: Node) -> str:
        return node.get_text()

    def insert_and_update(self, key: int, node: Node, text: str) -> None:
        self.__positions.shift(key, _utf16_length(text))
        self.__positions.add(key, node)

        self.__text.insert(key, text)

        self.invalidate_cache()

    def invalidate_cache(self) -> None:
        self.__cached_index = -1
        self.__cached_position = -1

    def on_node(self, node: Node) -> IndexerAction:
        return IndexerAction.None_

    @property
    def positions(self) -> SortedIntegerListGeneric[Node]:
        return self.__positions

    def remove(self, key: int) -> None:
        self.__positions.remove(key)
        self.invalidate_cache()

    def replace(self, key: int, newKey: int, value: Node) -> None:
        self.__positions.replace(key, newKey, value)
        self.invalidate_cache()

    @property
    def root_node(self) -> Node:
        return self.__root_node

    @root_node.setter
    def root_node(self, value: Node) -> None:
        self.__root_node = value

    @property
    def text(self) -> ChunkedString:
        if self.__text is None:
            self.__text = ChunkedString(self.__sb.to_string())

        return self.__text

    def update(self) -> None:
        self.__sb.length = 0
        self.__text = None
        self.__positions.clear()
        self.invalidate_cache()

        if self.__node_range is not None:
            self.update_range_indexes()
        elif self.__list is not None:
            position = 0
            for node in self.__list:
                self.root_node = node
                length = self.build_index(node, position)
                position += length
        else:
            self.build_index(self.root_node, 0)

    def update_range_indexes(self) -> None:
        if self.root_node is None:
            cur_position = self.__node_range.start.clone()
        else:
            cur_position = DocumentPosition(self.root_node)

        if not self.__node_range.is_start_included and self.root_node is None:
            cur_position.move_next(True)

        text_position = 0
        ignore_parent = None

        while (cur_position.node is not self.__node_range.end.node) or (self.__node_range.is_end_included and not cur_position.is_end):
            cur_position.move(None, True, True, True, False, True)

            node = cur_position.node

            if self.root_node is not None and not node.is_ancestor_node(self.root_node):
                break

            if ignore_parent is not None:
                if (node is ignore_parent) or node.is_ancestor_node(ignore_parent):
                    continue

                ignore_parent = None

            if not cur_position.is_end:
                action = self.on_node(node)
                if action == IndexerAction.Collapse:
                    ignore_parent = node
                elif action == IndexerAction.Ignore:
                    ignore_parent = node
                continue

            text = self.get_end_text(node) if node.is_composite else self.get_text(node)

            text_length = _utf16_length(text)
            if text_length > 0:
                self.add(text_position, node, text)
                text_position += text_length