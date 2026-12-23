from __future__ import annotations
from typing import overload

from aspose.words_foss.model.bookmarks.bookmark_partial_part_1 import Bookmark_partial_part_1
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.text.run import Run
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.nodes.annotationutil import get_annotation_range_bound
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkfinder import BookmarkFinder
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.nodeutil import is_bookmark_node
    from aspose.words_foss.model.nodes.nodeutil import is_cell_level_node
    from aspose.words_foss.model.nodes.nodeutil import is_cross_structure_annotation
    from aspose.words_foss.model.nodes.nodeutil import is_inline_level_node
    from aspose.words_foss.model.nodes.nodeutil import is_row_level_node
    from aspose.words_foss.model.nodes.rangebound import RangeBound
    from aspose.words_foss.model.text.runpr import RunPr
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    get_annotation_range_bound = _lazy_import(globals(), 'get_annotation_range_bound', 'aspose.words_foss.model.nodes.annotationutil', 'get_annotation_range_bound')
    BookmarkFinder = _lazy_import(globals(), 'BookmarkFinder', 'aspose.words_foss.model.bookmarks.bookmarkfinder', 'BookmarkFinder')
    BookmarkStart = _lazy_import(globals(), 'BookmarkStart', 'aspose.words_foss.model.bookmarks.bookmarkstart', 'BookmarkStart')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    is_bookmark_node = _lazy_import(globals(), 'is_bookmark_node', 'aspose.words_foss.model.nodes.nodeutil', 'is_bookmark_node')
    is_cell_level_node = _lazy_import(globals(), 'is_cell_level_node', 'aspose.words_foss.model.nodes.nodeutil', 'is_cell_level_node')
    is_cross_structure_annotation = _lazy_import(globals(), 'is_cross_structure_annotation', 'aspose.words_foss.model.nodes.nodeutil', 'is_cross_structure_annotation')
    is_inline_level_node = _lazy_import(globals(), 'is_inline_level_node', 'aspose.words_foss.model.nodes.nodeutil', 'is_inline_level_node')
    is_row_level_node = _lazy_import(globals(), 'is_row_level_node', 'aspose.words_foss.model.nodes.nodeutil', 'is_row_level_node')
    RangeBound = _lazy_import(globals(), 'RangeBound', 'aspose.words_foss.model.nodes.rangebound', 'RangeBound')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class Bookmark(Bookmark_partial_part_1):
    ErrorBookmarkNotDefined: str = "Error! Bookmark not defined."
    MaxNameLength: int = 40
    GoBackBookmarkName: str = "_GoBack"

    @overload
    def __init__(self, bookmarkStart: BookmarkStart, /) -> None: ...
    @overload
    def __init__(self, bookmarkStart: BookmarkStart, bookmarkEnd: BookmarkEnd, /) -> None: ...
    def __init__(self, bookmarkStart: BookmarkStart, bookmarkEnd: BookmarkEnd = ..., /) -> None:
        argumentutil.check_not_null(bookmarkStart, "bookmarkStart")
        self.__bookmark_start = bookmarkStart
        self.__bookmark_end = None
        if bookmarkEnd is not ...:
            argumentutil.check_not_null(bookmarkEnd, "bookmarkEnd")
            self.__bookmark_end = bookmarkEnd

    @property
    def bookmark_end(self) -> BookmarkEnd:
        if self.__bookmark_end is None:
            self.__bookmark_end = BookmarkFinder.fetch_bookmark_end(
                self.__bookmark_start.get_topmost_ancestor(),
                self.name,
                self.__bookmark_start,
            )
        return self.__bookmark_end

    @property
    def bookmark_start(self) -> BookmarkStart:
        return self.__bookmark_start

    @staticmethod
    def create_node_range(startBound: RangeBound, endBound: RangeBound, bookmarkStart: BookmarkStart) -> NodeRange:
        return NodeRange(
            startBound.node,
            startBound.is_node_included,
            endBound.node,
            endBound.is_node_included,
            bookmarkStart,
        )

    @property
    def first_column(self) -> int:
        return self.__bookmark_start.first_column

    def get_bookmark_end_cell_bound(self) -> Cell:
        cell_bound = None
        row = self.bookmark_end.get_ancestor(NodeType.Row)
        table = self.bookmark_start.get_ancestor(NodeType.Table)

        # Make sure ancestor row does not belong to outer table.
        if row is not None and row.parent_table is not table:
            row = None

        # BookmarkEnd can be located between the rows, after the last row and in the paragraph after the table.
        if row is None:
            previous = self.bookmark_end.previous_non_annotation_sibling
            row = previous if isinstance(previous, Row) else None
            if row is None and table is not None:
                row = table.last_row

        if row is not None:
            if self.first_column >= row.cells.count and self.last_column >= row.cells.count:
                return None

            last_column_out_of_range = row.cells.count <= self.last_column
            cell_bound = row.last_cell if last_column_out_of_range else row.cells[self.last_column]

            bookmark_start_row = self.bookmark_start.get_ancestor(NodeType.Row)
            bookmark_start_row = bookmark_start_row if isinstance(bookmark_start_row, Row) else None
            if (bookmark_start_row is not None
                    and bookmark_start_row.is_above(row)
                    and self.bookmark_end.is_above(cell_bound)):
                row = row.previous_row
                cell_bound = row.last_cell if last_column_out_of_range else row.cells[self.last_column]

        return cell_bound

    def get_bookmark_start_cell_bound(self) -> Cell:
        cell_bound = None
        row = self.bookmark_start.get_ancestor(NodeType.Row)
        row = row if isinstance(row, Row) else None

        if row is not None:
            if self.first_column >= row.cells.count and self.last_column >= row.cells.count:
                return None

            if self.last_column < self.first_column:
                cell_bound = row.cells[self.last_column]
            else:
                cell_bound = row.cells[self.first_column]

        return cell_bound

    def get_column_range_bound(self, forRangeStart: bool) -> RangeBound:

        if forRangeStart:
            cell_bound = self.get_bookmark_start_cell_bound()
        else:
            cell_bound = self.get_bookmark_end_cell_bound()

        if cell_bound is None:
            return None
        return RangeBound(cell_bound, True, None, None)

    def get_most_wide_node_range(self) -> NodeRange:
        node_range = self.get_node_range()

        start = node_range.start.node
        if start.node_type == NodeType.BookmarkStart and not start.is_column:
            while (start.previous_sibling is not None
                    and start.previous_sibling.node_type == NodeType.BookmarkStart
                    and not start.previous_sibling.is_column):
                start = start.previous_sibling

        end = node_range.end.node
        if end.node_type == NodeType.BookmarkEnd:
            while end.next_sibling is not None and end.next_sibling.node_type == NodeType.BookmarkEnd:
                end = end.next_sibling

        return NodeRange(
            start,
            start.node_type == NodeType.BookmarkStart,
            end,
            end.node_type == NodeType.BookmarkEnd,
            start if isinstance(start, BookmarkStart) else None,
        )

    @overload
    def get_node_range(self) -> NodeRange: ...
    @overload
    def get_node_range(bookmarkStart: BookmarkStart, bookmarkEnd: BookmarkEnd, /) -> NodeRange: ...
    def get_node_range(self, bookmarkStart: BookmarkStart = ..., bookmarkEnd: BookmarkEnd = ..., /) -> NodeRange:
        if isinstance(self, Bookmark):
            bookmark_start = self.__bookmark_start
            bookmark_end = self.bookmark_end
        else:
            # Static form: the first argument arrives as self, the second as bookmarkStart.
            bookmark_start = self
            bookmark_end = bookmarkStart

        start_bound = get_annotation_range_bound(bookmark_start, True)
        if bookmark_end.displaced_by != DisplacedByType.Unspecified:
            end_bound = get_annotation_range_bound(bookmark_end, False)
        else:
            end_bound = RangeBound(Bookmark.get_node_range_end_node(bookmark_start, bookmark_end), False)
        if start_bound is None or end_bound is None:
            return NodeRange.Void

        node_range = Bookmark.create_node_range(start_bound, end_bound, bookmark_start)

        field_char_count = 0
        for node in node_range:
            is_field_code_end = False
            if node.node_type == NodeType.FieldStart:
                field_char_count += 1
            elif node.node_type == NodeType.FieldSeparator:
                is_field_code_end = True
            elif node.node_type == NodeType.FieldEnd:
                is_field_code_end = not node.has_separator

            if is_field_code_end:
                if field_char_count == 0:
                    # The bookmark starts within a field code. Let's complete or truncate the range from start.
                    start_node = Bookmark.get_node_range_start_node(start_bound, node)
                    return NodeRange(
                        start_node,
                        True,
                        end_bound.node,
                        end_bound.is_node_included,
                        bookmark_start,
                    )
                field_char_count -= 1

        return node_range

    @staticmethod
    def get_node_range_end_node(bookmarkStart: BookmarkStart, bookmarkEnd: BookmarkEnd) -> Node:
        # If a bookmark end is at beginning of the first row or cell of a table, it is equivalent to
        # a bookmark before the table: the table should not be included in the range.
        parent = bookmarkEnd.parent_node
        if ((parent.node_type != NodeType.Paragraph or not is_cell_level_node(parent.parent_node))
                and not is_cell_level_node(parent)
                and not is_row_level_node(parent)
                and bookmarkEnd.node_level != NodeLevel.Row):
            return bookmarkEnd

        # Move upward until:
        # - a parent which is not the first child (excluding other bookmark and comment starts/ends) itself is met or
        # - a parent which contains the specified bookmark start is met.
        end_node = bookmarkEnd
        while True:
            node = end_node.parent_node.first_child
            while node is not end_node:
                if node is bookmarkStart or not is_cross_structure_annotation(node):
                    return end_node
                node = node.next_sibling
            end_node = end_node.parent_node

    @staticmethod
    def get_node_range_start_node(startBound: RangeBound, fieldCodeEnd: Node) -> Node:
        # If the first item of a bookmark is a field, then the bookmark's start is sometimes placed after the field's
        # start by MS Word. But we need to consider such fields either. On the other hand, if the bookmark starts
        # inside a field code, it may not occupy the whole field, so we should not consider the field in this case.
        # So let's move backward from the bookmark's start until any inline node and if this node is the field's start,
        # then consider the whole field, otherwise consider its result only. Note, that other cross-structure annotation
        # nodes should be ignored while searching.
        if startBound.is_node_included:
            position = DocumentPosition.create_position_before(startBound.node)
        else:
            position = DocumentPosition.create_position_after(startBound.node)

        while position.move(None, False, True, True, False, False):
            node = position.node
            if is_inline_level_node(node) and not is_cross_structure_annotation(node):
                return node if node.node_type == NodeType.FieldStart else fieldCodeEnd

        return fieldCodeEnd

    def get_range_bound(self, forRangeStart: bool) -> RangeBound:
        bookmark_bound = self.bookmark_start if forRangeStart else self.bookmark_end

        if self.is_column:
            return self.get_column_range_bound(forRangeStart)
        return get_annotation_range_bound(bookmark_bound, forRangeStart)

    def get_text(self, isFieldResultMode: bool) -> str:
        start_bound = self.get_range_bound(True)
        end_bound = self.get_range_bound(False)
        if start_bound is None or end_bound is None:
            return ""

        from aspose.words_foss.model.nodes.manipulation.nodetextcollector import NodeTextCollector

        return NodeTextCollector.get_text(
            start_bound.node,
            start_bound.is_node_included,
            end_bound.node,
            end_bound.is_node_included,
            isFieldResultMode,
        )

    @property
    def is_column(self) -> bool:
        return self.__bookmark_start.is_column

    @property
    def last_column(self) -> int:
        return self.__bookmark_start.last_column

    @property
    def name(self) -> str:
        return self.bookmark_start.name

    @name.setter
    def name(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")

        # Need to change end name before start name since bookmark end is looked up using start name.
        self.bookmark_end.set_name_internal(value)
        self.bookmark_start.set_name_internal(value)

    def prepare_cell(self, cell: Cell) -> None:
        first_para = cell.first_paragraph

        # Word moves bookmarkStarts to the first paragraph from other paragraphs.
        for i in range(1, cell.paragraphs.count):
            for child in cell.paragraphs[i]:
                if child.node_type == NodeType.BookmarkStart:
                    first_para.append_child(child)

        cell.get_child_nodes(NodeType.Any, False).clear()

        # Prepare first paragraph.
        for child in first_para.get_child_nodes(NodeType.Any, False):
            if not is_bookmark_node(child):
                child.remove()

    def remove(self) -> None:
        self.bookmark_end.remove()
        self.bookmark_start.remove()

    def set_column_bookmark_text(self, text: str) -> None:

        # Word ignores end of cell character.
        text = text.replace(controlchar.Cell, "")

        # WORDSNET-24087 Take sibling Row as a parent in case when
        # bookmark is placed just inside a Table to mimic Word.
        if self.bookmark_start.parent_node.node_type == NodeType.Table:
            row = self.bookmark_start.next_sibling_of_type(NodeType.Row)
        else:
            row = self.bookmark_start.get_ancestor(NodeType.Row)
            row = row if isinstance(row, Row) else None

        if row is not None:
            # Word throws an exception here. Maybe we should throw an exception too.
            if self.first_column >= row.cells.count and self.last_column >= row.cells.count:
                return

            column = self.first_column if self.last_column > self.first_column else self.last_column

            cell = row.cells[column]
            para = cell.first_paragraph
            run_pr = para.first_run.run_pr if para.runs.count > 0 else RunPr()

            self.prepare_cell(cell)

            if text:
                run = Run(self.bookmark_start.document, text, run_pr)
                para.append_child(run)

            cell.insert_after(para, None)


from inspect import getattr_static as _static

Bookmark.__init__ = _api.keywords(_static(Bookmark, '__init__'), False, [['bookmarkStart'], ['bookmarkStart', 'bookmarkEnd']])
