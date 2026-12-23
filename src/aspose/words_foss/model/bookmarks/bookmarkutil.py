from __future__ import annotations
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodeutil import is_cross_structure_annotation
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
else:
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    is_cross_structure_annotation = _lazy_import(globals(), 'is_cross_structure_annotation', 'aspose.words_foss.model.nodes.nodeutil', 'is_cross_structure_annotation')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')


def get_column_bookmark_first_cell(start: BookmarkStart, end: BookmarkEnd) -> Cell:
    table = get_column_bookmark_table(start, end)
    if table is None:
        return None

    # A column bookmark start is usually located at the beginning of the first paragraph of the first cell of
    # a row. If there is a child table in the first cell, MS Word places a bookmark start to its first cell.
    # If there is a row-level SDT, a bookmark start is located before the top-most SDT (displaced by it).

    row = None
    if start.node_level == NodeLevel.Row:
        # The bookmark start is before row or row-level SDT.
        row = start.next_non_markup_composite_limited
        if not isinstance(row, Row):
            row = None
    else:
        while True:
            node = row if row is not None else start
            row = node.get_ancestor(NodeType.Row)
            if row is None or row.parent_table is table:
                break

    if row is None:
        return None

    column = start.first_column if start.last_column >= start.first_column else start.last_column
    return row.cells[column] if column < row.cells.count else None


def get_column_bookmark_last_cell(start: BookmarkStart, end: BookmarkEnd) -> Cell:
    table = get_column_bookmark_table(start, end)
    if table is None:
        return None

    # A column bookmark end is usually located at the row level after the bookmark last row.
    # Old versions of AW placed such bookmark end to the next paragraph, i.e. to the first paragraph of the
    # first cell of the next row or to the first paragraph after the table.

    row = None
    if not end.is_ancestor_node(table):
        # The bookmark end is after the table, as the old versions of AW placed it.
        row = table.last_row
    else:
        node = end
        while True:
            prev_node = node.previous_non_markup_node_limited
            while prev_node is not None and is_cross_structure_annotation(prev_node):
                prev_node = prev_node.previous_non_markup_node_limited

            prev_row = prev_node if isinstance(prev_node, Row) else None
            if prev_row is not None and prev_row.parent_table is table:
                row = prev_row
                break

            node = node.parent_node
            if node is None or node is table:
                break

    if row is None:
        return None

    column = start.last_column if start.last_column >= start.first_column else start.first_column
    return row.cells[column] if column < row.cells.count else None


def get_column_bookmark_table(start: BookmarkStart, end: BookmarkEnd) -> Table:
    ancestor = Node.get_common_ancestor(start, end)
    if ancestor.node_type == NodeType.Row:
        return ancestor.parent_table

    if ancestor.node_type == NodeType.Table:
        return ancestor

    # A bookmark end may be outside of a table. But a bookmark start is always located inside a bookmarked table.
    # Therefore, get the topmost ancestor table of the bookmark start, which is a descendant of the common
    # ancestor. Always take the nearest ancestor table as a fallback for unconventional bookmark nodes positions.

    bookmark_table = start.get_ancestor(NodeType.Table)
    if bookmark_table is None:
        return None

    while True:
        table = bookmark_table.get_ancestor(NodeType.Table)
        if table is not None and table.is_ancestor_node(ancestor):
            bookmark_table = table
        else:
            break

    return bookmark_table