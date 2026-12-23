from __future__ import annotations

from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import convertutilcore
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.tables.autofitbehavior import AutoFitBehavior
    from aspose.words_foss.model.tablelayout.layoutwidth import LayoutWidth
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.tables.tablestyleoptions import TableStyleOptions
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    AutoFitBehavior = _lazy_import(globals(), 'AutoFitBehavior', 'aspose.words_foss.model.tables.autofitbehavior', 'AutoFitBehavior')
    TableStyleOptions = _lazy_import(globals(), 'TableStyleOptions', 'aspose.words_foss.model.tables.tablestyleoptions', 'TableStyleOptions')


class Table_partial_part_4:

    @property
    def absolute_horizontal_distance(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_first_row_attr(tableattr.FrameLeft)))

    @absolute_horizontal_distance.setter
    def absolute_horizontal_distance(self, value: float) -> None:
        self.remove_attr_from_all_rows(tableattr.HorizontalAlignment)
        self.set_attr_on_all_rows(tableattr.FrameLeft, convertutilcore.point_to_twip(value))

    @property
    def absolute_vertical_distance(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_first_row_attr(tableattr.FrameTop)))

    @absolute_vertical_distance.setter
    def absolute_vertical_distance(self, value: float) -> None:
        self.remove_attr_from_all_rows(tableattr.VerticalAlignment)
        self.set_attr_on_all_rows(tableattr.FrameTop, convertutilcore.point_to_twip(value))

    @property
    def allow_cell_spacing(self) -> bool:
        # TODO it is actually not correct to define this at a table level
        # as different rows may have different spacing settings.
        return self.first_row.has_cell_spacing

    @allow_cell_spacing.setter
    def allow_cell_spacing(self, value: bool) -> None:
        if value:
            # Mimic MSW. Assign initial value if CellSpacing was not defined.
            if not self.allow_cell_spacing:
                from aspose.words_foss.model.tables.table import Table

                self.set_attr_on_all_rows(
                    tableattr.CellSpacing,
                    PreferredWidth.from_twips_safe(Table.InitialCellSpacing),
                )
        else:
            self.remove_attr_from_all_rows(tableattr.CellSpacing)

    def auto_fit(self, behavior: AutoFitBehavior) -> None:
        if behavior == AutoFitBehavior.AutoFitToContents:
            self.auto_fit_to_contents()
        elif behavior == AutoFitBehavior.AutoFitToWindow:
            self.auto_fit_to_window()
        elif behavior == AutoFitBehavior.FixedColumnWidths:
            self.auto_fit_fixed_column_widths()
        else:
            raise ArgumentException("Unknown auto fit behavior.")

    def auto_fit_fixed_column_widths(self) -> None:
        # Set fixed table layout.
        self.allow_auto_fit = False

        # In fixed layout, auto table width is determined by cell widths.
        self.preferred_width = PreferredWidth.Auto

        # Remove the grid calculated earlier.
        self.remove_calculated_grid()

        # In fixed layout table cells should have preferred width.
        self.set_cell_preferred_to_current_width()

        # Calculate grid spans from cell widths.
        self.cell_widths_to_table_grid()

    def auto_fit_to_contents(self) -> None:
        self.allow_auto_fit = True
        self.remove_attr_from_all_rows(tableattr.PreferredWidth)
        self.remove_attr_from_all_cells(cellattr.PreferredWidth)
        self.update_layout()

    def auto_fit_to_window(self) -> None:
        self.allow_auto_fit = True

        # WORDSNET-27499 Don't remove preffered width value from the cells, just convert them to percentages.
        self.update_cell_preferred_width_to_percentage()
        self.set_attr_on_all_rows(tableattr.PreferredWidth, PreferredWidth.from_percent(100))
        # WORDSNET-18407 Remove left indent attribute when table fits to window.
        self.remove_attr_from_all_rows(tableattr.LeftIndent)

        self.update_layout()

    def calculate_table_width(self) -> float:
        table_width = 0.0
        cell = self.first_row.first_cell
        while cell is not None:
            table_width += convertutilcore.twip_to_point(cell.cell_pr.width)
            cell = cell.next_cell
        return table_width

    @property
    def cell_spacing(self) -> float:
        # TODO it is actually not correct to define this at a table level
        # as different rows may have different spacing settings.
        return self.fetch_first_row_attr(tableattr.CellSpacing).value

    @cell_spacing.setter
    def cell_spacing(self, value: float) -> None:
        self.set_attr_on_all_rows(tableattr.CellSpacing, PreferredWidth.from_points_safe(value))

    @property
    def description(self) -> str:
        return self.fetch_first_row_attr(tableattr.Description)

    @description.setter
    def description(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")

        self.set_attr_on_all_rows(tableattr.Description, value)

    @property
    def distance_bottom(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_first_row_attr(tableattr.FrameDistanceFromBottom)))

    @distance_bottom.setter
    def distance_bottom(self, value: float) -> None:
        argumentutil.check_non_negative(value, "value")

        self.set_attr_on_all_rows(tableattr.FrameDistanceFromBottom, convertutilcore.point_to_twip(value))

        self.make_table_floating_when_setting_distance()

    @property
    def distance_left(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_first_row_attr(tableattr.FrameDistanceFromLeft)))

    @distance_left.setter
    def distance_left(self, value: float) -> None:
        argumentutil.check_non_negative(value, "value")

        self.set_attr_on_all_rows(tableattr.FrameDistanceFromLeft, convertutilcore.point_to_twip(value))

        self.make_table_floating_when_setting_distance()

    @property
    def distance_right(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_first_row_attr(tableattr.FrameDistanceFromRight)))

    @distance_right.setter
    def distance_right(self, value: float) -> None:
        argumentutil.check_non_negative(value, "value")

        self.set_attr_on_all_rows(tableattr.FrameDistanceFromRight, convertutilcore.point_to_twip(value))

        self.make_table_floating_when_setting_distance()

    @property
    def distance_top(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_first_row_attr(tableattr.FrameDistanceFromTop)))

    @distance_top.setter
    def distance_top(self, value: float) -> None:
        argumentutil.check_non_negative(value, "value")

        self.set_attr_on_all_rows(tableattr.FrameDistanceFromTop, convertutilcore.point_to_twip(value))

        self.make_table_floating_when_setting_distance()

    @property
    def istd(self) -> int:
        return int(self.fetch_first_row_attr(tableattr.Istd))

    @istd.setter
    def istd(self, value: int) -> None:
        self.set_attr_on_all_rows(tableattr.Istd, value)

    def make_table_floating_when_setting_distance(self) -> None:
        if self.is_floating:
            return

        # MS Word sets these properties when setting the DistanceXXX properties in VBA if a table is not floating yet.
        # This makes the table floating.
        self.vertical_anchor = RelativeVerticalPosition.Paragraph
        self.absolute_vertical_distance = 0.0

    @property
    def preferred_width(self) -> PreferredWidth:
        return self.fetch_first_row_attr(tableattr.PreferredWidth)

    @preferred_width.setter
    def preferred_width(self, value: PreferredWidth) -> None:
        self.set_attr_on_all_rows(tableattr.PreferredWidth, value)

    def preferred_width_recalculation_needed(self, row: Row) -> bool:
        total_in_pct = 0.0

        for cell in row.cells:
            if not cell.cell_pr.preferred_width.is_percent:
                return True

            total_in_pct += cell.cell_pr.preferred_width.value

        return round(total_in_pct, 2) > 100.1

    @property
    def relative_horizontal_alignment(self) -> HorizontalAlignment:
        return HorizontalAlignment(self.fetch_first_row_attr(tableattr.HorizontalAlignment))

    @relative_horizontal_alignment.setter
    def relative_horizontal_alignment(self, value: HorizontalAlignment) -> None:
        self.remove_attr_from_all_rows(tableattr.FrameLeft)
        self.set_attr_on_all_rows(tableattr.HorizontalAlignment, value)

    @property
    def relative_vertical_alignment(self) -> VerticalAlignment:
        return VerticalAlignment(self.fetch_first_row_attr(tableattr.VerticalAlignment))

    @relative_vertical_alignment.setter
    def relative_vertical_alignment(self, value: VerticalAlignment) -> None:
        self.remove_attr_from_all_rows(tableattr.FrameTop)
        self.set_attr_on_all_rows(tableattr.VerticalAlignment, value)

    @property
    def style(self) -> Style:
        return self.document.styles.fetch_by_istd(self.istd, styleindex.TableNormal)

    @style.setter
    def style(self, value: Style) -> None:
        if value is None:
            raise ArgumentNullException("value")

        if value.document is not self.document:
            raise ArgumentException("This style belongs to a different document.")

        if value.type_ != StyleType.Table:
            raise ArgumentException("This style is not a table style.")

        self.istd = value.istd

    @property
    def style_identifier(self) -> StyleIdentifier:
        return self.style.style_identifier

    @style_identifier.setter
    def style_identifier(self, value: StyleIdentifier) -> None:
        self.style = self.document.styles.fetch_by_sti(value)

    @property
    def style_name(self) -> str:
        return self.style.name

    @style_name.setter
    def style_name(self, value: str) -> None:
        self.style = self.document.styles.fetch_by_name(value)

    @property
    def style_options(self) -> TableStyleOptions:
        return TableStyleOptions(self.fetch_first_row_attr(tableattr.StyleOptions))

    @style_options.setter
    def style_options(self, value: TableStyleOptions) -> None:
        self.set_attr_on_all_rows(tableattr.StyleOptions, value)

    def table_width_recalculation_needed(self) -> bool:
        if not self.preferred_width.is_fixed or (self.preferred_width.value == 0):
            return True

        row = self.first_row
        while row is not None:
            cell = row.first_cell
            while cell is not None:
                if cell.cell_pr.width > self.preferred_width.value:
                    return True
                cell = cell.next_cell
            row = row.next_row

        return False

    @property
    def title(self) -> str:
        return self.fetch_first_row_attr(tableattr.Title)

    @title.setter
    def title(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")

        self.set_attr_on_all_rows(tableattr.Title, value)

    def update_cell_preferred_width_to_percentage(self) -> None:
        first_cell_preferred_width = self.first_row.first_cell.cell_pr.preferred_width
        if first_cell_preferred_width.is_auto and not self.document.doc_pr.CompatibilityOptions.is_word_2013_or_later_compatible:
            return

        # If the preferred width is fixed, use its value; otherwise, calculate the table width.
        table_width = (
            self.calculate_table_width()
            if self.table_width_recalculation_needed()
            else self.preferred_width.value
        )

        row = self.first_row
        while row is not None:
            is_recalculation_needed = self.preferred_width_recalculation_needed(row)

            cell = row.first_cell
            while cell is not None:
                cell_preferred_width = cell.cell_pr.preferred_width
                # Set the preferred width of the cell to a percentage value.
                # If the current preferred width is already a percentage, use its value.
                # Otherwise, calculate the percentage based on the cell and table width.
                cell.cell_pr.preferred_width = PreferredWidth.from_percent(
                    cell_preferred_width.value
                    if not is_recalculation_needed
                    else self.calculate_cell_width_percent(cell, table_width)
                )
                cell = cell.next_cell

            row = row.next_row

    def update_layout(self) -> LayoutWidth:
        from aspose.words_foss.model.tablelayout.tablelayouter import TableLayouter

        layouter = TableLayouter(self)
        return layouter.do_layout()