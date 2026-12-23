from __future__ import annotations
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.tablestate import TableState
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    TableState = _lazy_import(globals(), 'TableState', 'aspose.words_foss.model.document.tablestate', 'TableState')


class TableBuilder:
    def __init__(self, builder: DocumentBuilder, contextFormatting: bool) -> None:
        if builder is None:
            raise ArgumentOutOfRangeException("builder")

        self.__builder: DocumentBuilder = builder
        self.__context_formatting: bool = contextFormatting
        self.__table_state: TableState = TableState.None_
        self.__cur_table: Table = None
        self.__cur_row: Row = None

    def end_cell(self) -> None:
        if self.__table_state != TableState.InCell:
            raise InvalidOperationException("Cannot end a cell in this state.")

        self.__table_state = TableState.InRow

        # All cells keep the same formatting: the builder takes this cell's formatting.
        self.__builder.save_cur_cell_formatting()

    def end_row(self) -> Row:
        # Smart table building API method, end previous cell implicitly.
        if self.__table_state == TableState.InCell:
            self.end_cell()

        if self.__table_state != TableState.InRow:
            raise InvalidOperationException("Cannot end a row in this state.")

        self.__table_state = TableState.InTable
        result = self.__cur_row
        self.__cur_row = None
        return result

    def end_table(self) -> Table:
        # Smart table building API method, end previous cell and row implicitly.
        if self.__table_state == TableState.InCell:
            self.end_cell()

        if self.__table_state == TableState.InRow:
            self.end_row()

        if self.__table_state != TableState.InTable:
            raise InvalidOperationException("Cannot end a table in this state.")

        # Move the cursor outside of the table, which detaches the table attributes from the model.
        next_para = self.__cur_table.next_non_markup_composite_limited
        if not self.__context_formatting:
            next_para.paragraph_break_run_pr = self.__builder.get_run_pr_copy()

        self.__builder.move_to(next_para, 0)

        # WORDSNET-21602 To avoid unwanted cell merging in the next table (if any) reset merge.
        self.__builder.cell_format.vertical_merge = CellMerge.None_
        self.__builder.cell_format.horizontal_merge = CellMerge.None_

        self.__table_state = TableState.None_
        result = self.__cur_table
        self.__cur_table = None
        return result

    def start_cell(self) -> Cell:
        if self.__table_state != TableState.InRow:
            raise InvalidOperationException("Cannot start a cell in this state.")

        # Create a new cell and insert it into the current table row.
        cell = Cell(self.__builder.document, self.__builder.get_cell_pr_copy())
        self.__cur_row.append_child(cell)

        # Inside the cell, create a paragraph.
        cell_end_para = Paragraph(
            self.__builder.document,
            self.__builder.get_para_pr_copy(),
            self.__builder.get_run_pr_copy(),
        )
        cell.append_child(cell_end_para)

        # Moving the cursor makes sure CellFormat and RowFormat get attached to the cell.
        self.__builder.move_to(cell_end_para, 0)

        self.__table_state = TableState.InCell
        return cell

    def start_row(self) -> Row:
        if self.__table_state != TableState.InTable:
            raise InvalidOperationException("Cannot start a row in this state.")

        # If rows are added to a table, all rows get the same attributes: clone from the previous row.
        prev_row = self.__cur_table.last_row
        if prev_row is not None:
            table_pr = attrcollectionextension.clone(prev_row.table_pr)

            # Some formatting can be set before the row is created, so copy it into the new row.
            self.__builder.get_table_pr_copy().expand_to(table_pr)
        else:
            table_pr = self.__builder.get_table_pr_copy()

        # Create a table row and insert it into the model.
        self.__cur_row = Row(self.__builder.document, table_pr)
        self.__cur_table.append_child(self.__cur_row)

        self.__table_state = TableState.InRow
        return self.__cur_row

    def start_table(self) -> Table:
        if self.__table_state != TableState.None_:
            raise InvalidOperationException("Cannot start a table in this state.")

        # If a table starts in the middle of a paragraph, start it from a new paragraph.
        if not self.__builder.is_at_start_of_paragraph:
            # Ensure the cursor is moved to the SDT end.
            self.__builder.ensure_at_structured_document_tag_end()
            self.__builder.insert_paragraph()

        # Insert the table node.
        self.__cur_table = Table(self.__builder.document)
        self.__builder.insert_before_cur_para(self.__cur_table)

        self.__table_state = TableState.InTable
        return self.__cur_table

    @property
    def table_state(self) -> TableState:
        return self.__table_state