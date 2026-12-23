from __future__ import annotations

from enum import IntEnum

from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
    from aspose.words_foss.model.nodes.navigation.nodefinder import NodeFinder
    from aspose.words_foss.model.nodes import nodeutil
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    NodeEnumerator = _lazy_import(globals(), 'NodeEnumerator', 'aspose.words_foss.model.nodes.navigation.nodeenumerator', 'NodeEnumerator')
    NodeFinder = _lazy_import(globals(), 'NodeFinder', 'aspose.words_foss.model.nodes.navigation.nodefinder', 'NodeFinder')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')


class FieldResultBookmarsPreserver:
    class Position(IntEnum):
        Unknown = 0
        Leading = 1
        Middle = 2
        Trailing = 3

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    class FieldResultBookmarkNode:
        def __init__(self, node: Node) -> None:
            self.__node = node
            self.__position = FieldResultBookmarsPreserver.Position.Unknown
            self.__bookmark_name = node.name

        @property
        def bookmark_name(self) -> str:
            return self.__bookmark_name

        @property
        def node(self) -> Node:
            return self.__node

        @property
        def position(self) -> FieldResultBookmarsPreserver.Position:
            return self.__position

        @position.setter
        def position(self, value: FieldResultBookmarsPreserver.Position) -> None:
            self.__position = value

    def __init__(self, field: Field) -> None:
        self.__nodes: list[FieldResultBookmarsPreserver.FieldResultBookmarkNode] = []
        self.__is_leading: bool = True
        self.__field: Field = field

        self.store()

    def extract_field_result_bookmark_names(self) -> HashSetGeneric[str]:
        new_field_result_range = self.__field.get_field_result_range()
        bookmark_nodes = NodeFinder.find_nodes(new_field_result_range, NodeType.BookmarkStart, NodeType.BookmarkEnd)

        unpaired_bookmarks = HashSetGeneric()
        complete_bookmarks = HashSetGeneric()

        for node in bookmark_nodes:
            bookmark_name = node.name
            name_lower_invariant = bookmark_name.lower()
            if unpaired_bookmarks.contains(name_lower_invariant):
                unpaired_bookmarks.remove(name_lower_invariant)
                complete_bookmarks.add(bookmark_name)
            else:
                unpaired_bookmarks.add(name_lower_invariant)

        return complete_bookmarks

    @staticmethod
    def find_by_bookmark_name(name: str, nodes: list[FieldResultBookmarsPreserver.FieldResultBookmarkNode]) -> FieldResultBookmarsPreserver.FieldResultBookmarkNode:
        for node in nodes:
            if node.bookmark_name == name:
                return node

        return None

    def mark_leading_bookmark_nodes(self, node: Node) -> None:
        if not self.__is_leading:
            return

        if nodeutil.is_cross_structure_annotation(node):
            return

        self.__is_leading = False

        self.mark_unknown_as(FieldResultBookmarsPreserver.Position.Leading)

    def mark_middle_bookmark_nodes(self, node: Node) -> None:
        if self.__is_leading:
            return

        if nodeutil.is_cross_structure_annotation(node):
            return

        self.mark_unknown_as(FieldResultBookmarsPreserver.Position.Middle)

    def mark_trailing_bookmark_nodes(self) -> None:
        self.mark_unknown_as(FieldResultBookmarsPreserver.Position.Trailing)

    def mark_unknown_as(self, position: FieldResultBookmarsPreserver.Position) -> None:
        for node in self.__nodes:
            if node.position != FieldResultBookmarsPreserver.Position.Unknown:
                continue

            node.position = position

    def restore(self) -> None:
        skip_bookmark_names = self.extract_field_result_bookmark_names()

        for index in range(len(self.__nodes)):
            node = self.__nodes[index]

            if skip_bookmark_names.contains(node.bookmark_name):
                continue

            if (node.position == FieldResultBookmarsPreserver.Position.Middle) or (node.position == FieldResultBookmarsPreserver.Position.Trailing):
                self.__field.end.insert_previous(node.node)

        for index in range(len(self.__nodes) - 1, -1, -1):
            node = self.__nodes[index]

            if skip_bookmark_names.contains(node.bookmark_name):
                continue

            if node.position == FieldResultBookmarsPreserver.Position.Leading:
                self.__field.separator.insert_next(node.node)

    def sanitize(self) -> None:
        unpaired_nodes = []
        for index in range(len(self.__nodes) - 1, -1, -1):
            field_result_bookmark_node = self.__nodes[index]
            if field_result_bookmark_node.position != FieldResultBookmarsPreserver.Position.Middle:
                continue

            pair = self.find_by_bookmark_name(field_result_bookmark_node.bookmark_name, unpaired_nodes)
            if pair is None:
                unpaired_nodes.append(field_result_bookmark_node)
            else:
                unpaired_nodes.remove(pair)
                self.__nodes.remove(pair)
                self.__nodes.remove(field_result_bookmark_node)

    def store(self) -> None:
        if not self.__field.has_separator:
            return

        old_field_result_range = self.__field.get_field_result_range()
        with NodeEnumerator(old_field_result_range) as enumerator:
            while enumerator.move_to_next_node():
                self.mark_leading_bookmark_nodes(enumerator.current_node)
                self.mark_middle_bookmark_nodes(enumerator.current_node)

                self.store_bookmark_node(enumerator.current_node)

            self.mark_trailing_bookmark_nodes()

        self.sanitize()

    def store_bookmark_node(self, node: Node) -> None:
        if not nodeutil.is_bookmark_node(node):
            return

        if node.name == Bookmark.GoBackBookmarkName:
            return

        self.__nodes.append(FieldResultBookmarsPreserver.FieldResultBookmarkNode(node))
