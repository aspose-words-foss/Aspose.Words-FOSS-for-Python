from __future__ import annotations
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.tables.row import Row
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.foundation.base import convertutilcore
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.tables.tablealignment import TableAlignment
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.tables.textwrapping import TextWrapping
else:
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    TableAlignment = _lazy_import(globals(), 'TableAlignment', 'aspose.words_foss.model.tables.tablealignment', 'TableAlignment')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')
    TextWrapping = _lazy_import(globals(), 'TextWrapping', 'aspose.words_foss.model.tables.textwrapping', 'TextWrapping')


class Table_partial_part_3:

    @property
    def alignment(self) -> TableAlignment:
        return TableAlignment(self.fetch_first_row_attr(tableattr.Alignment))

    @alignment.setter
    def alignment(self, value: TableAlignment) -> None:
        self.set_attr_on_all_rows(tableattr.Alignment, value)

    @property
    def allow_auto_fit(self) -> bool:
        return bool(self.fetch_first_row_attr(tableattr.AllowAutoFit))

    @allow_auto_fit.setter
    def allow_auto_fit(self, value: bool) -> None:
        if value != self.allow_auto_fit:
            # WORDSNET-16899 Reset the calculated grid on changing table layout.
            self.remove_calculated_grid()

        self.set_attr_on_all_rows(tableattr.AllowAutoFit, value)

    @property
    def allow_overlap(self) -> bool:
        return bool(self.fetch_first_row_attr(tableattr.AllowOverlap))

    @property
    def bidi(self) -> bool:
        return bool(self.fetch_first_row_attr(tableattr.Bidi))

    @bidi.setter
    def bidi(self, value: bool) -> None:
        self.set_attr_on_all_rows(tableattr.Bidi, value)

    @property
    def bottom_padding(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.fetch_first_row_attr(tableattr.BottomPadding)))

    @bottom_padding.setter
    def bottom_padding(self, value: float) -> None:
        self.set_attr_on_all_rows(
            tableattr.BottomPadding, convertutilcore.point_to_twip(value))

    def fetch_first_row_attr(self, key: int) -> object:
        row = self.first_row

        if row is None:
            return TablePr.fetch_default_attr(key)

        # AM. Since FetchRowAttr needs Istd to get base table style
        # we must not use FetchRowAttr to get Istd value to prevent infinite loop.
        # In fact Istd attribute is not inheritable attribute so we really don't need to resolve it.
        if key == tableattr.Istd:
            # AM. There can be case when row.TablePr is null.
            # For example when we resolve BiDi table alignment row properties is not ready.
            if row.table_pr is not None:
                return row.table_pr.istd
            return TablePr.fetch_default_attr(tableattr.Istd)

        return row.fetch_row_attr(key)

    def find_different_positioning_or_style(self) -> Row:

        # WORDSNET-12534 Word ignores floating inside textbox.
        if self.get_ancestor(NodeType.Shape) is not None:
            return None

        prev_row = None
        cur_row = self.first_row
        while cur_row is not None:
            if prev_row is not None:
                if ((prev_row.table_pr.istd != cur_row.table_pr.istd)
                        or not prev_row.is_same_row_floating_positioning(cur_row)):
                    return cur_row

            prev_row = cur_row
            cur_row = cur_row.next_row

        return None

    def fix_nested_table_auto_fit(self) -> None:
        containing_table = self.get_ancestor(NodeType.Table)
        parent_auto_fit = containing_table.allow_auto_fit
        if parent_auto_fit != self.allow_auto_fit:
            # Dmatv: An UpdateLayout() call that was added per 13636 but caused 19798 was removed when working on WORDSNET-23611
            self.allow_auto_fit = parent_auto_fit

    def fix_nested_table_layout(self) -> None:
        # Nowhere to set the attribute if the first row is null.
        if (not self.is_nested) or (self.first_row is None):
            return

        self.fix_nested_table_auto_fit()

        # WORDSNET-19655 Nested tables cannot have negative indents.
        self.fix_nested_table_negative_lef_indent()

    def fix_nested_table_negative_lef_indent(self) -> None:
        if self.left_indent >= 0:
            return

        self.table_pr.remove(tableattr.LeftIndent)

        for row in self.rows:
            row.table_pr.remove(tableattr.LeftIndent)

    @property
    def horizontal_anchor(self) -> RelativeHorizontalPosition:
        return RelativeHorizontalPosition(
            self.fetch_first_row_attr(tableattr.RelativeHorizontalPosition))

    @horizontal_anchor.setter
    def horizontal_anchor(self, value: RelativeHorizontalPosition) -> None:
        if value not in (RelativeHorizontalPosition.Margin,
                         RelativeHorizontalPosition.Page,
                         RelativeHorizontalPosition.Column):
            # Allowed values are Margin, Page and Column.
            raise ArgumentOutOfRangeException(
                "HorizontalAnchor", "Parameter value outside of acceptable range.")

        self.set_attr_on_all_rows(tableattr.RelativeHorizontalPosition, value)
        # It is interesting that Word sets vertical position to force floating when horizontal anchor set.
        self.set_attr_on_all_rows_no_override(tableattr.FrameTop, 0)
        self.set_attr_on_all_rows_no_override(
            tableattr.RelativeVerticalPosition, RelativeVerticalPosition.Paragraph)
        self.set_attr_on_all_rows_no_override(tableattr.FrameDistanceFromLeft, 180)
        self.set_attr_on_all_rows_no_override(tableattr.FrameDistanceFromRight, 180)

    @property
    def left_indent(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.fetch_first_row_attr(tableattr.LeftIndent)))

    @left_indent.setter
    def left_indent(self, value: float) -> None:
        # WORDSNET-19655 Nested tables cannot have negative indents.
        if self.is_nested and (value < 0):
            return

        self.set_attr_on_all_rows(
            tableattr.LeftIndent, convertutilcore.point_to_twip(value))

    @property
    def left_padding(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.fetch_first_row_attr(tableattr.LeftPadding)))

    @left_padding.setter
    def left_padding(self, value: float) -> None:
        self.set_attr_on_all_rows(
            tableattr.LeftPadding, convertutilcore.point_to_twip(value))

    def prepare_row_before_set_istd(self, row: Row) -> None:
        saved_height = row.table_pr[tableattr.RowHeight]
        saved_allow_auto_fit = row.table_pr[tableattr.AllowAutoFit]
        saved_preferred_width = row.table_pr[tableattr.PreferredWidth]

        row.row_format.clear_formatting()

        # MS Word does not preserve cell VerticalAlignment upon style applying.
        self.remove_attr_from_all_cells(cellattr.VerticalAlignment)

        if saved_height is not None:
            row.table_pr.set_attr(tableattr.RowHeight, saved_height)
        if saved_allow_auto_fit is not None:
            row.table_pr.set_attr(tableattr.AllowAutoFit, saved_allow_auto_fit)
        if saved_preferred_width is not None:
            row.table_pr.set_attr(tableattr.PreferredWidth, saved_preferred_width)

    def remove_attr_from_all_rows(self, key: int) -> None:
        row = self.first_row
        while row is not None:
            row.table_pr.remove(key)
            row = row.next_row

    def remove_text_wrapping(self) -> None:
        first_row_pr = self.first_row.table_pr

        # Convert HorizontalAlignment to TableAlignment.
        alignment = HorizontalAlignment(
            first_row_pr.fetch_attr(tableattr.HorizontalAlignment))

        if alignment == HorizontalAlignment.Right:
            self.set_attr_on_all_rows(tableattr.Alignment, TableAlignment.Right)
        elif alignment == HorizontalAlignment.Center:
            self.set_attr_on_all_rows(tableattr.Alignment, TableAlignment.Center)

        # FrameLeft doesn't go to LeftIndent.

        self.remove_attr_from_all_rows(tableattr.FrameLeft)
        self.remove_attr_from_all_rows(tableattr.RelativeVerticalPosition)
        self.remove_attr_from_all_rows(tableattr.RelativeHorizontalPosition)
        self.remove_attr_from_all_rows(tableattr.FrameTop)
        self.remove_attr_from_all_rows(tableattr.FrameDistanceFromLeft)
        self.remove_attr_from_all_rows(tableattr.FrameDistanceFromRight)
        self.remove_attr_from_all_rows(tableattr.AllowOverlap)
        self.remove_attr_from_all_rows(tableattr.HorizontalAlignment)
        self.remove_attr_from_all_rows(tableattr.VerticalAlignment)

    @property
    def right_padding(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.fetch_first_row_attr(tableattr.RightPadding)))

    @right_padding.setter
    def right_padding(self, value: float) -> None:
        self.set_attr_on_all_rows(
            tableattr.RightPadding, convertutilcore.point_to_twip(value))

    def set_attr_on_all_rows(self, key: int, value: object) -> None:
        if self.first_row is None:
            raise InvalidOperationException(
                "Formatting cannot be applied because the table is empty. "
                "Add at least one row to the table first.")

        row = self.first_row
        while row is not None:
            if key == tableattr.Istd:
                self.prepare_row_before_set_istd(row)

            row.table_pr.set_attr(key, value)
            row = row.next_row

    def set_attr_on_all_rows_no_override(self, key: int, value: object) -> None:
        if self.first_row is None:
            raise InvalidOperationException(
                "Formatting cannot be applied because the table is empty. "
                "Add at least one row to the table first.")

        row = self.first_row
        while row is not None:
            if key == tableattr.Istd:
                self.prepare_row_before_set_istd(row)

            if not row.table_pr.contains_key(key):
                row.table_pr.set_attr(key, value)
            row = row.next_row

    def set_text_wrapping(self) -> None:
        first_row_pr = self.first_row.table_pr

        # It seems Word always set below floating attributes.
        self.set_attr_on_all_rows(
            tableattr.RelativeVerticalPosition, RelativeVerticalPosition.TextFrameDefault)
        self.set_attr_on_all_rows(tableattr.FrameTop, 0)
        self.set_attr_on_all_rows(tableattr.FrameDistanceFromLeft, 180)
        self.set_attr_on_all_rows(tableattr.FrameDistanceFromRight, 180)
        self.set_attr_on_all_rows(tableattr.AllowOverlap, False)

        # Convert TableAligment to HorizontalAlignment.
        alignment = TableAlignment(first_row_pr.fetch_attr(tableattr.Alignment))

        if alignment == TableAlignment.Right:
            self.set_attr_on_all_rows(
                tableattr.HorizontalAlignment, HorizontalAlignment.Right)
        elif alignment == TableAlignment.Center:
            self.set_attr_on_all_rows(
                tableattr.HorizontalAlignment, HorizontalAlignment.Center)
        self.remove_attr_from_all_rows(tableattr.Alignment)

        # Convert LeftIndent to FrameLeft.
        if first_row_pr.contains(tableattr.LeftIndent):
            left_indent = int(first_row_pr.get_direct_attr(tableattr.LeftIndent))
            self.set_attr_on_all_rows(tableattr.FrameLeft, left_indent - 1)  # +1 hack.
        self.remove_attr_from_all_rows(tableattr.LeftIndent)

    @property
    def text_wrapping(self) -> TextWrapping:
        # AM. I think it enough to just check whether table floating or not.
        return TextWrapping.Around if self.is_floating else TextWrapping.None_

    @text_wrapping.setter
    def text_wrapping(self, value: TextWrapping) -> None:
        if value == TextWrapping.Around:
            self.set_text_wrapping()
        else:
            self.remove_text_wrapping()

    @property
    def top_padding(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.fetch_first_row_attr(tableattr.TopPadding)))

    @top_padding.setter
    def top_padding(self, value: float) -> None:
        self.set_attr_on_all_rows(
            tableattr.TopPadding, convertutilcore.point_to_twip(value))

    @property
    def vertical_anchor(self) -> RelativeVerticalPosition:
        return RelativeVerticalPosition(
            self.fetch_first_row_attr(tableattr.RelativeVerticalPosition))

    @vertical_anchor.setter
    def vertical_anchor(self, value: RelativeVerticalPosition) -> None:
        if value not in (RelativeVerticalPosition.Margin,
                         RelativeVerticalPosition.Page,
                         RelativeVerticalPosition.Paragraph):
            # Allowed values are Margin, Page and Paragraph.
            raise ArgumentOutOfRangeException(
                "VerticalAnchor", "Parameter value outside of acceptable range.")

        self.set_attr_on_all_rows(tableattr.RelativeVerticalPosition, value)
        self.set_attr_on_all_rows_no_override(tableattr.FrameTop, 0)
        self.set_attr_on_all_rows_no_override(tableattr.FrameDistanceFromLeft, 180)
        self.set_attr_on_all_rows_no_override(tableattr.FrameDistanceFromRight, 180)