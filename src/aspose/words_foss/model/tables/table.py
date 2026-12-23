from __future__ import annotations
from aspose.words_foss.model.tables.table_partial_part_1 import Table_partial_part_1
from aspose.words_foss.model.tables.table_partial_part_2 import Table_partial_part_2
from aspose.words_foss.model.tables.table_partial_part_3 import Table_partial_part_3
from aspose.words_foss.model.tables.table_partial_part_4 import Table_partial_part_4

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.tables.rowcollection import RowCollection
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    RowCollection = _lazy_import(globals(), 'RowCollection', 'aspose.words_foss.model.tables.rowcollection', 'RowCollection')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cell import Cell
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.tables.row import Row
    from aspose.words_foss.model.document.visitoraction import VisitorAction


class Table(Table_partial_part_1, Table_partial_part_2, Table_partial_part_3, Table_partial_part_4, CompositeNode):
    MaxColumns: int = 63
    InitialCellSpacing: int = 7

    def __init__(self, doc: DocumentBase) -> None:
        self.__rows_cache: RowCollection = None
        self.__table_pr: TablePr = None
        super().__init__(doc)

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_table_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_table_start(self)

    def can_insert(self, newChild: Node) -> bool:
        return nodeutil.is_row_level_node(newChild)

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return CompositeNode.clone(self, isCloneChildren)
        lhs: Table = CompositeNode.clone(self, isCloneChildren, cloningListener)
        if self.__table_pr is not None:
            lhs.__table_pr = attrcollectionextension.clone(self.__table_pr)
        lhs.__rows_cache = None
        return lhs

    @property
    def first_row(self) -> Row:
        # SPEED for RTF export: the first non-markup composite descendant is the first row.
        return self.first_non_markup_composite_descendant

    def get_cell(self, columnIndex: int, rowIndex: int) -> Cell:
        rows = self.rows
        if rowIndex < 0 or rowIndex >= rows.count:
            return None
        cells = rows[rowIndex].cells
        if columnIndex < 0 or columnIndex >= cells.count:
            return None
        return cells[columnIndex]

    @property
    def has_cells(self) -> bool:
        rows = self.rows
        for i in range(rows.count):
            cells = rows[i].cells
            if cells.count > 0:
                return True
        return False

    @property
    def is_floating(self) -> bool:
        rows = self.rows
        return rows.count > 0 and rows[0].table_pr.is_floating

    @property
    def is_nested(self) -> bool:
        # A table created by node cloning has no parent; it is treated as not nested.
        parent = self.first_non_markup_parent_node
        if parent is None:
            return False
        return parent.node_type == NodeType.Cell

    @property
    def node_type(self) -> NodeType:
        return NodeType.Table

    @property
    def rows(self) -> RowCollection:
        if self.__rows_cache is None:
            self.__rows_cache = RowCollection(self)
        return self.__rows_cache

    @property
    def table_pr(self) -> TablePr:
        # Instantiate at first access.
        if self.__table_pr is None:
            self.__table_pr = TablePr()
        return self.__table_pr


from inspect import getattr_static as _static

Table.clone = _api.keywords(_static(Table, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
