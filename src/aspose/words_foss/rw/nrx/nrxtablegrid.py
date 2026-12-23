from __future__ import annotations
import datetime
from typing import overload

from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.tables.table import Table
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_props
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.revisions.formatrevision import FormatRevision
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.tables.tablegridcolumnsattr import TableGridColumnsAttr
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
else:
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    FormatRevision = _lazy_import(globals(), 'FormatRevision', 'aspose.words_foss.model.revisions.formatrevision', 'FormatRevision')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    TableGridColumnsAttr = _lazy_import(globals(), 'TableGridColumnsAttr', 'aspose.words_foss.model.tables.tablegridcolumnsattr', 'TableGridColumnsAttr')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')

__default_grid_col_width_twips: int = 360


def backup_table_grid(tablePr: TablePr) -> None:
    grid = tablePr[tableattr.Sys_TableGrid]
    if grid is None:
        return

    grid_clone = IntList(grid.count)
    grid_clone.add_range(grid)
    tablePr.set_attr(tableattr.Sys_TableGridForNewAlgorithm, TableGridColumnsAttr(grid_clone))


def build_table_grid_from_first_row(table: Table) -> None:
    table_grid = IntList()
    table.table_pr.set_attr(tableattr.Sys_TableGrid, table_grid)

    # RK The grid is not defined or empty. Let's build a grid using cells of (the first) row.
    for cell in table.first_row.cells:
        cell.cell_pr.validate_width()
        table_grid.add(cell.cell_pr.width)


def get_table_grid(tablePr: WordAttrCollection) -> IntList:
    return tablePr.get_direct_attr(tableattr.Sys_TableGrid)


def has_valid_table_grid(tablePr: TablePr) -> bool:
    table_grid = tablePr[tableattr.Sys_TableGrid]

    if table_grid is None or table_grid.count == 0:
        return False

    total_width = 0
    for i in range(table_grid.count):
        total_width += table_grid[i]

    return total_width > 0


def read_tbl_grid(partReader: NrxXmlReader, tablePr: TablePr, complianceInfo: OoxmlComplianceInfo) -> None:
    if _fast_paths.ENABLED:
        if _fast_props.read_tbl_grid(partReader, tablePr, complianceInfo) is not _fast_paths.DECLINED:
            return
    _read_tbl_grid_port(partReader, tablePr, complianceInfo)

def _read_tbl_grid_port(partReader: NrxXmlReader, tablePr: TablePr, complianceInfo: OoxmlComplianceInfo) -> None:
    table_grid = IntList()
    tablePr.set_attr(tableattr.Sys_TableGrid, table_grid)

    while partReader.read_child("tblGrid"):
        local_name = partReader.local_name
        if local_name == "gridCol":
            # DD: this might be a good piece to make a function, but it is used only once so far. So leave as is.
            width = 0
            while partReader.move_to_next_attribute():
                if partReader.local_name == "w":
                    width = partReader.get_value_as_twips(complianceInfo)
            table_grid.add(width)
        elif local_name == "tblGridChange":
            read_tbl_grid_change(partReader, tablePr, complianceInfo)
        else:
            partReader.ignore_element()

    # Save a copy of the grid as stored in the document, before the grid calculation tweaked it in any way.
    # The copy is used when adjacent tables are merged.
    backup_table_grid(tablePr)


def read_tbl_grid_change(partReader: NrxXmlReader, tablePr: TablePr, complianceInfo: OoxmlComplianceInfo) -> None:
    while partReader.read_child("tblGridChange"):
        if partReader.local_name == "tblGrid":
            # if we are reading 'Change' table grid it means that table grid that was read before is actually
            # after-changes table grid and this one is before-changes table grid.
            # 1. Move already read grid to format revision.
            table_grid = tablePr[tableattr.Sys_TableGrid]
            if tablePr.format_revision is None:
                tablePr.format_revision = FormatRevision(TablePr(), "", datetime.datetime.min)
            tablePr.format_revision.rev_pr.set_attr(tableattr.Sys_TableGrid, table_grid)

            # 2. Create and read new table grid.
            read_tbl_grid(partReader, tablePr, complianceInfo)
        else:
            partReader.ignore_element()

    backup_table_grid(tablePr)


