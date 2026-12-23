from __future__ import annotations
import math
from typing import overload

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.formatting.cellattr import BorderBottom, BorderLeft, BorderRight, BorderTop, Width
from dotnet.drawing import Color
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.formatting.tableattr import RowHeight
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.text.height import Height
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.tables.tablegridfromcellwidth import TableGridFromCellWidth
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.borders.textureindex import TextureIndex
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Height = _lazy_import(globals(), 'Height', 'aspose.words_foss.model.text.height', 'Height')
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')
    TableGridFromCellWidth = _lazy_import(globals(), 'TableGridFromCellWidth', 'aspose.words_foss.model.tables.tablegridfromcellwidth', 'TableGridFromCellWidth')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')


def _c_divide(dividend: float, divisor: float) -> float:
    # C# double division: a zero divisor gives an infinity or NaN, not an error.
    if divisor != 0.0:
        return dividend / divisor
    if dividend != dividend or dividend == 0.0:
        return math.nan
    return math.copysign(math.inf, dividend) * math.copysign(1.0, divisor)


def _c_truncate(value: float) -> float:
    # Math.Truncate on a double: NaN and the infinities stay as they are.
    if math.isnan(value) or math.isinf(value):
        return value
    return math.copysign(float(math.trunc(value)), value)


class Table_partial_part_1:

    def calculate_cell_width_percent(self, cell: Cell, tableWidth: float) -> float:
        # Define a constant value used for truncating the percentage to three decimal places.
        truncate_value = 1000

        cell_width = convertutilcore.twip_to_point(cell.cell_pr.width)
        percent = _c_divide(cell_width, tableWidth) * 100
        # We need to pass the 3 digits after the dots to MS Word to get the correct result.
        percent = _c_truncate(percent * truncate_value) / truncate_value

        return percent

    def clear_borders(self) -> None:
        row = self.first_row
        while row is not None:
            row.table_pr.remove_borders()

            cell = row.first_cell
            while cell is not None:
                cell.cell_pr.remove_borders()
                cell = cell.next_cell

            row = row.next_row

    @overload
    def get_column_count(self) -> int: ...
    @overload
    def get_column_count(row: Row, /) -> int: ...
    def get_column_count(self, row: Row = ..., /) -> int:
        from aspose.words_foss.model.tables.table import Table

        if isinstance(self, Table):
            # Instance overload: sum the widest row over the static one.
            column_count = 0
            current_row = self.first_row
            while current_row is not None:
                column_count = max(column_count, Table.get_column_count(current_row))
                current_row = current_row.next_row
            return column_count

        # Static overload: self is the row.
        static_row: Row = self
        column_count = 0
        cell = static_row.first_cell
        while cell is not None:
            column_count += cell.cell_pr.grid_span
            cell = cell.next_cell
        return column_count

    @property
    def last_row(self) -> Row:
        return self.last_non_markup_composite_descendant

    def normalize_horizontal_merge(self) -> None:
        row = self.first_row
        while row is not None:
            cell = row.first_cell
            first_merged_cell = None
            while cell is not None:
                merge = cell.cell_pr.horizontal_merge
                if merge == CellMerge.First:
                    # The cell that is first in a series of merged cells, becomes a normal cell
                    # and it will now take on the width of all merged cells.
                    first_merged_cell = cell
                    first_merged_cell.cell_pr.horizontal_merge = CellMerge.None_
                elif merge == CellMerge.Previous:
                    if first_merged_cell is not None:
                        first_merged_cell.cell_pr.width = first_merged_cell.cell_pr.width + cell.cell_pr.width
                        first_merged_cell.cell_pr.grid_span += cell.cell_pr.grid_span

                        # WORDSNET-7089 Update fixed preferred width.
                        # WORDSNET-7654 Do not update preferred width if current cell width equals zero.
                        if (cell.cell_pr.width != 0 and first_merged_cell.cell_pr.preferred_width.is_fixed
                                and cell.cell_pr.preferred_width.is_fixed):
                            twips = (first_merged_cell.cell_pr.preferred_width.value_twips
                                     + cell.cell_pr.preferred_width.value_twips)
                            first_merged_cell.cell_pr.preferred_width = PreferredWidth.from_twips_safe(twips)

                        # WORDSNET-7644 Move right border of the last cell in a merge to the result merged cell.
                        if cell.next_cell is None or cell.next_cell.cell_pr.horizontal_merge != CellMerge.Previous:
                            border = cell.cell_pr.get_direct_attr(BorderRight)
                            if border is not None:
                                # Clone is not needed this cell will be removed.
                                first_merged_cell.cell_pr.set_attr(BorderRight, border)
                            else:
                                first_merged_cell.cell_pr.remove(BorderRight)

                        cell.remove()
                        cell = first_merged_cell
                    else:
                        # Invalid case. A cell merged to previous while there was no first.
                        # Let's just reset for resiliency.
                        cell.cell_pr.horizontal_merge = CellMerge.None_
                elif merge == CellMerge.None_:
                    first_merged_cell = None
                else:
                    raise InvalidOperationException("Unknown cell merge type.")
                cell = cell.next_cell
            row = row.next_row

    def remove_attr_from_all_cells(self, key: int) -> None:
        row = self.first_row
        while row is not None:
            cell = row.first_cell
            while cell is not None:
                cell.cell_pr.remove(key)
                cell = cell.next_cell
            row = row.next_row

    def remove_cell_borders(self, borderType: BorderType) -> None:
        if borderType == BorderType.Top:
            # Remove top borders from the cells in the first row.
            row = self.first_row
            if row is not None:
                cell = row.first_cell
                while cell is not None:
                    cell.cell_pr.remove(BorderTop)
                    cell = cell.next_cell

        elif borderType == BorderType.Bottom:
            # Remove bottom borders from the cells in the last row.
            row = self.last_row
            if row is not None:
                cell = row.first_cell
                while cell is not None:
                    cell.cell_pr.remove(BorderBottom)
                    cell = cell.next_cell

        elif borderType == BorderType.Left:
            # Remove left border from the first cell in each row.
            row = self.first_row
            while row is not None:
                cell = row.first_cell
                if cell is not None:
                    cell.cell_pr.remove(BorderLeft)
                row = row.next_row

        elif borderType == BorderType.Right:
            # Remove right border from the last cell in each row.
            row = self.first_row
            while row is not None:
                cell = row.last_cell
                if cell is not None:
                    cell.cell_pr.remove(BorderRight)
                row = row.next_row

        elif borderType == BorderType.Horizontal:
            # Removing horizontal table border means we need to remove all top and bottom cell borders
            # except cases for the first and last row.
            row = self.first_row
            while row is not None:
                is_remove_top = not row.is_first_row
                is_remove_bottom = not row.is_last_row

                cell = row.first_cell
                while cell is not None:
                    if is_remove_top:
                        cell.cell_pr.remove(BorderTop)

                    if is_remove_bottom:
                        cell.cell_pr.remove(BorderBottom)

                    cell = cell.next_cell
                row = row.next_row

        elif borderType == BorderType.Vertical:
            # Removing vertical table border means we need to remove all left and right cell borders
            # except cases for the first and last cell.
            row = self.first_row
            while row is not None:
                cell = row.first_cell
                while cell is not None:
                    is_remove_left = not cell.is_first_cell
                    is_remove_right = not cell.is_last_cell

                    if is_remove_left:
                        cell.cell_pr.remove(BorderLeft)

                    if is_remove_right:
                        cell.cell_pr.remove(BorderRight)

                    cell = cell.next_cell
                row = row.next_row

        else:
            raise ArgumentException("Unexpected border type.")

    def set_border(self, borderType: BorderType, lineStyle: LineStyle, lineWidth: float, color: Color,
                   isOverrideCellBorders: bool) -> None:
        # Clear cell borders that are specified on cells explicitly because we want this method
        # to "override" any cell borders.
        if isOverrideCellBorders:
            self.remove_cell_borders(borderType)

        row = self.first_row
        while row is not None:
            # Now set the table border (we do this on the row level).
            border = row.row_format.borders[borderType]
            border.line_style = lineStyle
            border.line_width = lineWidth
            border.color = color
            row = row.next_row

    def set_borders(self, lineStyle: LineStyle, lineWidth: float, color: Color) -> None:
        for border_type in TablePr.PossibleBorderKeys.keys:
            self.set_border(border_type, lineStyle, lineWidth, color, True)

    def set_cell_preferred_to_current_width(self) -> None:
        row = self.first_row
        while row is not None:
            first_merged_cell = None
            cell = row.first_cell
            while cell is not None:
                width = cell.cell_pr.get_direct_attr(Width)
                cell_width = 0 if width is None else int(width)

                if cell_width <= 0:
                    # Try using preferred width then.
                    # A percent or auto width is not used: the model has no computed width for it.
                    cell_preferred = cell.cell_format.preferred_width
                    if cell_preferred.is_fixed:
                        cell_width = cell_preferred.value_twips
                        cell.cell_pr.width = cell_width

                if cell_width <= 0:
                    # Use the same default MS Word uses when loading a document having cell width
                    # not specified in a fixed layout table.
                    cell_width = TableGridFromCellWidth.DefaultFixedColumnWidthTwips * cell.cell_pr.grid_span
                    cell.cell_pr.width = cell_width

                merge = cell.cell_pr.horizontal_merge
                if merge == CellMerge.First:
                    # The cell that is first in a series of merged cells, becomes a normal cell
                    # and it will now take on the width of all merged cells.
                    first_merged_cell = cell
                    cell.cell_pr.preferred_width = PreferredWidth.from_twips_safe(cell_width)
                elif merge == CellMerge.Previous:
                    if first_merged_cell is not None:
                        merged_width = first_merged_cell.cell_pr.preferred_width.value_twips + cell_width
                        first_merged_cell.cell_pr.preferred_width = PreferredWidth.from_twips_safe(merged_width)
                        # Merged cell preferred is normally ignored.
                        cell.cell_pr.preferred_width = PreferredWidth.Auto
                    else:
                        # Invalid case. A cell merged to previous while there was no first.
                        # Treat it as a regular cell.
                        cell.cell_pr.preferred_width = PreferredWidth.from_twips_safe(cell_width)
                        first_merged_cell = None
                elif merge == CellMerge.None_:
                    cell.cell_pr.preferred_width = PreferredWidth.from_twips_safe(cell_width)
                    first_merged_cell = None
                else:
                    raise InvalidOperationException("Unknown cell merge type.")

                # This may have unexpected results if the current cell width in the model
                # is actually less than minimal possible cell width determined by cell margins.
                cell = cell.next_cell
            row = row.next_row

    def set_shading(self, texture: TextureIndex, foregroundColor: Color, backgroundColor: Color) -> None:
        row = self.first_row
        while row is not None:
            row_shading = row.table_pr.shading
            if row_shading is None:
                row_shading = Shading()
                row.table_pr.shading = row_shading

            row_shading.texture = texture
            row_shading.foreground_pattern_color = foregroundColor
            row_shading.background_pattern_color = backgroundColor

            cell = row.first_cell
            while cell is not None:
                shading = cell.cell_format.shading
                shading.texture = texture
                shading.foreground_pattern_color = foregroundColor
                shading.background_pattern_color = backgroundColor
                cell = cell.next_cell
            row = row.next_row

    @staticmethod
    def specify_row_height_rule(row: Row) -> None:
        # MSW uses this value as a RowHeight when cells have no child nodes.
        row_height = 276

        if row.first_cell.last_paragraph is not None:
            para = row.first_cell.last_paragraph

            exp_para_pr = para.get_expanded_para_pr(ParaPrExpandFlags.Layout)
            exp_para_break_run_pr = para.get_expanded_paragraph_break_run_pr(RunPrExpandFlags.Layout)

            line_spacing = exp_para_pr.line_spacing
            font_size = exp_para_break_run_pr.size

            # AM. This is the best approximation I've got while test this issue.
            #
            # Magic value actually reflects some TTF metric, according to tests it slightly differs
            # depending on font name.
            #
            # Courier New     ~ 21.1
            # Times New Roman ~ 20.8
            #
            # Lets take some average.
            magic = 21.0

            scaled = round(line_spacing / magic, 1) * font_size
            # (int) of a double: truncated toward zero and held to the int range.
            row_height = max(-2147483648, min(2147483647, math.trunc(scaled)))

        row.table_pr.set_attr(RowHeight, Height(HeightRule.AtLeast, row_height))


from inspect import getattr_static as _static

Table_partial_part_1.set_border = _api.keywords(_static(Table_partial_part_1, 'set_border'), False, [['borderType', 'lineStyle', 'lineWidth', 'color', 'isOverrideCellBorders']])
Table_partial_part_1.set_borders = _api.keywords(_static(Table_partial_part_1, 'set_borders'), False, [['lineStyle', 'lineWidth', 'color']])
Table_partial_part_1.set_shading = _api.keywords(_static(Table_partial_part_1, 'set_shading'), False, [['texture', 'foregroundColor', 'backgroundColor']])
