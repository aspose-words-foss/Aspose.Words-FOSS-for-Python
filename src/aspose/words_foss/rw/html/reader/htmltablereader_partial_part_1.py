from __future__ import annotations
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import csswidthstyleconverter
    from aspose.words_foss.model.borders.bordercollection import BorderCollection
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders import CssBoxBorders
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.text.textorientation import TextOrientation
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    csswidthstyleconverter = _lazy_import(globals(), 'csswidthstyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'csswidthstyleconverter')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    CssBorder = _lazy_import(globals(), 'CssBorder', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder', 'CssBorder')
    CssBoxBorders = _lazy_import(globals(), 'CssBoxBorders', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders', 'CssBoxBorders')
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    TextOrientation = _lazy_import(globals(), 'TextOrientation', 'aspose.words_foss.model.text.textorientation', 'TextOrientation')


class HtmlTableReader_partial_part_1:

    def apply_collapsed_borders_to_cell(self, cell: Cell, cellIndex: int, rowIndex: int, colSpan: int, rowSpan: int) -> CssBoxBorders:
        current_html_cell = self._HtmlTableReader__current_html_cell
        current_html_row = self._HtmlTableReader__current_html_row
        html_table = self._HtmlTableReader__html_table

        cell_css_borders = current_html_cell.css_borders
        cell_borders = (
            cell_css_borders
            if cell_css_borders is not None
            else CssBoxBorders.create_borders(self._HtmlTableReader__css_style_tracker.element_declarations, True)
        )

        # WORDSNET-10395 Cells with negative row indexes are caption cells
        # and they should not participate in the border conflict resolution.
        if rowIndex < 0:
            cell_borders.to_model_borders(cell.cell_format.borders)
        else:
            border_types = [BorderType.Top, BorderType.Right, BorderType.Bottom, BorderType.Left]
            applied_borders = [None, None, None, None]
            applied_border_index = 0
            for border_type in border_types:
                winner_border = self.get_winner_border(border_type, cellIndex, rowIndex, colSpan, rowSpan)

                # When importing Rtl direction table into the AW model the left and the right
                # cell borders are switched.
                rtl_aware_border_type = border_type
                if self._HtmlTableReader__is_rtl_table:
                    if border_type == BorderType.Left:
                        rtl_aware_border_type = BorderType.Right
                    elif border_type == BorderType.Right:
                        rtl_aware_border_type = BorderType.Left

                model_border = cell.cell_format.borders[rtl_aware_border_type]

                if winner_border.is_visible or winner_border.is_aw_border:
                    winner_border.to_model_border(model_border)
                    applied_borders[applied_border_index] = winner_border
                else:
                    # WORDSNET-21609 Adds nil-borders instead of empty ones for inner table borders.
                    is_inside_border_visible = (
                        (
                            (rtl_aware_border_type == BorderType.Left or rtl_aware_border_type == BorderType.Right)
                            and self._HtmlTableReader__inside_vertical_css_border.is_visible
                        )
                        or (
                            (rtl_aware_border_type == BorderType.Top or rtl_aware_border_type == BorderType.Bottom)
                            and self._HtmlTableReader__inside_horizontal_css_border.is_visible
                        )
                    )
                    if (
                        is_inside_border_visible
                        and (cellIndex != 0 or rtl_aware_border_type != BorderType.Left)
                        and (cellIndex != current_html_row.cell_count - 1 or rtl_aware_border_type != BorderType.Right)
                        and (rowIndex != 0 or rtl_aware_border_type != BorderType.Top)
                        and (rowIndex != html_table.row_count - 1 or rtl_aware_border_type != BorderType.Bottom)
                    ):
                        winner_border.to_model_border(model_border)
                        model_border.is_nil = True

                applied_border_index += 1

            cell_borders = CssBoxBorders(
                applied_borders[0],
                applied_borders[1],
                applied_borders[2],
                applied_borders[3],
            )
        return cell_borders

    def apply_rotate_transformation(self, cell: Cell) -> None:
        # The "writing-mode" CSS property with value 'tb-rl' always parses as TextOrientation.VerticalFarEast.
        if cell.cell_format.orientation == TextOrientation.VerticalFarEast:
            transform_declaration = self._HtmlTableReader__css_style_tracker.element_declarations["transform"]

            if (
                transform_declaration is None
                or transform_declaration.value.first_value.value_type != CssValueType.Function
            ):
                return

            function_value = transform_declaration.value.first_value
            if (
                function_value.name == "rotate"
                and function_value.arguments.count == 1
                and function_value.arguments[0].value_type == CssValueType.Degree
                and mathutil.are_equal(180.0, function_value.arguments[0].double_value)
            ):
                cell.cell_format.orientation = TextOrientation.Upward

    def apply_row_and_column_background_color_to_cell(self, cell: Cell) -> None:
        # This method applies only background color that is specified indirectly: on table columns and rows.
        # Background color specified directly on table cells is applied somewhere else.
        if self._HtmlTableReader__css_style_tracker.element_declarations["background-color"] is not None:
            return

        current_html_row = self._HtmlTableReader__current_html_row
        if current_html_row is not None:
            row_background_declaration = current_html_row.declarations["background-color"]
            if row_background_declaration is not None:
                row_background_declaration.to_cell_format(cell.cell_format)
                return

            if current_html_row.row_group is not None:
                row_group_background_declaration = current_html_row.row_group.declarations["background-color"]
                if row_group_background_declaration is not None:
                    row_group_background_declaration.to_cell_format(cell.cell_format)
                    return

        html_table = self._HtmlTableReader__html_table
        if html_table.col_element_count > cell.column_index:
            col = html_table.get_col(cell.column_index)
            col_declarations = col.declarations

            col_background_declaration = col_declarations["background-color"]
            if col_background_declaration is not None:
                col_background_declaration.to_cell_format(cell.cell_format)
                return

            if col.col_group is not None:
                group_background_declaration = col.col_group.declarations["background-color"]
                if group_background_declaration is not None:
                    group_background_declaration.to_cell_format(cell.cell_format)

    def apply_separate_borders_to_cell(self, cellBorders: BorderCollection) -> CssBoxBorders:
        current_html_cell = self._HtmlTableReader__current_html_cell
        cell_css_borders = current_html_cell.css_borders
        css_borders = (
            cell_css_borders
            if cell_css_borders is not None
            else CssBoxBorders.create_borders(self._HtmlTableReader__css_style_tracker.element_declarations, True)
        )

        if css_borders.top.is_visible or css_borders.top.is_aw_border:
            css_borders.top.to_model_border(cellBorders.top)
        if css_borders.bottom.is_visible or css_borders.bottom.is_aw_border:
            css_borders.bottom.to_model_border(cellBorders.bottom)

        # When importing Rtl direction table into the AW model the left and the right
        # cell borders are switched.
        is_rtl_table = self._HtmlTableReader__is_rtl_table
        if css_borders.left.is_visible or css_borders.left.is_aw_border:
            css_borders.left.to_model_border(cellBorders.right if is_rtl_table else cellBorders.left)

        if css_borders.right.is_visible or css_borders.right.is_aw_border:
            css_borders.right.to_model_border(cellBorders.left if is_rtl_table else cellBorders.right)

        return css_borders

    def apply_table_borders(self, table: Table, topCaptionCount: int, bottomCaptionCount: int) -> None:
        # Table borders are applied at row level, but only to 'normal' table rows, not to captions.
        first_table_row_index = topCaptionCount
        last_table_row_index = table.rows.count - bottomCaptionCount - 1
        for i in range(first_table_row_index, last_table_row_index + 1):
            row_borders = table.rows[i].row_format.borders
            html_table_borders = self._HtmlTableReader__html_table.css_borders
            if html_table_borders.top.is_visible or html_table_borders.top.is_aw_border:
                html_table_borders.top.to_model_border(row_borders.top)
            if html_table_borders.right.is_visible or html_table_borders.right.is_aw_border:
                html_table_borders.right.to_model_border(row_borders.right)
            if html_table_borders.bottom.is_visible or html_table_borders.bottom.is_aw_border:
                html_table_borders.bottom.to_model_border(row_borders.bottom)
            if html_table_borders.left.is_visible or html_table_borders.left.is_aw_border:
                html_table_borders.left.to_model_border(row_borders.left)

    def apply_width_style_to_cell(self, cell: Cell, colSpan: int, isCellEmpty: bool, appliedBorders: CssBoxBorders) -> None:
        html_table = self._HtmlTableReader__html_table

        col_declarations = CssDeclarationCollection.Empty
        spanned_col_declarations = None
        if cell.column_index < html_table.col_element_count:
            col = html_table.get_col(cell.column_index)
            col_declarations = col.declarations

            # If the cell spans more than one column, get declarations of additional COL elements.
            # Note that we create the corresponding array only when needed, because it's a rare case where a table
            # contains both COL elements and cells that span multiple columns.
            if colSpan >= 2:
                last_column_index = min(html_table.col_element_count, cell.column_index + colSpan) - 1
                spanned_col_declarations = [None] * (last_column_index - cell.column_index)
                for col_index in range(cell.column_index + 1, last_column_index + 1):
                    spanned_col = html_table.get_col(col_index)
                    spanned_col_declarations[col_index - cell.column_index - 1] = spanned_col.declarations

        csswidthstyleconverter.to_cell_format(
            cell.cell_format,
            self._HtmlTableReader__css_style_tracker.element_declarations,
            col_declarations,
            spanned_col_declarations,
            appliedBorders,
            not self._HtmlTableReader__apply_formatting_as_ms_word,
            html_table.is_border_collapsed,
            isCellEmpty,
        )

        if cell.is_first_cell and cell.parent_row.is_first_row:
            html_table.first_row_first_cell_left_border = appliedBorders.left

        if cell.is_last_cell and cell.parent_row.is_first_row:
            html_table.first_row_last_cell_right_border = appliedBorders.right

    def css_styles_to_cell(self, cell: Cell, rowIndex: int, colSpan: int, unrestrictedColSpan: int, rowSpan: int, isCellEmpty: bool) -> None:

        if self._HtmlTableReader__html_table.is_border_collapsed:
            applied_borders = self.apply_collapsed_borders_to_cell(cell, cell.column_index, rowIndex, colSpan, rowSpan)
        else:
            applied_borders = self.apply_separate_borders_to_cell(cell.cell_format.borders)

        for declaration in self._HtmlTableReader__css_style_tracker.element_declarations:
            declaration.to_cell_format(cell.cell_format)

        self.apply_width_style_to_cell(cell, unrestrictedColSpan, isCellEmpty, applied_borders)
        self.apply_row_and_column_background_color_to_cell(cell)

        # WORDSNET-19526 CSS propery "writing-mode" doesn't support text
        # rotated 90 degrees counterclockwise (upward). We use the "transform" property to emulate this.
        self.apply_rotate_transformation(cell)

    def css_styles_to_row(self, row: Row) -> None:
        for declaration in self._HtmlTableReader__css_style_tracker.element_declarations:
            declaration.to_row(row)

    def get_cell_border(self, borderType: BorderType) -> CssBorder:
        current_html_cell = self._HtmlTableReader__current_html_cell
        if current_html_cell is None or current_html_cell.css_borders is None:
            return CssBorder.empty()

        return current_html_cell.css_borders[borderType]

    def get_col_border(self, borderType: BorderType, cellIndex: int, rowIndex: int) -> CssBorder:
        html_table = self._HtmlTableReader__html_table
        if (
            html_table is None
            or cellIndex >= html_table.col_element_count
            or (borderType == BorderType.Top and rowIndex != 0)
            or (borderType == BorderType.Bottom and rowIndex != html_table.row_count - 1)
        ):
            return CssBorder.empty()

        return html_table.get_col(cellIndex).css_borders[borderType]

    def get_col_group_border(self, borderType: BorderType, cellIndex: int, rowIndex: int) -> CssBorder:
        html_table = self._HtmlTableReader__html_table
        if html_table is None or html_table.col_element_count <= cellIndex:
            return CssBorder.empty()

        if borderType == BorderType.Top:
            return (
                html_table.get_col(cellIndex).col_group.css_borders.top
                if rowIndex == 0
                else CssBorder.empty()
            )
        if borderType == BorderType.Right:
            return self.get_col_group_right_border(cellIndex)
        if borderType == BorderType.Bottom:
            return (
                html_table.get_col(cellIndex).col_group.css_borders.bottom
                if rowIndex == html_table.row_count - 1
                else CssBorder.empty()
            )
        if borderType == BorderType.Left:
            return self.get_col_group_left_border(cellIndex)
        raise InvalidOperationException("Unknown border type")

    def get_col_group_left_border(self, cellIndex: int) -> CssBorder:
        html_table = self._HtmlTableReader__html_table
        col_group = html_table.get_col(cellIndex).col_group
        prev_col_group = html_table.get_col(cellIndex - 1).col_group if cellIndex > 0 else None
        return (
            col_group.css_borders.left
            if prev_col_group is not col_group
            else CssBorder.empty()
        )

    def get_col_group_right_border(self, cellIndex: int) -> CssBorder:
        html_table = self._HtmlTableReader__html_table
        current_html_row = self._HtmlTableReader__current_html_row
        col_group = html_table.get_col(cellIndex).col_group
        next_cell_index = cellIndex + 1
        next_col_group = (
            html_table.get_col(next_cell_index).col_group
            if (next_cell_index < current_html_row.cell_count and next_cell_index < html_table.col_element_count)
            else None
        )
        return (
            col_group.css_borders.right
            if next_col_group is not col_group
            else CssBorder.empty()
        )

    def get_row_border(self, borderType: BorderType, cellIndex: int, colSpan: int) -> CssBorder:
        current_html_row = self._HtmlTableReader__current_html_row
        if (
            current_html_row is None
            or (borderType == BorderType.Left and cellIndex != 0)
            or (borderType == BorderType.Right and (cellIndex + colSpan) != current_html_row.cell_count)
        ):
            return CssBorder.empty()

        return current_html_row.css_borders[borderType]

    def get_row_group_border(self, borderType: BorderType, cellIndex: int, rowIndex: int, colSpan: int) -> CssBorder:
        html_table = self._HtmlTableReader__html_table
        current_html_row = self._HtmlTableReader__current_html_row
        if html_table is None or current_html_row is None or current_html_row.row_group is None:
            return CssBorder.empty()

        if borderType == BorderType.Top:
            is_edge_cell = (
                rowIndex == 0
                or html_table[rowIndex - 1].row_group is not current_html_row.row_group
            )
        elif borderType == BorderType.Right:
            is_edge_cell = (cellIndex + colSpan) == current_html_row.cell_count
        elif borderType == BorderType.Bottom:
            is_edge_cell = (
                rowIndex == html_table.row_count - 1
                or html_table[rowIndex + 1].row_group is not current_html_row.row_group
            )
        elif borderType == BorderType.Left:
            is_edge_cell = cellIndex == 0
        else:
            raise InvalidOperationException("Unknown border type")

        return current_html_row.row_group.css_borders[borderType] if is_edge_cell else CssBorder.empty()

    def get_table_border(self, borderType: BorderType, cellIndex: int, rowIndex: int, colSpan: int, rowSpan: int) -> CssBorder:
        html_table = self._HtmlTableReader__html_table
        if html_table is None:
            return CssBorder.empty()

        if borderType == BorderType.Top:
            is_edge_cell = rowIndex == 0
        elif borderType == BorderType.Right:
            is_edge_cell = (cellIndex + colSpan) == self._HtmlTableReader__current_html_row.cell_count
        elif borderType == BorderType.Bottom:
            is_edge_cell = (rowIndex + rowSpan) == html_table.row_count
        elif borderType == BorderType.Left:
            is_edge_cell = cellIndex == 0
        else:
            raise InvalidOperationException("Unknown border type")

        return html_table.css_borders[borderType] if is_edge_cell else CssBorder.empty()

    def get_winner_border(self, borderType: BorderType, cellIndex: int, rowIndex: int, colSpan: int, rowSpan: int) -> CssBorder:
        # WORDSNET-28188 Border with 'nil' style should not participate in border conflict resolution.
        cell_border = self.get_cell_border(borderType)
        if cell_border.is_aw_border:
            return cell_border

        # Rule 4: If border styles differ only in color, then a style set on a cell wins over one on a row, which wins
        # over a row group, column, column group and, lastly, table.
        # Note #1: Elements in this array are ordered as defined in rule 4 of Border Conflict Resolution specification.
        # Note #2: The specification says: When two elements of the same type conflict, then the one further to the left
        # (if the table's 'direction' is 'ltr'; right, if it is 'rtl') and further to the top wins. We ignore this rule
        # in our algorithm because MS Word uses a very similar behavior. We can implement this rule later.
        elements_borders = [
            self.get_row_border(borderType, cellIndex, colSpan),
            self.get_row_group_border(borderType, cellIndex, rowIndex, colSpan),
            self.get_col_border(borderType, cellIndex, rowIndex),
            self.get_col_group_border(borderType, cellIndex, rowIndex),
            self.get_table_border(borderType, cellIndex, rowIndex, colSpan, rowSpan),
        ]
        winner_border = cell_border
        for element_border in elements_borders:
            if winner_border.wins(element_border) < 0:
                winner_border = element_border

        return winner_border