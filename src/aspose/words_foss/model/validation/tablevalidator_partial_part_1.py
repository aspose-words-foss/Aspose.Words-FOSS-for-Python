from __future__ import annotations
import math

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.tables.preferredwidthtype import PreferredWidthType
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.tables.table import Table
from aspose.words_foss.model.tablelayout import extensions
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.editrevisiontype import EditRevisionType
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.tables.tablegridfromcellwidth import TableGridFromCellWidth
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.themes import themecolorupdater
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.warnings import warningutil
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    EditRevision = _lazy_import(globals(), 'EditRevision', 'aspose.words_foss.model.revisions.editrevision', 'EditRevision')
    EditRevisionType = _lazy_import(globals(), 'EditRevisionType', 'aspose.words_foss.model.revisions.editrevisiontype', 'EditRevisionType')
    TableGridFromCellWidth = _lazy_import(globals(), 'TableGridFromCellWidth', 'aspose.words_foss.model.tables.tablegridfromcellwidth', 'TableGridFromCellWidth')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    themecolorupdater = _lazy_import(globals(), 'themecolorupdater', 'aspose.words_foss.model.themes', 'themecolorupdater')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')


class TableValidator_partial_part_1:
    def expand_html_block_attrs(self, row: Row) -> bool:
        if not row.table_pr.contains(tableattr.HtmlBlockId):
            return False

        htmlBlockId = int(row.table_pr[tableattr.HtmlBlockId])
        # Do not place to the formatting expander because a document may be without table styles.
        row.document.html_block_collection.expand(
            row.table_pr,
            htmlBlockId,
            not isinstance(row.parent_table.get_ancestor(NodeType.Table), Table))

        self._TableValidator__html_block_rows.add(row)

        return True

    @staticmethod
    def is_container_affected(table: Table) -> bool:
        # Skip empty tables.
        if table.rows.count == 0:
            return False

        # Floating tables are not affected by container width.
        if table.is_floating:
            return False

        if table.is_nested:
            # Nested table is affected by container if it has percent preferred width.
            return table.preferred_width.is_percent or table.preferred_width.is_auto
        else:
            if table.allow_auto_fit:
                # Auto fit table is affected by container if not GrowAutoFit compatibility options set.
                return not table.document.doc_pr.CompatibilityOptions.grow_autofit
            else:
                # Top-level table is affected by container if it has percent preferred width.
                return table.preferred_width.is_percent

    @staticmethod
    def remove_invalid_attributes(row: Row) -> None:
        TableValidator_partial_part_1.remove_negative_int_attribute(row.table_pr, tableattr.Sys_GridBefore)
        TableValidator_partial_part_1.remove_negative_int_attribute(row.table_pr, tableattr.Sys_GridAfter)

    @staticmethod
    def remove_negative_int_attribute(rowPr: TablePr, attrKey: int) -> None:
        attrValue = rowPr.get_direct_attr(attrKey)

        if attrValue is not None and int(attrValue) < 0:
            rowPr.remove(attrKey)

    def shrink_cells(self, table: Table, newWidth: int) -> None:
        cellsWidth = table.get_cells_width()

        if cellsWidth != 0:
            scale = float(newWidth) / cellsWidth
        elif newWidth > 0:
            scale = math.inf
        elif newWidth < 0:
            scale = -math.inf
        else:
            scale = math.nan

        if scale < 1:
            # AM. Last check. I put it here in order to do not check table revisions often.
            # Insert cell revision is poorly implemented in Word and moreover it seems that table has
            # inconsistent attribute values when in format revision, so such table is excluded from validation.
            if table.has_revision:
                return

            self.warn(WarningType.MinorFormattingLoss, warningstrings.TableValidatorTableResized)

            # Scale factor less than 1 if margin width is less than cells width. Scale table in this case.
            for row in table.rows:
                totalWidthInRow = 0

                for cell in row.cells:
                    scaled = scale * cell.cell_pr.width
                    if math.isnan(scaled):
                        cellWidth = 0
                    elif scaled >= 2147483647.0:
                        cellWidth = 2147483647
                    elif scaled <= -2147483648.0:
                        cellWidth = -2147483648
                    else:
                        cellWidth = round(scaled)
                    cell.cell_pr.width = cellWidth
                    totalWidthInRow += cell.cell_pr.width

                # Adjust last cell if needed to get total cell width the same for all rows.
                lastCellWidth = row.last_cell.cell_pr.width + (newWidth - totalWidthInRow)

                if lastCellWidth >= 0:
                    row.last_cell.cell_pr.width = lastCellWidth

    def update_table_layout_once(self, table: Table) -> bool:
        if self._TableValidator__updated_tables.contains(table):
            return False

        table.update_layout()
        self._TableValidator__updated_tables.add(table)
        return True

    @staticmethod
    def validate_cell_padding(cell: Cell) -> None:
        cellPr = cell.cell_pr

        TableValidator_partial_part_1.validate_padding_attr(cellPr, cellattr.LeftPadding)
        TableValidator_partial_part_1.validate_padding_attr(cellPr, cellattr.RightPadding)
        TableValidator_partial_part_1.validate_padding_attr(cellPr, cellattr.TopPadding)
        TableValidator_partial_part_1.validate_padding_attr(cellPr, cellattr.BottomPadding)

    @staticmethod
    def validate_edit_revision(row: Row) -> None:
        isInsertedRow = True
        isDeletedRow = True
        for cell in row.cells:
            isInsertedRow &= cell.last_paragraph.paragraph_break_run_pr.has_insert_revision
            isDeletedRow &= cell.last_paragraph.paragraph_break_run_pr.has_delete_revision

        if isInsertedRow and not row.table_pr.has_insert_revision:
            firstRunPr = row.first_cell.last_paragraph.paragraph_break_run_pr
            row.table_pr.insert_revision = EditRevision(
                EditRevisionType.Insertion,
                firstRunPr.insert_revision.author,
                firstRunPr.insert_revision.date_time)

        if isDeletedRow and not row.table_pr.has_delete_revision:
            firstRunPr = row.first_cell.last_paragraph.paragraph_break_run_pr
            row.table_pr.delete_revision = EditRevision(
                EditRevisionType.Deletion,
                firstRunPr.delete_revision.author,
                firstRunPr.delete_revision.date_time)

    @staticmethod
    def validate_padding_attr(cellPr: CellPr, key: int) -> None:
        if not cellPr.contains(key):
            return

        cellPr[key] = mathutil.cast_int_to_short(int(cellPr[key]))

    def validate_table_width(self, table: Table) -> None:
        from aspose.words_foss.model.validation.tablevalidator import TableValidator

        # Total cell width must not exceed 31680 otherwise Word is not able to render table properly.
        cellsWidth = table.get_cells_width()

        parentSection = table.get_ancestor(NodeType.Section)
        parentSectionWidth = parentSection.sect_pr.page_width if parentSection is not None else 0

        # WORDSNET-12477 Allow table goes beyond MaxSizeTwip if target is not MS Word native document.
        # After some discussion we decided to allow table goes beyond MaxSizeTwip only if parent page is wider
        # than MaxSizeTwip to avoid possible regression.
        if ((self._TableValidator__word_table_limits or (parentSectionWidth <= convertutilcore.MaxSizeTwip))
                and (cellsWidth > convertutilcore.MaxSizeTwip)):
            self.shrink_cells(table, convertutilcore.MaxSizeTwip)
            # Get updated table cell width.
            cellsWidth = table.get_cells_width()

        if not self.is_container_affected(table):
            return

        newWidth = cellsWidth
        # Do not try resizing fixed layout table to fit container, unless the table width is in percents.
        if table.allow_auto_fit or table.preferred_width.type_ == PreferredWidthType.Percent:
            newWidth = extensions.get_max_allowed_width_resolve_tblw_pct(table)

        # Word processes fixed width table is quite strange way.
        if table.preferred_width.is_fixed:
            # If table preferred width is greater than container Word renders table as is (cells are not shrink).
            if table.preferred_width.value_twips >= newWidth:
                # Verify that total cells width is less than Word maximum value.
                newWidth = cellsWidth if cellsWidth < convertutilcore.MaxSizeTwip else convertutilcore.MaxSizeTwip

        # AM. Accept 1mm extent as valid, trying to update as few tables as possible.
        if cellsWidth > (newWidth + TableValidator._TableValidator__max_allowed_extent):
            self.shrink_cells(table, newWidth)

    def visit_cell_start(self, cell: Cell) -> VisitorAction:
        if self._TableValidator__explicit_auto_preferred_width:
            if not cell.cell_pr.contains(cellattr.PreferredWidth):
                cell.cell_pr.preferred_width = PreferredWidth.Auto

        # WORDSNET-956 A cell needs at least one paragraph to be valid.
        cell.ensure_minimum()

        # WORDSNET-5164 RK At first we want to validate width to make sure we don't write zero width to the file.
        # But also, if the width had to be corrected because it was zero it is a good update to recalculate the table.
        if cell.cell_pr.validate_width():
            self.warn(WarningType.MinorFormattingLoss, warningstrings.TableValidatorInvalidCellWidth)
            # WORDSJAVA-898 Update the table layout only once instead of once per cell.
            if self.update_table_layout_once(cell.parent_table):
                # Once we update layout we need to validate table width again.
                self.validate_table_width(cell.parent_table)

        # WORDSNET-17118 Cells padding values have to be casted to the two bytes integers, according to Word.
        self.validate_cell_padding(cell)

        themecolorupdater.update(cell)

        return VisitorAction.Continue

    def visit_row_end(self, row: Row) -> VisitorAction:
        if row.first_cell is None:
            # Resiliency: Don't write empty rows. In fact, delete a completely empty row.
            self.warn(WarningType.MinorFormattingLoss, warningstrings.TableValidatorEmptyRow)
            row.remove()
            return VisitorAction.Continue

        # WORDSNET-905 MS Word 2000 crashes if the first cell is merged to previous.
        firstCell = row.first_cell
        if firstCell.cell_pr.horizontal_merge == CellMerge.Previous:
            firstCell.cell_pr.horizontal_merge = CellMerge.First

        # Last cell should not be first merged.
        lastCell = row.last_cell

        if lastCell.cell_pr.horizontal_merge == CellMerge.First:
            lastCell.cell_pr.horizontal_merge = CellMerge.None_

        self.validate_edit_revision(row)

        from aspose.words_foss.model.validation.tablevalidator import TableValidator

        # Dmatv: the logic is applied to the row's table properties after the other passes, so that
        # intermediate TablePr state before tblPrEx etc. are processed is not touched.
        TableValidator.remove_disregarded_properties(row.table_pr)

        if self.expand_html_block_attrs(row):
            self._TableValidator__save_info.HasHtmlBlockReferences = True

        return VisitorAction.Continue

    def visit_row_start(self, row: Row) -> VisitorAction:
        if self._TableValidator__word_table_limits:
            if row.cells.count > Table.MaxColumns:
                raise InvalidOperationException("More than 63 cells per row is not supported for this file format.")

        if row.table_pr.height > convertutilcore.MaxSizeTwip:
            row.table_pr.height = convertutilcore.MaxSizeTwip
            warningutil.warn_unexpected(self.warning_callback, warningstrings.RowHeightExceedLimit)

        if row.cells.count >= Table.MaxColumns:
            warningutil.warn_unexpected(self.warning_callback, warningstrings.TableValidatorWordCellLimitExceed)

        themecolorupdater.update(row)

        self.remove_invalid_attributes(row)
        row.validate_aligned_indent()

        return VisitorAction.Continue

    def visit_table_end(self, table: Table) -> VisitorAction:
        # Resiliency: Don't write empty table. In fact, delete a completely empty table.
        # The table could become empty during validation if all rows are empty and deleted from it.
        if table.first_row is None:
            self.warn(WarningType.MinorFormattingLoss, warningstrings.TableValidatorEmptyTable)
            table.remove()

        return VisitorAction.Continue

    def visit_table_start(self, table: Table) -> VisitorAction:
        from aspose.words_foss.model.validation.tablevalidator import TableValidator

        if table.has_cells:
            # RK This is for rendering at the moment.
            if self._TableValidator__is_normalize_horizontal_merge:
                anyModified = False
                for row in table.rows:
                    for cell in row.cells:
                        anyModified |= cell.cell_pr.validate_width()

                if anyModified:
                    self.update_table_layout_once(table)

                table.normalize_horizontal_merge()
            else:
                tableGrid = TableGridFromCellWidth(table)
                if len(tableGrid.column_widths) == 0:
                    self.update_table_layout_once(table)

            table.normalize_vertical_merge()

            self.validate_table_width(table)
            TableValidator.validate_table_pr(table)

        return VisitorAction.Continue

    def warn(self, warningType: WarningType, description: str) -> None:
        if self.warning_callback is not None:
            self.warning_callback.warning(WarningInfo(warningType, WarningSource.Validator, description))

    @property
    def warning_callback(self) -> IWarningCallback:
        return self._TableValidator__save_info.Document.warning_callback