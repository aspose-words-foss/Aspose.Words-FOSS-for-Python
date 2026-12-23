from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.formatting.icellattrsource import ICellAttrSource
from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.document import wordutil
    from aspose.words_foss.model.tables.cellformat import CellFormat
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraphcollection import ParagraphCollection
    from aspose.words_foss.model.tables.tablecollection import TableCollection
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')
    CellFormat = _lazy_import(globals(), 'CellFormat', 'aspose.words_foss.model.tables.cellformat', 'CellFormat')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    CellPr = _lazy_import(globals(), 'CellPr', 'aspose.words_foss.model.tables.cellpr', 'CellPr')
    IComplexAttr = _lazy_import(globals(), 'IComplexAttr', 'aspose.words_foss.model.formatting.icomplexattr', 'IComplexAttr')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    ParagraphCollection = _lazy_import(globals(), 'ParagraphCollection', 'aspose.words_foss.model.text.paragraphcollection', 'ParagraphCollection')
    TableCollection = _lazy_import(globals(), 'TableCollection', 'aspose.words_foss.model.tables.tablecollection', 'TableCollection')


class Cell(CompositeNode, ICellAttrSource, ITrackableNode):
    @overload
    def __init__(self, doc: DocumentBase, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, cellPr: CellPr, /) -> None: ...
    def __init__(self, doc: DocumentBase, cellPr: CellPr = ..., /) -> None:
        CompositeNode.__init__(self, doc)
        if cellPr is ...:
            cellPr = CellPr()
        self.__cell_pr: CellPr = cellPr
        self.__cell_format: CellFormat | None = None
        self.__paragraphs: ParagraphCollection | None = None
        self.__tables: TableCollection | None = None

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_cell_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_cell_start(self)

    def can_insert(self, newChild: Node) -> bool:
        return nodeutil.is_block_level_node(newChild)

    @property
    def cell_format(self) -> CellFormat:
        if self.__cell_format is None:
            self.__cell_format = CellFormat(self)
        return self.__cell_format

    @property
    def cell_pr(self) -> CellPr:
        return self.__cell_pr

    @cell_pr.setter
    def cell_pr(self, value: CellPr) -> None:
        self.__cell_pr = value

    def clear_cell_attrs(self) -> None:
        self.__cell_pr.clear()

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        listener = None if cloningListener is ... else cloningListener
        lhs = CompositeNode.clone(self, isCloneChildren, listener)
        cell_pr = attrcollectionextension.clone(self.__cell_pr)
        lhs.__cell_pr = cell_pr
        lhs.__cell_format = None
        lhs.__paragraphs = None
        lhs.__tables = None
        return lhs

    @property
    def column_index(self) -> int:
        parent_row = self.parent_row
        return parent_row.index_of_child_by_descendant(self, True) if parent_row is not None else -1

    @property
    def delete_revision(self) -> EditRevision:
        return self.__cell_pr.delete_revision

    @delete_revision.setter
    def delete_revision(self, value: EditRevision) -> None:
        self.__cell_pr.delete_revision = value

    def ensure_minimum(self) -> None:
        # WORDSNET-3381 Last node in a cell cannot be a table, it must be a paragraph.
        wordutil.ensure_non_empty_story(self)

    def expand_attr(self, key: int, dstCellPr: CellPr) -> None:
        dstCellPr.set_attr(key, self.fetch_inherited_cell_attr(key))

    def fetch_cell_attr(self, key: int) -> object:
        # SPEED for export to formats that require fully calculated values.
        # Gets the fully calculated value of the attribute.
        value = self.__cell_pr.get_direct_attr(key)
        if value is None:
            # The attribute is not defined on the cell, return the inherited value.
            return self.fetch_inherited_cell_attr(key)
        complex_attr = value if isinstance(value, IComplexAttr) else None
        if complex_attr is not None and complex_attr.is_inherited_complex_attr:
            # The attribute is complex and it is inherited, return the inherited value.
            return self.fetch_inherited_cell_attr(key)
        return value

    def fetch_inherited_cell_attr(self, key: int) -> object:
        value = self.get_inherited_cell_attr(key)
        if value is not None:
            return value

        # WORDSNET-1348, ParentRow could be null if the cell is not added to a row.
        parent_row = self.parent_row
        if parent_row is not None:
            # When requesting a cell border or padding, retrieve them from the table row.
            # Interesting to note that while cell borders can inherit from the table,
            # shading does not inherit. If shading is not defined for the cell,
            # it means no shading, and we should not use the table default shading.
            row_attrs = parent_row
            if key == cellattr.TopPadding:
                return row_attrs.fetch_row_attr(tableattr.TopPadding)
            if key == cellattr.LeftPadding:
                return row_attrs.fetch_row_attr(tableattr.LeftPadding)
            if key == cellattr.BottomPadding:
                return row_attrs.fetch_row_attr(tableattr.BottomPadding)
            if key == cellattr.RightPadding:
                return row_attrs.fetch_row_attr(tableattr.RightPadding)
            if key == cellattr.BorderTop:
                return row_attrs.fetch_row_attr(
                    tableattr.BorderTop if parent_row.is_first_row else tableattr.BorderHorizontal
                )
            if key == cellattr.BorderLeft:
                return row_attrs.fetch_row_attr(
                    tableattr.BorderLeft if self.is_first_cell else tableattr.BorderVertical
                )
            if key == cellattr.BorderBottom:
                return row_attrs.fetch_row_attr(
                    tableattr.BorderBottom if parent_row.is_last_row else tableattr.BorderHorizontal
                )
            if key == cellattr.BorderRight:
                return row_attrs.fetch_row_attr(
                    tableattr.BorderRight if self.is_last_cell else tableattr.BorderVertical
                )

        # Return global default value.
        return CellPr.fetch_default_attr(key)

    @property
    def first_paragraph(self) -> "Paragraph":
        return self.get_child(NodeType.Paragraph, 0, False)

    def get_direct_cell_attr(self, key: int) -> object:
        return self.__cell_pr.get_direct_attr(key)

    def get_expanded_cell_pr(self, expandTableStyle: bool) -> CellPr:
        cell_pr = CellPr()

        # RK I think only borders and padding are inherited from the table.
        self.expand_attr(cellattr.BorderLeft, cell_pr)
        self.expand_attr(cellattr.BorderRight, cell_pr)
        self.expand_attr(cellattr.BorderTop, cell_pr)
        self.expand_attr(cellattr.BorderBottom, cell_pr)

        self.expand_attr(cellattr.LeftPadding, cell_pr)
        self.expand_attr(cellattr.RightPadding, cell_pr)
        self.expand_attr(cellattr.TopPadding, cell_pr)
        self.expand_attr(cellattr.BottomPadding, cell_pr)

        # Expand conditional formatting.
        if expandTableStyle:
            from aspose.words_foss.model.styles.tablestyle import TableStyle

            table_style = self.parent_table.style
            if isinstance(table_style, TableStyle):
                table_style.expand_cell_pr(self, cell_pr)

        self.__cell_pr.expand_to(cell_pr)

        return cell_pr

    def get_inherited_cell_attr(self, key: int) -> object:
        # WORDSNET-16039 For cloned rows ParentRow is not null, but ParentTable is null,
        # if row not yet added to table. Therefore, need to check both.
        row = self.parent_row
        if row is None:
            return None
        table = row.parent_table
        if table is None:
            return None

        from aspose.words_foss.model.styles.tablestyle import TableStyle

        table_style = table.style
        if isinstance(table_style, TableStyle):
            return table_style.get_cell_attr(key, self)
        return None

    def get_merged_column_index(self) -> int:
        parent_row = self.parent_row
        if parent_row is None:
            return -1

        index = -1

        cell = parent_row.first_cell
        while cell is not None:
            if cell.cell_format.horizontal_merge != CellMerge.Previous:
                index += 1

            if cell is self:
                return index

            cell = cell.next_cell

        return -1

    @property
    def insert_revision(self) -> EditRevision:
        return self.__cell_pr.insert_revision

    @insert_revision.setter
    def insert_revision(self, value: EditRevision) -> None:
        self.__cell_pr.insert_revision = value

    @property
    def is_first_cell(self) -> bool:
        parent_row = self.parent_row
        return parent_row is not None and self is parent_row.first_cell

    @property
    def is_last_cell(self) -> bool:
        parent_row = self.parent_row
        return parent_row is not None and self is parent_row.last_cell

    @property
    def last_paragraph(self) -> "Paragraph":
        return self.get_child(NodeType.Paragraph, -1, False)

    @property
    def move_from_revision(self) -> MoveRevision:
        return self.__cell_pr.move_from_revision

    @move_from_revision.setter
    def move_from_revision(self, value: MoveRevision) -> None:
        self.__cell_pr.move_from_revision = value

    @property
    def move_to_revision(self) -> MoveRevision:
        return self.__cell_pr.move_to_revision

    @move_to_revision.setter
    def move_to_revision(self, value: MoveRevision) -> None:
        self.__cell_pr.move_to_revision = value

    @property
    def next_cell(self) -> "Cell":
        return self.next_non_markup_composite_limited

    @property
    def node_type(self) -> NodeType:
        return NodeType.Cell

    @property
    def paragraphs(self) -> ParagraphCollection:
        if self.__paragraphs is None:
            self.__paragraphs = ParagraphCollection(self)
        return self.__paragraphs

    @property
    def parent_row(self) -> "Row":
        return self.first_non_markup_parent_node

    @property
    def parent_table(self) -> "Table":
        return self.parent_row.parent_table

    @property
    def previous_cell(self) -> "Cell":
        return self.previous_non_markup_composite_limited

    def remove_move_revisions(self) -> None:
        self.__cell_pr.remove(revisionattr.MoveFromRevision)
        self.__cell_pr.remove(revisionattr.MoveToRevision)

    @property
    def row_index(self) -> int:
        parent_row = self.parent_row
        return parent_row.row_index if parent_row is not None else -1

    def set_cell_attr(self, key: int, value: object) -> None:
        self.__cell_pr.set_attr(key, value)

    @property
    def tables(self) -> TableCollection:
        if self.__tables is None:
            self.__tables = TableCollection(self)
        return self.__tables


from inspect import getattr_static as _static

Cell.__init__ = _api.keywords(_static(Cell, '__init__'), False, [['doc'], ['doc', 'cellPr']])
Cell.clone = _api.keywords(_static(Cell, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
