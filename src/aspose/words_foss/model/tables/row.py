from __future__ import annotations
from typing import overload

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.formatting.irowattrsource import IRowAttrSource
from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.formatting import tableattr
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.tables.cellcollection import CellCollection
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.tables.rowformat import RowFormat
    from aspose.words_foss.model.tables.tablealignment import TableAlignment
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    CellCollection = _lazy_import(globals(), 'CellCollection', 'aspose.words_foss.model.tables.cellcollection', 'CellCollection')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    RowFormat = _lazy_import(globals(), 'RowFormat', 'aspose.words_foss.model.tables.rowformat', 'RowFormat')
    TableAlignment = _lazy_import(globals(), 'TableAlignment', 'aspose.words_foss.model.tables.tablealignment', 'TableAlignment')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')


class Row(CompositeNode, IRowAttrSource, ITrackableNode):
    @overload
    def __init__(self, doc: DocumentBase, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, rowPr: TablePr, /) -> None: ...
    def __init__(self, doc: DocumentBase, rowPr: TablePr = ..., /) -> None:
        if rowPr is ...:
            rowPr = TablePr.create_ms_word_looking()
        super().__init__(doc)
        self.__para_id: int = 0
        self.__text_id: int = 0
        self.__table_pr: TablePr = rowPr
        self.__row_format: RowFormat = None
        self.__cells: CellCollection = None

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_row_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_row_start(self)

    def break_table_before(self) -> None:
        from aspose.words_foss.model.tables.table import Table

        table = self.parent_table
        # Create a new table and insert it after the existing table.
        new_table = Table(table.document)
        table.insert_next(new_table)
        # Move all rows starting from the specified row to the new table.
        cur_row = self
        while cur_row is not None:
            next_row = cur_row.next_sibling
            cur_row.remove()
            new_table.append_child_for_load(cur_row)
            cur_row = next_row

    def can_insert(self, newChild: Node) -> bool:
        return nodeutil.is_cell_level_node(newChild)

    @property
    def cell_spacing(self) -> int:
        # Treat negative spacing as 0.
        return max(self.cell_spacing_raw.value_twips, 0) if self.has_cell_spacing else 0

    @property
    def cell_spacing_raw(self) -> PreferredWidth:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        # Do not use FetchRowAttr() or row, it reverts to defaults in absence of direct value,
        # and the defaults have 0 spacing defined for some reason (which is different from absence of the attribute).
        spacing_raw = self.get_direct_row_attr(tableattr.CellSpacing)
        # TODO consider removing the default.
        if spacing_raw is None:
            table_style = self.parent_table.style
            while isinstance(table_style, TableStyle):
                spacing_raw = table_style.get_direct_row_attr(tableattr.CellSpacing)
                if spacing_raw is not None:
                    break
                table_style = table_style.get_base_style()
        return spacing_raw

    @property
    def cells(self) -> CellCollection:
        if self.__cells is None:
            self.__cells = CellCollection(self)
        return self.__cells

    def clear_row_attrs(self) -> None:
        self.__table_pr.clear()

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        lhs = CompositeNode.clone(self, isCloneChildren, cloningListener)
        lhs.__table_pr = attrcollectionextension.clone(self.__table_pr)
        lhs.__row_format = None
        lhs.__cells = None
        return lhs

    def copy_cell_pr_to(self, cells: CellCollection) -> None:
        for j in range(cells.count):
            source = self.cells[j].cell_pr
            if source is not None:
                cells[j].cell_pr = attrcollectionextension.clone(source)

    @property
    def delete_revision(self) -> EditRevision:
        return self.__table_pr.delete_revision

    @delete_revision.setter
    def delete_revision(self, value: EditRevision) -> None:
        self.__table_pr.delete_revision = value

    def ensure_minimum(self) -> None:
        cell = self.first_cell
        if cell is None:
            cell = self.append_child(Cell(self.document))
        cell.ensure_minimum()

    def ensure_table_style_is_valid(self) -> None:
        if self.__table_pr.contains(tableattr.Istd):
            style = self.document.styles.get_by_istd(self.__table_pr.istd, False)
            if style is None or style.type_ != StyleType.Table:
                # Use default Istd.
                self.__table_pr.istd = styleindex.TableNormal

    def fetch_inherited_row_attr(self, key: int) -> object:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        if self.parent_table is not None:
            table_style = self.parent_table.style
            if isinstance(table_style, TableStyle):
                return table_style.fetch_row_attr(key)
        return TablePr.fetch_default_attr(key)

    def fetch_row_attr(self, key: int) -> object:
        value = self.__table_pr[key]
        return value if value is not None else self.fetch_inherited_row_attr(key)

    @property
    def first_cell(self) -> Cell:
        # SPEED for RTF export. While the row is allowed to contain only cells this is a fast method for
        # getting first cell. However if we later allow bookmarks between cells, this has to be improved.
        # Same for LastCell.
        return self.first_non_markup_composite_descendant

    def get_direct_row_attr(self, key: int) -> object:
        return self.__table_pr.get_direct_attr(key)

    def get_end_text(self) -> str:
        return controlchar.Cell

    def get_text(self) -> str:
        # Overridden here only so I can provide detailed API documentation.
        return CompositeNode.get_text(self)

    def has_attribute(self, key: int) -> bool:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        value = self.get_direct_row_attr(key)
        if value is not None:
            return True
        table_style = self.parent_table.style
        if not isinstance(table_style, TableStyle):
            return False
        value = table_style.get_direct_row_attr(key)
        return value is not None

    @property
    def has_cell_spacing(self) -> bool:
        # Treat Auto and Pct spacing as no spacing.
        spacing_raw = self.cell_spacing_raw
        return (spacing_raw is not None) and spacing_raw.is_fixed

    @property
    def hidden(self) -> bool:
        return self.__table_pr.hidden

    @hidden.setter
    def hidden(self, value: bool) -> None:
        self.__table_pr.hidden = value
        # MS Word hides table row only if the cells contents and end-of-paragraph mark are also hidden.
        self.set_row_paragraph_hidden(value)

    @property
    def insert_revision(self) -> EditRevision:
        return self.__table_pr.insert_revision

    @insert_revision.setter
    def insert_revision(self, value: EditRevision) -> None:
        self.__table_pr.insert_revision = value

    @property
    def is_first_row(self) -> bool:
        return self is self.parent_table.first_row

    @property
    def is_heading_row(self) -> bool:
        if not self.row_format.heading_format:
            return False
        return self.is_first_row or self.previous_row.is_heading_row

    @property
    def is_last_row(self) -> bool:
        return self is self.parent_table.last_row

    def is_same_row_floating_positioning(self, rhs: 'Row') -> bool:
        if not self.__table_pr.is_same_floating_positioning(rhs.table_pr):
            return False

        # WORDSNET-21068 Do not compare floating of paragraphs in nested tables.
        if not (self.__table_pr.is_floating or self.parent_table.is_nested):
            cell1 = self.first_cell
            cell2 = rhs.first_cell

            if argumentutil.both_are_not_null(cell1, cell2):
                para1 = cell1.get_child(NodeType.Paragraph, 0, True)
                para2 = cell2.get_child(NodeType.Paragraph, 0, True)

                if argumentutil.both_are_not_null(para1, para2):
                    exp_para_pr1 = para1.get_expanded_para_pr(ParaPrExpandFlags.Layout)
                    exp_para_pr2 = para2.get_expanded_para_pr(ParaPrExpandFlags.Layout)

                    return exp_para_pr1.is_same_floating_positioning(exp_para_pr2)

        return True

    @property
    def last_cell(self) -> Cell:
        return self.last_non_markup_composite_descendant

    @property
    def move_from_revision(self) -> MoveRevision:
        return self.__table_pr.move_from_revision

    @move_from_revision.setter
    def move_from_revision(self, value: MoveRevision) -> None:
        self.__table_pr.move_from_revision = value

    @property
    def move_to_revision(self) -> MoveRevision:
        return self.__table_pr.move_to_revision

    @move_to_revision.setter
    def move_to_revision(self, value: MoveRevision) -> None:
        self.__table_pr.move_to_revision = value

    @property
    def next_row(self) -> 'Row':
        return self.next_non_markup_composite_limited

    @property
    def node_type(self) -> NodeType:
        return NodeType.Row

    @property
    def para_id(self) -> int:
        return self.__para_id

    @para_id.setter
    def para_id(self, value: int) -> None:
        self.__para_id = value

    @property
    def parent_table(self) -> 'Table':
        return self.first_non_markup_parent_node

    @property
    def previous_row(self) -> 'Row':
        return self.previous_non_markup_composite_limited

    def remove_move_revisions(self) -> None:
        self.__table_pr.remove(revisionattr.MoveFromRevision)
        self.__table_pr.remove(revisionattr.MoveToRevision)

    def remove_paragraph_floating_attributes(self) -> None:
        for paragraph in self.get_child_nodes(NodeType.Paragraph, True):
            paragraph.para_pr.remove_floating_attrs()

    def reset_to_default_attrs(self) -> None:
        self.__table_pr.reset_to_default_attrs()

    @property
    def row_format(self) -> RowFormat:
        if self.__row_format is None:
            self.__row_format = RowFormat(self)
        return self.__row_format

    @property
    def row_index(self) -> int:
        parent_table = self.parent_table
        # WORDSNET-28406 Multiple markup nesting prevents proper RoweIndex calculation.
        if parent_table is not None:
            for i in range(parent_table.rows.count):
                if self is parent_table.rows[i]:
                    return i
        return -1

    def set_row_attr(self, key: int, value: object) -> None:
        self.__table_pr.set_attr(key, value)

    def set_row_paragraph_hidden(self, isHidden: bool) -> None:
        for cell in self.__cells:
            for para in cell.paragraphs:
                # Hide row paragraph.
                para.paragraph_break_run_pr.hidden = AttrBoolEx.True_ if isHidden else AttrBoolEx.False_

                # Hide all content in the cell.
                for run in para.runs:
                    run.font.hidden = isHidden

    @property
    def table_pr(self) -> TablePr:
        return self.__table_pr

    @table_pr.setter
    def table_pr(self, value: TablePr) -> None:
        self.__table_pr = value

    @property
    def text_id(self) -> int:
        return self.__text_id

    @text_id.setter
    def text_id(self, value: int) -> None:
        self.__text_id = value

    def validate_aligned_indent(self) -> None:
        if not self.document.doc_pr.CompatibilityOptions.is_word_2013_or_later_compatible:
            return

        if self.__table_pr.alignment != TableAlignment.Left:
            self.__table_pr.remove(tableattr.LeftIndent)

        if self.__table_pr.has_format_revision:
            rev_pr = self.__table_pr.format_revision.rev_pr

            rev_alignment = (
                rev_pr.alignment
                if rev_pr.contains_key(tableattr.Alignment)
                else self.__table_pr.alignment
            )

            if rev_alignment != TableAlignment.Left:
                rev_pr.remove(tableattr.LeftIndent)


from inspect import getattr_static as _static

Row.__init__ = _api.keywords(_static(Row, '__init__'), False, [['doc'], ['doc', 'rowPr']])
Row.clone = _api.keywords(_static(Row, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
