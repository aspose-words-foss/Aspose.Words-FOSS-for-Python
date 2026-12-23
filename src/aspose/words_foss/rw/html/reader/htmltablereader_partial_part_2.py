from __future__ import annotations
from typing import overload

from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.tables.cellverticalalignment import CellVerticalAlignment
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.reader.htmlcell import HtmlCell
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.model.formatting import tableattr
else:
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    CellPr = _lazy_import(globals(), 'CellPr', 'aspose.words_foss.model.tables.cellpr', 'CellPr')
    CellVerticalAlignment = _lazy_import(globals(), 'CellVerticalAlignment', 'aspose.words_foss.model.tables.cellverticalalignment', 'CellVerticalAlignment')
    CssBorder = _lazy_import(globals(), 'CssBorder', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder', 'CssBorder')
    HtmlElementNode = _lazy_import(globals(), 'HtmlElementNode', 'aspose.words_foss.rw.html.parser.nodes.htmlelementnode', 'HtmlElementNode')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')


class HtmlTableReader_partial_part_2:
    @overload
    @staticmethod
    def copy_borders(source: Cell, destination: Cell, /) -> None: ...
    @overload
    @staticmethod
    def copy_borders(source: Cell, destination: Cell, rowSpan: int, defaultTopBorder: Border, defaultBottomBorder: Border, setNilForLast: bool, /) -> None: ...
    @staticmethod
    def copy_borders(source: Cell, destination: Cell, rowSpan: int = ..., defaultTopBorder: Border = ..., defaultBottomBorder: Border = ..., setNilForLast: bool = ..., /) -> None:
        if rowSpan is ...:
            for border_key in CellPr.PossibleBorderKeys.values:
                destination.cell_pr.remove(border_key)
                source_border = source.cell_pr[border_key]
                if not isinstance(source_border, Border):
                    source_border = None
                if source_border is not None and not source_border.is_inherited:
                    destination.cell_pr.set_attr(border_key, source_border.clone())
            return

        is_last = (destination.row_index - source.row_index + 1) == rowSpan
        for border_type in CellPr.PossibleBorderKeys.keys:
            border_key = CellPr.PossibleBorderKeys[border_type]
            destination.cell_pr.remove(border_key)

            source_border = source.cell_pr[border_key]
            if not isinstance(source_border, Border):
                source_border = None

            # WORDSNET-28238: 'borders: none' is not always processed correctly in table cells,
            # so empty borders are skipped here.
            if source_border is None:
                continue

            if (not source_border.is_inherited and
                    source_border.is_visible and
                    (border_type != BorderType.Top) and
                    ((border_type != BorderType.Bottom) or is_last)):
                destination.cell_pr.set_attr(border_key, source_border.clone())
            elif border_type == BorderType.Top or border_type == BorderType.Bottom:
                default_border = defaultTopBorder if border_type == BorderType.Top else defaultBottomBorder
                if default_border.is_visible and not default_border.is_nil:
                    new_border = Border(default_border.line_style, default_border.raw_line_width, default_border.color_internal)
                    destination.cell_pr.set_attr(border_key, new_border)

        # The bottom border of the top vertical merged cell should be replaced by a nil border if there are inner
        # horizontal borders in the table, or otherwise it should be an empty border.
        if is_last:
            border_key = CellPr.PossibleBorderKeys[BorderType.Bottom]
            old_border = source.cell_pr[border_key]
            if not isinstance(old_border, Border):
                old_border = None
            if old_border is not None:
                new_border = Border.create_nil_border() if setNilForLast else Border()
                source.cell_pr.set_attr(border_key, new_border)

    def process_cell(self, htmlCell: HtmlCell, rowIndex: int, colIndex: int) -> None:
        self._HtmlTableReader__current_html_cell = htmlCell

        if htmlCell.node is not None:
            self._HtmlTableReader__css_style_tracker.push_element(htmlCell.node, True)

        # WORDSNET-19889: content of columns beyond the limit is imported into the last column.
        if colIndex < Table.MaxColumns:
            model_cell = self._HtmlTableReader__builder.insert_cell()

            # WORDSNET-28462: a cell that starts a new table row has its formatting cleared.
            if model_cell.is_first_cell:
                model_cell.parent_row.table_pr.clear()

            htmlCell.model_cell = model_cell

            # WORDSNET-12113: AllowAutoFit is set after the cell is inserted.
            if not model_cell.parent_table.allow_auto_fit:
                model_cell.parent_table.allow_auto_fit = True

            # Need to clear formatting first because it might be changed by a previous cell.
            self._HtmlTableReader__builder.cell_format.clear_all_formatting()

            # WORDSNET-16021: MS Word sets HideMark to true for all cells.
            model_cell.cell_pr.hide_mark = True

            if self._HtmlTableReader__html_table.is_display_table:
                self._HtmlTableReader__builder.cell_format.left_padding = 0
                self._HtmlTableReader__builder.cell_format.right_padding = 0

            self._HtmlTableReader__builder.cell_format.horizontal_merge = htmlCell.horizontal_merge
            self._HtmlTableReader__builder.cell_format.vertical_merge = htmlCell.vertical_merge
            self._HtmlTableReader__builder.cell_format.vertical_alignment = CellVerticalAlignment.Center

            if htmlCell.node is not None:
                is_cell_empty = not htmlCell.node.contains_text()
                self.css_styles_to_cell(
                    model_cell,
                    rowIndex,
                    htmlCell.col_span,
                    htmlCell.unrestricted_col_span,
                    htmlCell.row_span,
                    is_cell_empty)

            # Some attributes should be also taken from the first nodes in corresponding chains.
            merge_first_html_cell = htmlCell.horizontal_merge_first_cell
            if merge_first_html_cell is None:
                merge_first_html_cell = htmlCell.vertical_merge_first_cell
            if merge_first_html_cell is not None:
                merge_first_cell = merge_first_html_cell.model_cell

                if merge_first_html_cell.vertical_merge != CellMerge.None_:
                    # The TD element selector's border declarations are used for the default borders.
                    self._HtmlTableReader__css_style_tracker.push_element(HtmlElementNode("td"), False)
                    default_top_border = Border()
                    CssBorder.create_border(
                        self._HtmlTableReader__css_style_tracker.element_declarations,
                        BorderType.Top,
                        True).to_model_border(default_top_border)
                    default_bottom_border = Border()
                    CssBorder.create_border(
                        self._HtmlTableReader__css_style_tracker.element_declarations,
                        BorderType.Bottom,
                        True).to_model_border(default_bottom_border)
                    self._HtmlTableReader__css_style_tracker.pop_element()

                    self.copy_borders(
                        merge_first_cell,
                        model_cell,
                        merge_first_html_cell.row_span,
                        default_top_border,
                        default_bottom_border,
                        self._HtmlTableReader__inside_horizontal_css_border.is_visible)
                else:
                    self.copy_borders(merge_first_cell, model_cell)
        else:
            model_cell = self._HtmlTableReader__current_html_row[Table.MaxColumns - 1].model_cell

        # Start of bookmark for an empty row.
        if colIndex == 0 and self._HtmlTableReader__hyperlink_resolver is not None:
            self._HtmlTableReader__hyperlink_resolver.start_inline_bookmark_if_needed(
                self._HtmlTableReader__current_html_row.node)

        if htmlCell.node is not None:
            if self._HtmlTableReader__hyperlink_resolver is not None:
                self._HtmlTableReader__hyperlink_resolver.start_inline_bookmark_if_needed(htmlCell.node)
            # Delegate to the node processor.
            self._HtmlTableReader__node_processor.process_cell(htmlCell.node)
            if self._HtmlTableReader__hyperlink_resolver is not None:
                self._HtmlTableReader__hyperlink_resolver.end_inline_bookmark_if_needed(htmlCell.node)
            self._HtmlTableReader__css_style_tracker.pop_element()
        elif colIndex < Table.MaxColumns:
            # WORDSNET-9232: clear paragraph formatting for empty cells.
            self._HtmlTableReader__builder.paragraph_format.clear_formatting()

        # WORDSNET-11248 and 11618: bookmarks just before a table are imported at the beginning
        # of the paragraph of the first table's cell.
        if (rowIndex == 0 and colIndex == 0 and
                isinstance(model_cell.parent_table.next_sibling, Paragraph)):
            next_para = model_cell.parent_table.next_sibling
            while next_para.last_child is not None:
                last_child = next_para.last_child
                if (last_child.node_type != NodeType.BookmarkStart and
                        last_child.node_type != NodeType.BookmarkEnd):
                    break

                if last_child.node_type == NodeType.BookmarkStart:
                    bookmark_name = last_child.name
                elif last_child.node_type == NodeType.BookmarkEnd:
                    bookmark_name = last_child.name
                else:
                    bookmark_name = ''

                if (self._HtmlTableReader__hyperlink_resolver is not None and
                        not self._HtmlTableReader__hyperlink_resolver.contains_started_anchor_bookmark(bookmark_name)):
                    break

                bookmark_node = last_child
                bookmark_node.remove()
                model_cell.first_paragraph.insert(bookmark_node, None, True)

    def set_inside_borders(self, row: Row) -> None:
        row_table_pr = row.table_pr
        if (self._HtmlTableReader__inside_horizontal_css_border is not None and
                (self._HtmlTableReader__inside_horizontal_css_border.is_visible or
                 self._HtmlTableReader__inside_horizontal_css_border.is_aw_border)):
            row_table_pr.set_attr(tableattr.BorderHorizontal, Border())
            self._HtmlTableReader__inside_horizontal_css_border.to_model_border(row_table_pr.border_horizontal)
        if (self._HtmlTableReader__inside_vertical_css_border is not None and
                (self._HtmlTableReader__inside_vertical_css_border.is_visible or
                 self._HtmlTableReader__inside_vertical_css_border.is_aw_border)):
            row_table_pr.set_attr(tableattr.BorderVertical, Border())
            self._HtmlTableReader__inside_vertical_css_border.to_model_border(row_table_pr.border_vertical)