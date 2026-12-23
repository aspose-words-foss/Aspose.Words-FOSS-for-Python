from __future__ import annotations

import re

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders import CssBoxBorders
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.rw.html.css.cssutil import length_to_point
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.reader.htmlcell import HtmlCell
    from aspose.words_foss.rw.html.reader.htmlcol import HtmlCol
    from aspose.words_foss.rw.html.reader.htmlcolgroup import HtmlColGroup
    from aspose.words_foss.rw.html.css.htmlelementdisplaystate import HtmlElementDisplayState
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.reader.htmlrow import HtmlRow
    from aspose.words_foss.rw.html.reader.htmlrowgroup import HtmlRowGroup
    from aspose.words_foss.rw.html.reader.htmltablecaption import HtmlTableCaption
    from aspose.words_foss.rw.html.parser.nodes.htmltextnode import HtmlTextNode
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    CssBoxBorders = _lazy_import(globals(), 'CssBoxBorders', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders', 'CssBoxBorders')
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    length_to_point = _lazy_import(globals(), 'length_to_point', 'aspose.words_foss.rw.html.css.cssutil', 'length_to_point')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    HtmlCell = _lazy_import(globals(), 'HtmlCell', 'aspose.words_foss.rw.html.reader.htmlcell', 'HtmlCell')
    HtmlCol = _lazy_import(globals(), 'HtmlCol', 'aspose.words_foss.rw.html.reader.htmlcol', 'HtmlCol')
    HtmlColGroup = _lazy_import(globals(), 'HtmlColGroup', 'aspose.words_foss.rw.html.reader.htmlcolgroup', 'HtmlColGroup')
    HtmlElementDisplayState = _lazy_import(globals(), 'HtmlElementDisplayState', 'aspose.words_foss.rw.html.css.htmlelementdisplaystate', 'HtmlElementDisplayState')
    HtmlElementNode = _lazy_import(globals(), 'HtmlElementNode', 'aspose.words_foss.rw.html.parser.nodes.htmlelementnode', 'HtmlElementNode')
    HtmlRow = _lazy_import(globals(), 'HtmlRow', 'aspose.words_foss.rw.html.reader.htmlrow', 'HtmlRow')
    HtmlRowGroup = _lazy_import(globals(), 'HtmlRowGroup', 'aspose.words_foss.rw.html.reader.htmlrowgroup', 'HtmlRowGroup')
    HtmlTableCaption = _lazy_import(globals(), 'HtmlTableCaption', 'aspose.words_foss.rw.html.reader.htmltablecaption', 'HtmlTableCaption')
    HtmlTextNode = _lazy_import(globals(), 'HtmlTextNode', 'aspose.words_foss.rw.html.parser.nodes.htmltextnode', 'HtmlTextNode')


class HtmlTable:
    def __init__(self, cssStyleTracker: CssStyleTracker, isXhtml: bool) -> None:

        self.__css_style_tracker: CssStyleTracker = cssStyleTracker
        self.__rows: list[HtmlRow] = []
        self.__captions: list[HtmlTableCaption] = []
        self.__html_cols: list[HtmlCol] = []
        self.__current_html_row_group: HtmlRowGroup = None
        self.__current_html_col_group: HtmlColGroup = None
        self.__is_in_table: bool = False
        self.__is_css_table: bool = False
        self.__is_xhtml: bool = isXhtml
        self.__column_count: int = 0
        self.__is_display_table: bool = False
        self.__first_row_first_cell_left_border: CssBorder = None
        self.__first_row_last_cell_right_border: CssBorder = None

        table_declarations = self.__css_style_tracker.element_declarations
        self.__css_borders = CssBoxBorders.create_borders(table_declarations, False)

        border_collapse_declaration = table_declarations["border-collapse"]
        self.__is_border_collapsed = (border_collapse_declaration is not None) and \
            border_collapse_declaration.value.equals(CssValue.collapse())

    def add_cells_to_row(self, rowIndex: int, cellCount: int, cellBorders: CssBoxBorders) -> None:
        for _ in range(cellCount):
            self[rowIndex].add(HtmlCell(cellBorders))

    @property
    def caption_count(self) -> int:
        return len(self.__captions)

    @property
    def col_element_count(self) -> int:
        return len(self.__html_cols)

    @property
    def column_count(self) -> int:
        return self.__column_count

    @column_count.setter
    def column_count(self, value: int) -> None:
        self.__column_count = value

    @staticmethod
    def create(tableNode: HtmlElementNode, cssStyleTracker: CssStyleTracker, isXhtml: bool) -> HtmlTable:

        # The node name must be 'table' because this tag does not depend on "display" style
        # and is always processed as table.

        html_table = HtmlTable(cssStyleTracker, isXhtml)
        html_table.fill(tableNode)
        return html_table

    @property
    def css_borders(self) -> CssBoxBorders:
        return self.__css_borders

    @property
    def cur_row(self) -> HtmlRow:
        index = len(self.__rows) - 1
        if not 0 <= index < len(self.__rows):
            # .NET raises ArgumentOutOfRangeException for a List index out of range.
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection.")
        return self.__rows[index]

    def fill(self, tableNode: HtmlElementNode) -> None:
        self.__is_display_table = tableNode.name != "table"

        self.process_node(tableNode)

        self.vertical_merge()

        # WORDSNET-20250 Remove extra empty cells that are added because of "colspan" attributes.
        self.remove_extra_empty_cells()

        self.make_rows_same_length()

        self.__column_count = self.get_max_column_count()

    @property
    def first_row_first_cell_left_border(self) -> CssBorder:
        return self.__first_row_first_cell_left_border

    @first_row_first_cell_left_border.setter
    def first_row_first_cell_left_border(self, value: CssBorder) -> None:
        self.__first_row_first_cell_left_border = value

    @property
    def first_row_last_cell_right_border(self) -> CssBorder:
        return self.__first_row_last_cell_right_border

    @first_row_last_cell_right_border.setter
    def first_row_last_cell_right_border(self, value: CssBorder) -> None:
        self.__first_row_last_cell_right_border = value

    def get_caption(self, index: int) -> HtmlTableCaption:
        if not 0 <= index < len(self.__captions):
            # .NET raises ArgumentOutOfRangeException for a List index out of range.
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection.")
        return self.__captions[index]

    def get_col(self, colIndex: int) -> HtmlCol:
        if not 0 <= colIndex < len(self.__html_cols):
            # .NET raises ArgumentOutOfRangeException for a List index out of range.
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection.")
        return self.__html_cols[colIndex]

    def get_max_column_count(self) -> int:
        result = 0
        for row in self.__rows:
            result = max(result, row.cell_count)
        return result

    def handle_cell_node_start(self, node: HtmlElementNode) -> None:
        # WORDSNET-8117 In order to provide export/import roundtrip
        # here we should ignore unnecessary cells previously added on HTML import.
        style = node.attributes.get_attribute_value("style", "")
        if node.get_inner_text() == "" and \
                re.search(r"width:0pt; height:\d+(\.\d+)?pt; border:none", style) is not None:
            return

        # If have no rows but got a TD, it is invalid table, ignore TD.
        if len(self.__rows) == 0:
            return

        # WORDSNET-19917 The "colspan" value of a "td" element must be greater than 0 and less
        # than or equal to 1000.
        # See https://html.spec.whatwg.org/multipage/tables.html#attr-tdth-colspan
        col_span = node.attributes.get_attribute_value("colspan", 1, 1000)

        # WORDSNET-19917 The "rowspan" value of a "td" element must be greater than 0 and less
        # than or equal to 65534.
        # See https://html.spec.whatwg.org/multipage/tables.html#attr-tdth-rowspan
        row_span = node.attributes.get_attribute_value("rowspan", 1, 65534)

        first_cell = HtmlCell(node, CssBoxBorders.create_borders(self.__css_style_tracker.element_declarations, True))
        first_cell.col_span = col_span
        first_cell.unrestricted_col_span = col_span
        first_cell.row_span = row_span
        self.cur_row.add(first_cell)

        if col_span > 1:
            # Process horizontal merge by adding more cells to the row.
            first_cell.horizontal_merge = CellMerge.First

            for remaining_col_span in range(col_span - 1, 0, -1):
                cell = HtmlCell(first_cell.css_borders)
                cell.horizontal_merge = CellMerge.Previous
                cell.horizontal_merge_first_cell = first_cell

                # Store 'rowspan' value in generated empty cells in case the original cell has both
                # 'colspan' and 'rowspan' attributes specified. 'rowspan' will be processed later, after
                # all rows are loaded.
                cell.col_span = remaining_col_span
                cell.unrestricted_col_span = remaining_col_span
                cell.row_span = row_span
                self.cur_row.add(cell)

        # WORDSNET-9219 Consider only cells which span one row.
        if row_span == 1:
            height_declaration = self.__css_style_tracker.element_declarations["height"]
            if height_declaration is not None:
                cell_height = length_to_point(height_declaration.value)
                if not mathutil.is_min_value(cell_height) and cell_height > self.cur_row.max_cell_height_in_row:
                    self.cur_row.max_cell_height_in_row = cell_height

    def handle_column_group_node_start(self) -> None:
        self.__current_html_col_group = HtmlColGroup(self.__css_style_tracker.element_declarations)

    def handle_group_node_start(self, node: HtmlElementNode) -> None:
        self.__current_html_row_group = HtmlRowGroup(node, self.__css_style_tracker.element_declarations)

    def handle_node_end(self, node: HtmlElementNode) -> None:
        display_type = self.__css_style_tracker.element_display_type
        name = node.name

        if ((self.__is_css_table and
             (display_type == CssDisplayType.TableHeaderGroup or
              display_type == CssDisplayType.TableFooterGroup or
              display_type == CssDisplayType.TableRowGroup)) or
                name == "thead" or name == "tbody" or name == "tfoot"):
            self.__current_html_row_group = None
            return

        if (self.__is_css_table and display_type == CssDisplayType.TableColumnGroup) or name == "colgroup":

            # "Colgroup" attributes are applied if the column group doesn't contain "col" elements.
            if (len(self.__html_cols) == 0 or
                    self.__html_cols[len(self.__html_cols) - 1].col_group is not self.__current_html_col_group):
                # A <colgroup> element can cover multiple columns if the "span" attribute is specified.
                # WORDSNET-19917 The "span" value of a "colgroup" attribute must be greater than 0 and less
                # than or equal to 1000, and its default value is 1.
                # See https://html.spec.whatwg.org/multipage/tables.html#attr-colgroup-span
                span = node.attributes.get_attribute_value("span", 1, 1000)
                for _ in range(span):
                    self.__html_cols.append(
                        HtmlCol(self.__current_html_col_group.declarations, self.__current_html_col_group))

            self.__current_html_col_group = None
            return

    def handle_node_start(self, node: HtmlElementNode) -> bool:
        display_type = self.__css_style_tracker.element_display_type
        name = node.name

        # WORDSNET-21365 TR and TD elements should be processed before a check for 'display: table' CSS
        # property.
        if (self.__is_css_table and display_type == CssDisplayType.TableRow) or name == "tr":
            # In case the table consists of non-table tags (display: table-cell, table-row, etc ),
            # sometimes it is required to create missing elements if they are not explicitly defined.
            if name != "tr":
                self.handle_group_node_start(node)

            return self.handle_row_node_start(node)

        if (self.__is_css_table and display_type == CssDisplayType.TableCell) or name == "td" or name == "th":
            # In case the table consists of non-table tags (display: table-cell, table-row, etc ),
            # sometimes it is required to create missing elements if they are not explicitly defined.
            if self.__is_css_table and len(self.__rows) == 0 and (name != "td" or name != "th"):
                self.handle_group_node_start(node)
                self.handle_row_node_start(node)

            self.handle_cell_node_start(node)
            return True

        if display_type == CssDisplayType.Table or display_type == CssDisplayType.InlineTable or name == "table":
            if self.__is_in_table:
                return False  # Do not process nested table here. HtmlTable represents one table.
            self.__is_in_table = True
            self.__is_css_table = name != "table"
            return True

        if (self.__is_css_table and display_type == CssDisplayType.TableCaption) or name == "caption":
            self.__captions.append(HtmlTableCaption(node, self.__css_style_tracker.element_declarations))
            # Do not search for table elements inside captions.
            return False

        if ((self.__is_css_table and
             (display_type == CssDisplayType.TableHeaderGroup or
              display_type == CssDisplayType.TableFooterGroup or
              display_type == CssDisplayType.TableRowGroup)) or
                name == "thead" or name == "tbody" or name == "tfoot"):
            self.handle_group_node_start(node)
            return True

        if (self.__is_css_table and display_type == CssDisplayType.TableColumnGroup) or name == "colgroup":
            self.handle_column_group_node_start()
            return True

        if (self.__is_css_table and display_type == CssDisplayType.TableColumn) or name == "col":
            if self.__current_html_col_group is None:
                self.__current_html_col_group = HtmlColGroup()

            # WORDSNET-10157 If 'col' element has 'span' attribute, then 'col' attributes should be applied a 'span'
            # number times.
            # WORDSNET-19917 The "span" value of a "col" attribute must be greater than 0 and less
            # than or equal to 1000, and its default value is 1.
            # See https://html.spec.whatwg.org/multipage/tables.html#attr-col-span
            span = node.attributes.get_attribute_value("span", 1, 1000)
            for _ in range(span):
                self.__html_cols.append(
                    HtmlCol(self.__css_style_tracker.element_declarations, self.__current_html_col_group))

            # Do not search for table elements inside col.
            return False

        return False

    def handle_row_node_start(self, node: HtmlElementNode) -> bool:
        # WORDSNET-968 Remove the zero height extra row appended by AW to the HTML table during export.
        # The last table row with empty cells can be used to define column widths. It would be correct not to delete it
        # but sometimes it's enclosed with <!--[if !supportMisalignedColumns]--> - <!--[endif]--> brackets.
        # MS Word skips such row but we don't support this syntax and so it's better to just remove empty row.
        if HtmlTable.is_column_alignment_row(node, self.__css_style_tracker.element_declarations):
            return False

        # WORDSNET-8838 If a table has no row group elements, the HTML 5 parser creates a TBODY element enclosing all
        # table rows. The XHTML parser, however, returns such tables without any correction. As a result, tables in XHTML
        # documents may have no row group elements.
        # In order to work around that issue, here we create a new fake TBODY element without any style declarations.
        row_group = self.__current_html_row_group
        if row_group is None and self.__is_xhtml:
            row_group = HtmlRowGroup(HtmlElementNode("tbody", False), CssDeclarationCollection())

        self.__rows.append(HtmlRow(node, self.__css_style_tracker.element_declarations, row_group))
        return True

    def insert_cell(self, rowIndex: int, cellIndex: int, cell: HtmlCell) -> None:
        row = self[rowIndex]

        # Add a placeholder cell.
        row.add(None)

        dst_index = row.cell_count - 1
        src_index = dst_index - 1

        while src_index >= cellIndex:
            # Decrement the source index until it points to a non-merged cell.
            while row[src_index].vertical_merge != CellMerge.None_:
                src_index -= 1

                # WORDSNET-20270 If "rowspan" of a HTML cell is greater than the number of available rows,
                # don't try to insert a cell to a non-existent row.
                if src_index < 0:
                    # Remove the cell that we've added at the beginning of this method.
                    row.remove_last_cell()
                    return

            # Shift the cell.
            row[dst_index] = row[src_index]

            dst_index = src_index
            src_index = dst_index - 1

        # Insert the target cell.
        row[cellIndex] = cell

    @property
    def is_border_collapsed(self) -> bool:
        return self.__is_border_collapsed

    @staticmethod
    def is_column_alignment_row(node: HtmlElementNode, declarations: CssDeclarationCollection) -> bool:
        # The special row is always a <tr> element.
        if node.name != "tr":
            return False

        # The special row always has zero length.
        height_declaration = declarations["height"]
        if height_declaration is None or \
                not mathutil.is_zero(height_declaration.value.first_value.double_value):
            return False

        # The special row is always last in a table.
        next_sibling = node.next_sibling
        if next_sibling is not None:
            if (not isinstance(next_sibling, HtmlTextNode)
                    or next_sibling.contains_text()
                    or next_sibling.next_sibling is not None):
                # There is an element or meaninful text after this row.
                return False

        # The special row contains one or more empty cells that are always <td> elements. Each cell can contain nothing
        # but a single whitespace child.
        cell_count = 0
        children = node.children
        for i in range(children.count):
            child = children[i]
            if isinstance(child, HtmlElementNode):
                child_element = child
                if child_element.name != "td" or child_element.children.count > 1:
                    return False
                if child_element.children.count == 1:
                    only_child = child_element.children[0]
                    if not isinstance(only_child, HtmlTextNode) or only_child.contains_text():
                        return False
                cell_count += 1
            elif child.contains_text():
                return False

        return cell_count > 0

    @property
    def is_display_table(self) -> bool:
        return self.__is_display_table

    @is_display_table.setter
    def is_display_table(self, value: bool) -> None:
        self.__is_display_table = value

    def make_rows_same_length(self) -> None:
        column_count = self.get_max_column_count()

        for row in self.__rows:
            while row.cell_count < column_count:
                row.add(HtmlCell(CssBoxBorders.create_empty()))

    def process_node(self, node: HtmlElementNode) -> None:
        # Counters should be updated only once per element and they will be updated when this element will be processed
        # by the HTML table reader.
        self.__css_style_tracker.push_element(node, False)

        if self.__css_style_tracker.element_display_state == HtmlElementDisplayState.Visible:
            if self.handle_node_start(node):
                children = node.children
                for i in range(children.count):
                    child = children[i]
                    if isinstance(child, HtmlElementNode):
                        self.process_node(child)
                self.handle_node_end(node)

        self.__css_style_tracker.pop_element()

    def remove_extra_empty_cells(self) -> None:
        max_column_count_without_extra_empty_cells = 0
        for row in self.__rows:
            max_column_count_without_extra_empty_cells = max(
                max_column_count_without_extra_empty_cells,
                row.get_column_count_without_trailing_empty_extra_cells())

        # Remove all empty extra cells at the end of each row.
        for row in self.__rows:
            while row.cell_count > max_column_count_without_extra_empty_cells:
                cell = row[row.cell_count - 1]
                first_merged_cell = cell.horizontal_merge_first_cell
                if first_merged_cell is not None and first_merged_cell.col_span > 1:
                    first_merged_cell.col_span -= 1

                row.remove_last_cell()

    @property
    def row_count(self) -> int:
        return len(self.__rows)

    def vertical_merge(self) -> None:
        column_count = self.get_max_column_count()

        for column_index in range(column_count):
            for row_index in range(len(self.__rows)):
                row = self[row_index]

                if row.cell_count <= column_index:
                    continue

                first_cell = row[column_index]

                # Limit rowspan by the number of remaining rows below.
                index_after_row_span = min(row_index + first_cell.row_span, len(self.__rows))

                # Start with 1 because this is for the second and consecutive cells.
                for span_row_index in range(row_index + 1, index_after_row_span):
                    # WORDSNET-15611 Rowspans cannot cross row group borders.
                    if self[span_row_index].row_group is not row.row_group:
                        break

                    # The first (0 index) cell in the span gets this attribute, but only if there are rows to span.
                    first_cell.vertical_merge = CellMerge.First

                    if column_index + 1 > self[span_row_index].cell_count:
                        # The next row is shorter than that with the rowspan cell, so append empty cells.
                        self.add_cells_to_row(
                            span_row_index,
                            column_index - self[span_row_index].cell_count + 1,
                            first_cell.css_borders)
                    else:
                        # Otherwise insert an empty cell at cellIndex.
                        if self[span_row_index][column_index].horizontal_merge != CellMerge.Previous:
                            self.insert_cell(span_row_index, column_index, HtmlCell(first_cell.css_borders))

                    cur_cell = self[span_row_index][column_index]
                    cur_cell.vertical_merge = CellMerge.Previous
                    cur_cell.vertical_merge_first_cell = first_cell

                    # WORDSNET-12435 Don't break existing horizontal merge.
                    if cur_cell.horizontal_merge != CellMerge.Previous:
                        # Copy the horizontal merge attribute from the top cell to all vertically merged
                        # cells below. This covers the situation when a cell has both colspan and rowspan.
                        cur_cell.horizontal_merge = first_cell.horizontal_merge
                        cur_cell.horizontal_merge_first_cell = first_cell.horizontal_merge_first_cell

    def __getitem__(self, index: int) -> HtmlRow:
        if not 0 <= index < len(self.__rows):
            # .NET raises ArgumentOutOfRangeException for a List index out of range.
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection.")
        return self.__rows[index]