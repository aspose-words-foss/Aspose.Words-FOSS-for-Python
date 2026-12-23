from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation.base import debug
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.rw.html.reader.htmlcell import HtmlCell
    from aspose.words_foss.rw.html.css.htmlelementdisplaystate import HtmlElementDisplayState
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.model.formatting import tableattr
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    CssBorder = _lazy_import(globals(), 'CssBorder', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder', 'CssBorder')
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')
    HtmlCell = _lazy_import(globals(), 'HtmlCell', 'aspose.words_foss.rw.html.reader.htmlcell', 'HtmlCell')
    HtmlElementDisplayState = _lazy_import(globals(), 'HtmlElementDisplayState', 'aspose.words_foss.rw.html.css.htmlelementdisplaystate', 'HtmlElementDisplayState')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.reader.htmltable import HtmlTable
    from aspose.words_foss.rw.html.reader.htmltablecaption import HtmlTableCaption
    from aspose.words_foss.model.tables.table import Table


class HtmlTableReader_partial_part_3:

    def apply_indents(self, table: Table) -> None:
        # Margins of floating tables are translated into tables' distances from text.
        if table.is_floating:
            if table.first_row is not None:
                table_pr = table.first_row.table_pr
                # Our CSS box model can return negative horizontal margins, but distances from text
                # are not allowed to be negative.
                left = max(convertutilcore.point_to_twip(
                    self._HtmlTableReader__css_style_tracker.box_model.left.value), 0)
                table_pr.set_attr(tableattr.FrameDistanceFromLeft, left)

                right = max(convertutilcore.point_to_twip(
                    self._HtmlTableReader__css_style_tracker.box_model.right.value), 0)
                table_pr.set_attr(tableattr.FrameDistanceFromRight, right)

                # Our CSS box model guarantee that vertical margins are always non-negative.
                top = convertutilcore.point_to_twip(
                    self._HtmlTableReader__css_style_tracker.box_model.top.value)
                table_pr.set_attr(tableattr.FrameDistanceFromTop, top)

                bottom = convertutilcore.point_to_twip(
                    self._HtmlTableReader__css_style_tracker.box_model.bottom.value)
                table_pr.set_attr(tableattr.FrameDistanceFromBottom, bottom)
        else:
            css_style_tracker = self._HtmlTableReader__css_style_tracker
            # Now, we use HtmlBlock nodes during import altChunk elements to store borders and margins of block-level HTML elements,
            # we don't need the box model and we apply only the current element margins directly to the current table indent.
            if self._HtmlTableReader__apply_formatting_as_ms_word:
                if table.bidi:
                    left_indent = self.get_margin(css_style_tracker.element_declarations, "margin-right")
                else:
                    left_indent = self.get_margin(css_style_tracker.element_declarations, "margin-left")
            else:
                if table.bidi:
                    left_indent = css_style_tracker.box_model.right.value
                else:
                    left_indent = css_style_tracker.box_model.left.value

            # WORDSNET-20364 Adjust table left margin in documents intended for older versions of MS Word.
            # Older MS Word versions used a table aligment algorithm that is different from the one used in HTML, and
            # we need to adjust table margin in order to compensate this difference.
            # Please note that this adjustment is not performed by MS Word when it loads HTML documents.
            # WORDSNET-7392 for an inner HTML table MS Word converts its 'margin-left' CSS property value
            # directly to LeftIndent value, so no additional correction is needed for LeftIndent of inner tables.
            if ((self._HtmlTableReader__builder.document.compatibility_options.msw_version
                    < MsWordVersionCore.Word2013)
                    and not table.is_nested
                    and (table.first_row is not None)
                    and not self._HtmlTableReader__apply_formatting_as_ms_word):
                first_cell_pr = table.first_row.first_cell.cell_pr
                left_indent += convertutilcore.twip_to_point(first_cell_pr.left_padding)
                if ((first_cell_pr.border_left is not None)
                        and (first_cell_pr.border_left.line_style != LineStyle.None_)):
                    left_indent += first_cell_pr.border_left.line_width / 2

            if not mathutil.are_equal(table.left_indent, left_indent):
                table.left_indent = left_indent

    @staticmethod
    def get_margin(declarations: CssDeclarationCollection, marginPropertyName: str) -> float:
        css_value = HtmlTableReader_partial_part_3.get_single_value(declarations, marginPropertyName)
        if css_value is None:
            return 0.0

        return cssutil.length_to_point(css_value)

    @staticmethod
    def get_single_value(declarations: CssDeclarationCollection, propertyName: str) -> CssValue:
        declaration = declarations[propertyName]
        if declaration is None:
            return None

        return declaration.value.first_value

    def process_caption(self, tableCaption: HtmlTableCaption) -> None:
        first_cell = HtmlCell(tableCaption.node, None)
        if self._HtmlTableReader__html_table.column_count > 1:
            first_cell.horizontal_merge = CellMerge.First
        self.process_cell(first_cell, -1, -1)

        # First cell has just been processed.
        i = 1
        while i < self._HtmlTableReader__html_table.column_count:
            merged_cell = HtmlCell(None)
            merged_cell.horizontal_merge = CellMerge.Previous
            merged_cell.horizontal_merge_first_cell = first_cell
            self.process_cell(merged_cell, -1, -1)
            i += 1

        self._HtmlTableReader__builder.end_row()

    def process_row(self, rowIndex: int) -> None:
        self._HtmlTableReader__current_html_row = self._HtmlTableReader__html_table[rowIndex]

        # We push the row group only when it is changed to ensure each row group is pushed only once. Repeated pushing
        # of elements is blocked because it affects CSS counter values.
        if self._HtmlTableReader__current_html_row.row_group is not self._HtmlTableReader__current_row_group:
            if self._HtmlTableReader__current_row_group is not None:
                self._HtmlTableReader__css_style_tracker.pop_element()
            self._HtmlTableReader__current_row_group = self._HtmlTableReader__current_html_row.row_group
            self._HtmlTableReader__css_style_tracker.push_element(
                self._HtmlTableReader__current_row_group.node, True)

        self._HtmlTableReader__css_style_tracker.push_element(self._HtmlTableReader__current_html_row.node, True)

        if self._HtmlTableReader__css_style_tracker.element_display_state == HtmlElementDisplayState.Visible:
            # Note that the row formatting will be cleared when the first cell of the row is created.
            col_idx = 0
            while col_idx < self._HtmlTableReader__current_html_row.cell_count:
                self.process_cell(self._HtmlTableReader__current_html_row[col_idx], rowIndex, col_idx)
                col_idx += 1

            # Set row properties. Some of them in HTML are table properties,
            # but in Aspose.Words table properties are stored per row at the moment.
            row = self._HtmlTableReader__builder.current_paragraph.parent_row
            self.css_styles_to_row(row)
            max_cell_height = self._HtmlTableReader__current_html_row.max_cell_height_in_row
            if (not mathutil.is_min_value(max_cell_height)) and (max_cell_height > row.row_format.height):
                row.row_format.height = max_cell_height
                row.row_format.height_rule = HeightRule.AtLeast

            # WORDSNET-14812 Read row's HeightRule.Exactly value.
            height_rule_value = self._HtmlTableReader__css_style_tracker.element_declarations.get_identifier(
                htmlconstants.HeightRule)
            if height_rule_value == htmlconstants.HeightRuleExactly:
                row.row_format.height_rule = HeightRule.Exactly

            # WORDSNET-22050 Read `AllowBreakAcrossPages` row property value.
            allow_break_across_pages_value = self._HtmlTableReader__css_style_tracker.element_declarations.get_identifier(
                "page-break-inside")
            if allow_break_across_pages_value is not None and allow_break_across_pages_value.upper() == "AVOID":
                row.row_format.allow_break_across_pages = False

            # WORDSNET-10504 Enable "Repeat as the header row at the top of each page" option when importing HTML thead rows.
            if self._HtmlTableReader__current_html_row_can_be_table_header:
                if self._HtmlTableReader__current_html_row.row_group.is_thead:
                    row.row_format.heading_format = True
                else:
                    self._HtmlTableReader__current_html_row_can_be_table_header = False

            if self._HtmlTableReader__hyperlink_resolver is not None:
                self._HtmlTableReader__hyperlink_resolver.end_inline_bookmark_if_needed(
                    self._HtmlTableReader__current_html_row.node)
            self._HtmlTableReader__builder.end_row()

        self._HtmlTableReader__css_style_tracker.pop_element()
        self._HtmlTableReader__current_html_row = None

    def process_table(self, htmlTable: HtmlTable, isTopmostTable: bool, tableNode: HtmlElementNode) -> Table:

        self._HtmlTableReader__html_table = htmlTable
        if ((self._HtmlTableReader__html_table.row_count == 0)
                or (self._HtmlTableReader__html_table.column_count == 0)):
            return None

        table = self._HtmlTableReader__builder.start_table()

        if self._HtmlTableReader__hyperlink_resolver is not None:
            self._HtmlTableReader__hyperlink_resolver.add_pending_bookmark_for_table_if_needed(tableNode, table)

        # In HtmlReader nested tables are handled first so collect tables here in HtmlTableReader.
        self._HtmlTableReader__common_border_resolver.collect_table(
            table, self._HtmlTableReader__css_style_tracker.element_declarations)
        self._HtmlTableReader__is_rtl_table = self._HtmlTableReader__css_style_tracker.is_block_rtl()

        # WORDSNET-954 InsertHtml sometimes does not stop marking paragraphs as list members.
        # Table always starts with a new paragraph in MS Word, reset paragraph and list formatting.
        self._HtmlTableReader__builder.paragraph_format.clear_formatting()

        # Top captions.
        top_caption_count = 0
        i = 0
        while i < self._HtmlTableReader__html_table.caption_count:
            table_caption = self._HtmlTableReader__html_table.get_caption(i)
            if table_caption.is_top_caption:
                top_caption_count += 1
                self.process_caption(table_caption)
            i += 1

        # WORDSNET-21609 Creates inside horizontal and vertical borders from a table CSS declaration.
        declarations = self._HtmlTableReader__css_style_tracker.element_declarations
        self._HtmlTableReader__inside_horizontal_css_border = CssBorder.create_inside_border(
            declarations, BorderType.Horizontal)
        self._HtmlTableReader__inside_vertical_css_border = CssBorder.create_inside_border(
            declarations, BorderType.Vertical)

        # Table rows.
        self._HtmlTableReader__current_row_group = None
        self._HtmlTableReader__current_html_row_can_be_table_header = True
        row_idx = 0
        while row_idx < self._HtmlTableReader__html_table.row_count:
            self.process_row(row_idx)
            # WORDSNET-21609 Applies inside horizontal and vertical borders to row TablePr attributes.
            cur_row = self._HtmlTableReader__builder.current_paragraph.parent_row
            if cur_row is not None:
                self.set_inside_borders(cur_row)
            row_idx += 1

        if self._HtmlTableReader__current_row_group is not None:
            self._HtmlTableReader__css_style_tracker.pop_element()
            self._HtmlTableReader__current_row_group = None

        # Bottom captions.
        bottom_caption_count = 0
        i = 0
        while i < self._HtmlTableReader__html_table.caption_count:
            table_caption = self._HtmlTableReader__html_table.get_caption(i)
            if not table_caption.is_top_caption:
                bottom_caption_count += 1
                self.process_caption(table_caption)
            i += 1

        # Set table attributes after all rows have been processed because they will update all rows.
        # Word turns this option on when importing.
        table.allow_auto_fit = True

        self._HtmlTableReader__table_formatter.to_table(
            table,
            top_caption_count,
            bottom_caption_count,
            self._HtmlTableReader__html_table.first_row_first_cell_left_border,
            self._HtmlTableReader__html_table.first_row_last_cell_right_border)
        self.apply_table_borders(table, top_caption_count, bottom_caption_count)
        self.apply_indents(table)

        self._HtmlTableReader__html_block_reader.update_table(table)

        # WORDSNET-14898 Table borders were applied to table and possibly to some cells.
        # Now we should remove table borders from cells, if applying them only to table is enough.
        if self._HtmlTableReader__html_table.is_border_collapsed:
            self.remove_cell_borders_duplicating_table_borders(top_caption_count == 0, bottom_caption_count == 0)

        self._HtmlTableReader__builder.end_table()

        # WORDSNET-996 Invalid table width when inserting it into a table cell.
        # WORDSNET-19685 Update widths for the nested table if it was inserted into another table using InsertHtml.
        # We should update layout for topmost tables only to reduce performance impact. UpdateLayout method updates
        # the current table and all nested tables.
        if (not table.is_nested) or isTopmostTable:
            table.update_layout()

        return table

    def remove_cell_borders_duplicating_table_borders(self, removeTopBorder: bool, removeBottomBorder: bool) -> None:
        if removeTopBorder:
            self.remove_horizontal_border_duplicating_table_border(BorderType.Top, cellattr.BorderTop, 0)
        if removeBottomBorder:
            self.remove_horizontal_border_duplicating_table_border(
                BorderType.Bottom,
                cellattr.BorderBottom,
                self._HtmlTableReader__html_table.row_count - 1)
        row_index = 0
        while row_index < self._HtmlTableReader__html_table.row_count:
            self.remove_vertical_border_duplicating_table_border(
                BorderType.Left, cellattr.BorderLeft, row_index, 0)
            self.remove_vertical_border_duplicating_table_border(
                BorderType.Right,
                cellattr.BorderRight,
                row_index,
                self._HtmlTableReader__html_table[row_index].model_cell_count - 1)
            row_index += 1

    def remove_horizontal_border_duplicating_table_border(
            self, borderType: BorderType, borderCellAttr: int, rowIndex: int) -> None:
        self._HtmlTableReader__current_html_row = self._HtmlTableReader__html_table[rowIndex]
        cell_index = 0
        while cell_index < self._HtmlTableReader__current_html_row.model_cell_count:
            self._HtmlTableReader__current_html_cell = self._HtmlTableReader__current_html_row[cell_index]

            winner_border = self.get_winner_border(
                borderType,
                cell_index,
                rowIndex,
                self._HtmlTableReader__current_html_cell.col_span,
                self._HtmlTableReader__current_html_cell.row_span)

            if winner_border is self._HtmlTableReader__html_table.css_borders[borderType]:
                model_cell = self._HtmlTableReader__current_html_cell.model_cell
                model_cell.cell_pr.remove(borderCellAttr)

                # In case the current cell is merged with other cells, we should remove the border from them as well.
                # Find the first merged cell.
                merged_row_index = rowIndex
                while merged_row_index >= 0:
                    model_cell = self._HtmlTableReader__html_table[merged_row_index][cell_index].model_cell
                    if model_cell.cell_pr.vertical_merge != CellMerge.Previous:
                        break
                    merged_row_index -= 1
                # Remove the border from all cells that are merged with the first one.
                while merged_row_index < self._HtmlTableReader__html_table.row_count:
                    model_cell = self._HtmlTableReader__html_table[merged_row_index][cell_index].model_cell
                    if model_cell.cell_pr.vertical_merge == CellMerge.None_:
                        break
                    model_cell.cell_pr.remove(borderCellAttr)
                    merged_row_index += 1

            cell_index += 1

    def remove_vertical_border_duplicating_table_border(
            self, borderType: BorderType, borderCellAttr: int, rowIndex: int, cellIndex: int) -> None:
        self._HtmlTableReader__current_html_row = self._HtmlTableReader__html_table[rowIndex]
        self._HtmlTableReader__current_html_cell = self._HtmlTableReader__current_html_row[cellIndex]

        winner_border = self.get_winner_border(
            borderType,
            cellIndex,
            rowIndex,
            self._HtmlTableReader__current_html_cell.col_span,
            self._HtmlTableReader__current_html_cell.row_span)

        if winner_border is self._HtmlTableReader__html_table.css_borders[borderType]:
            model_cell = self._HtmlTableReader__current_html_cell.model_cell
            model_cell.cell_pr.remove(borderCellAttr)

            # In case the current cell is merged with other cells, we should remove the border from them as well.
            # Find the first merged cell.
            merged_cell_index = cellIndex
            while merged_cell_index >= 0:
                model_cell = self._HtmlTableReader__current_html_row[merged_cell_index].model_cell
                if model_cell.cell_pr.horizontal_merge != CellMerge.Previous:
                    break
                merged_cell_index -= 1
            # Remove the border from all cells that are merged with the first one.
            while merged_cell_index < self._HtmlTableReader__current_html_row.model_cell_count:
                model_cell = self._HtmlTableReader__current_html_row[merged_cell_index].model_cell
                if model_cell.cell_pr.horizontal_merge == CellMerge.None_:
                    break
                model_cell.cell_pr.remove(borderCellAttr)
                merged_cell_index += 1

        self._HtmlTableReader__current_html_row = None
        self._HtmlTableReader__current_html_cell = None