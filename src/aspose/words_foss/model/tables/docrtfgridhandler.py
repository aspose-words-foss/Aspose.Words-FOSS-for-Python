from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.tables.preferredwidthtype import PreferredWidthType
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.tables.tablegridcolumnsattr import TableGridColumnsAttr
    from aspose.words_foss.model.tables.tablegridfromcellwidth import TableGridFromCellWidth
else:
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    TableGridColumnsAttr = _lazy_import(globals(), 'TableGridColumnsAttr', 'aspose.words_foss.model.tables.tablegridcolumnsattr', 'TableGridColumnsAttr')
    TableGridFromCellWidth = _lazy_import(globals(), 'TableGridFromCellWidth', 'aspose.words_foss.model.tables.tablegridfromcellwidth', 'TableGridFromCellWidth')


def get_grid_and_spans_from_cell_widths(table: Table) -> None:
    if is_grid_stored_in_cell_widths(table) and table.first_row is not None:
        grid_from_doc = TableGridFromCellWidth.get_doc_rtf_grid_from_attrs(table)

        # Treat it the same way as the original tblGrid is treated for docx files.
        grid = grid_from_doc.to_int_list()

        grid_columns = TableGridColumnsAttr(grid)
        table.table_pr.set_attr(tableattr.Sys_TableGridForNewAlgorithm, grid_columns)

        # Update the grid spans in the table so that they match the cell widths and the generated grid.
        update_grid_spans(table, grid_from_doc)
        # Cells having zero width can be removed in the process,
        # but it requires updating some tests that check the model built with zero-width cells present.
        # It is better to do it as a separate change, there is a large delta for the table merge already.


def is_grid_stored_in_cell_widths(table: Node) -> bool:
    doc = table.document

    # Return false for documents other than main document.
    if not isinstance(doc, Document):
        return False

    return doc._Document__original_load_format in (
        LoadFormat.Rtf,
        LoadFormat.Doc,
        LoadFormat.DocPreWord60,
        LoadFormat.Dot,
    )


def set_row_after(row: Row, widthAfterFromDoc: int, gridAfterFromDoc: int) -> None:
    row_pr = row.table_pr
    if widthAfterFromDoc > 0:
        grid_after = max(1, gridAfterFromDoc)
        row_pr.set_attr(tableattr.Sys_GridAfter, grid_after)

        if row_pr.width_after_twips != widthAfterFromDoc:
            pass
            # This happens with a document from TestJira6793.
            # The original document is inconsistent: similar rows have different widthAfter/gridAfter.
            # Also the document has revisions. But even if the source docx is re-saved via MS Word with revisions
            # accepted, widthAfter in the re-saved document does not match the stored grid.
            # So even when the document is saved to .doc and re-opened, preserved widthAfter values
            # may not match the actual column widths.
            # Also happens with TestJira9653FormatRevision, but the difference is minor there.

        # It should not happen, but do not overwrite widthAfter in pct units, just in case.
        if row_pr.width_after.type_ != PreferredWidthType.Percent:
            row_pr.width_after_twips = widthAfterFromDoc
        else:
            pass
    else:
        # Zero grid after should be in the model.
        if row_pr.grid_after != 0:
            row_pr.set_attr(tableattr.Sys_GridAfter, 0)
        if row_pr.width_after_twips != 0:
            row_pr.width_after_twips = 0
            # The issue happens with TestJira9656, TestJira9653FormatRevision (both with revisions).
            # TODO investigate merging of tables with revisions.


def update_grid_spans(table: Table, gridFromDoc: TableGridFromCellWidth) -> None:
    # Go through cells and check if gridSpan needs updating.
    # In doc files, grid span may not be stored explicitly, just derived from cell widths.
    for row in table.rows:
        gridFromDoc.next_row(row)

        # Row grid before calculated from the grid may be different from the attribute value in some cases.
        # Do not overwrite width before in percent units.
        if not row.table_pr.width_before.is_percent and gridFromDoc.before != row.table_pr.width_before_twips:
            if gridFromDoc.before != 0:
                row.table_pr.width_before_twips = gridFromDoc.before
            else:
                row.table_pr.remove(tableattr.WidthBefore)

        if gridFromDoc.grid_before != row.table_pr.grid_before:
            # It seems, in rtf files gridBefore can be missing when widthBefore is specified.

            # Set it to the calculated value.
            row.table_pr.set_attr(tableattr.Sys_GridBefore, gridFromDoc.grid_before)

        for cell in row.cells:
            span_count_from_grid = gridFromDoc.next_cell()

            if span_count_from_grid == 0:
                # Zero span count should only happen for a cell with a width within the tolerance.
                pass
            cell.cell_pr.grid_span = span_count_from_grid

        set_row_after(row, gridFromDoc.after, gridFromDoc.grid_after)