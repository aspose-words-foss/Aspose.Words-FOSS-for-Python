from __future__ import annotations

from aspose.words_foss.model.nodes.navigation.nodefinder import NodeFinder
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')


class TocEntriesBookmarkDeferredRemover:
    def __init__(self) -> None:
        self.__current_field_bookmarks: list[TocEntriesBookmarkDeferredRemover.BookmarkWithParagraphOffset] = None
        self.__bookmark_names: list[str] = []
        self.__bookmark_nodes: list[Node] = []

    def freeze_bookmarks(self, field: Field) -> None:
        self.__current_field_bookmarks = None
        if field.type_ != FieldType.FieldTOC:
            return

        field_result_range = NodeRange(field.separator, field.end)
        self.__current_field_bookmarks = TocEntriesBookmarkDeferredRemover.BookmarkFinder.find(
            field_result_range, self.__bookmark_names)

    @staticmethod
    def get_paragraph(paragraph: Paragraph, offset: int) -> Paragraph:
        result = paragraph

        for _ in range(offset):
            next_node = result.next_non_annotation_sibling
            if next_node is None:
                break

            result = next_node

        return result

    def register_bookmark(self, bookmarkName: str) -> None:
        self.__bookmark_names.append(bookmarkName)

    def remove_frozen_bookmarks(self) -> None:
        for node in self.__bookmark_nodes:
            if node.parent_node is not None:
                node.remove()

    def restore_frozen_bookmarks(self, field: Field) -> None:
        if self.__current_field_bookmarks is None or len(self.__current_field_bookmarks) == 0:
            return

        field.ensure_separator(False)

        first_paragraph = field.separator.get_ancestor(NodeType.Paragraph)

        for i in range(len(self.__current_field_bookmarks) - 1, -1, -1):
            bookmark = self.__current_field_bookmarks[i]

            paragraph = self.get_paragraph(first_paragraph, bookmark.paragraph_offset)

            bookmark_node = bookmark.node
            paragraph.insert_after(bookmark_node, field.separator if paragraph is first_paragraph else None)

            self.__bookmark_nodes.append(bookmark_node)

    class BookmarkFinder(NodeFinder):
        def __init__(self, range: NodeRange, expectedBookmarkNames: list[str]) -> None:
            super().__init__(range, NodeType.BookmarkStart, NodeType.BookmarkEnd)
            self.__expected_bookmark_names: list[str] = expectedBookmarkNames
            self.__first_paragraph: Paragraph = range.start.node.get_ancestor(NodeType.Paragraph)
            self.__offsets: list[int] = []

        @staticmethod
        def find(range: NodeRange, expectedBookmarkNames: list[str]) -> list[TocEntriesBookmarkDeferredRemover.BookmarkWithParagraphOffset]:
            finder = TocEntriesBookmarkDeferredRemover.BookmarkFinder(range, expectedBookmarkNames)
            with finder:
                nodes = NodeFinder.find(finder)

                result = []
                for i, node in enumerate(nodes):
                    offset = finder.__offsets[i]
                    result.append(TocEntriesBookmarkDeferredRemover.BookmarkWithParagraphOffset(node, offset))

                return result

        def on_node_finding(self) -> bool:
            bookmark_node = self.current_node
            if bookmark_node.name not in self.__expected_bookmark_names:
                return False

            bookmark_paragraph = self.current_node.get_ancestor(NodeType.Paragraph)

            offset = 0
            paragraph = bookmark_paragraph
            while paragraph is not self.__first_paragraph:
                paragraph = paragraph.previous_sibling_of_type(NodeType.Paragraph)
                offset += 1

            self.__offsets.append(offset)

            return True

    class BookmarkWithParagraphOffset:
        def __init__(self, node: Node, paragraphOffset: int) -> None:
            self.__node: Node = node
            self.__paragraph_offset: int = paragraphOffset

        @property
        def node(self) -> Node:
            return self.__node

        @property
        def paragraph_offset(self) -> int:
            return self.__paragraph_offset