@overload
def table_grid_to_cell_widths(row: Row, tablesWithMissedTableGrid: list[Table], /) -> None: ...
@overload
def table_grid_to_cell_widths(row: Row, view: RevisionsView, /) -> None: ...
def table_grid_to_cell_widths(row: Row, tablesWithMissedTableGrid: list[Table] | RevisionsView, /) -> None:
    if isinstance(tablesWithMissedTableGrid, RevisionsView):
        view = tablesWithMissedTableGrid
        table_grid = row.parent_table.table_pr.fetch_attr(tableattr.Sys_TableGrid, view)

        if row.is_first_row:
            validate_table_grid(table_grid, row, view)

        grid_before = row.table_pr.fetch_attr(tableattr.Sys_GridBefore, view)
        update_width_before(table_grid, row, view)

        if table_grid.count > 0:
            grid_index = grid_before

            # RK Set fixed cell width in the model from the grid.
            for cell in row.cells:
                cell_pr = cell.cell_pr
                grid_span = cell_pr.fetch_attr(cellattr.Sys_CellSpan, view)
                width = 0

                max_grid_index = min(grid_index + grid_span, table_grid.count)
                while grid_index < max_grid_index:
                    width += table_grid[grid_index]
                    grid_index += 1

                # Here we have two options. Cell has format revision or not.
                # If case of cell has no format revision cell widths should be updated from revised table grid
                # otherwise cell before-widths should be updated from before-grid and after-widths from after-grid.
                # Proper table grid is chosen depending isAccepted value.
                #
                # Note we process with accepted properties but it's just clone of real node attributes.
                # So we must to update real node attributes.
                if view == RevisionsView.Final:
                    # After-grid is in process. Update after-width if cell has revision or cell width otherwise.
                    cell_pr.revised_pr.width = width
                elif cell_pr.has_format_revision:
                    # Before-grid is in process. Update only before-width and only if cell has revision.
                    cell_pr.width = width
        return

    tables_with_missed_table_grid = tablesWithMissedTableGrid
    table = row.parent_table

    # There is one file with TableGrid missed, build it from first row.
    if not has_valid_table_grid(table.table_pr):
        build_table_grid_from_first_row(table)
        tables_with_missed_table_grid.append(table)

    if table.table_pr.has_format_revision:
        # In case table has table grid changed we have to additionally update before-changes cell widths.
        table_grid_to_cell_widths(row, RevisionsView.Original)

    table_grid_to_cell_widths(row, RevisionsView.Final)


def update_width_before(tableGrid: IntList, row: Row, view: RevisionsView) -> None:
    grid_before = row.table_pr.fetch_attr(tableattr.Sys_GridBefore, view)

    width_before = 0
    for i in range(grid_before):
        # andrnosk Resilience WORDSNET-8211
        if tableGrid.count > i:
            width_before += tableGrid[i]

    # Update either original or final properties.
    if view == RevisionsView.Final and row.table_pr.has_format_revision:
        row_pr = row.table_pr.format_revision.rev_pr
    else:
        row_pr = row.table_pr

    # This will certainly overwrite width before specified in pct units, but that what AW always did.
    row_pr.width_before_twips = width_before


def validate_table_grid(tableGrid: IntList, row: Row, view: RevisionsView) -> None:
    column_count = row.table_pr.fetch_attr(tableattr.Sys_GridBefore, view) + row.table_pr.fetch_attr(tableattr.Sys_GridAfter, view)
    for cell in row.cells:
        column_count += cell.cell_pr.fetch_attr(cellattr.Sys_CellSpan, view)

    if column_count > tableGrid.count:
        # Table grid has insufficient count of elements. Rebuild it.
        if row.table_pr.allow_auto_fit:
            total_width = 0
            for i in range(tableGrid.count):
                total_width += tableGrid[i]

            tableGrid.clear()

            # C# integer division truncates toward zero.
            average = abs(total_width) // column_count
            if total_width < 0:
                average = -average

            for i in range(column_count):
                tableGrid.add(average)
        # WORDSNET-11185 If table with insufficient grid cols has layout type 'fixed',
        # then MS Word adds an extra grid cols with fixed width.
        else:
            while column_count > tableGrid.count:
                tableGrid.add(__default_grid_col_width_twips)


def write_tbl_grid(builder: NrxXmlBuilder, table: Table) -> None:
    table_pr = table.table_pr

    table_grid = get_table_grid(table_pr.revised_pr)
    table_grid_change = get_table_grid(table_pr) if table_pr.has_format_revision else None

    builder.start_element("w:tblGrid")
    for i in range(table_grid.count):
        builder.write_element_with_attributes("w:gridCol", "w:w", table_grid[i])

    if table_grid_change is not None:
        builder.start_element("w:tblGridChange")
        builder.start_element("w:tblGrid")

        for i in range(table_grid_change.count):
            builder.write_element_with_attributes("w:gridCol", "w:w", table_grid_change[i])

        builder.end_element()
        builder.end_element()

    builder.end_element()  # w:tblGrid