from __future__ import annotations

import sys
from typing import overload

from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.tables.preferredwidthtype import PreferredWidthType
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.model.tables.cellformat import CellFormat
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders import CssBoxBorders
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


__max_cell_width: float = 15 * 72.0
__max_table_width: float = 15 * 72.0


def get_border_width(border: Border, appliedBorder: CssBorder) -> float:
    if border is None or not border.is_visible:
        return 0.0
    return appliedBorder.css_border_width if appliedBorder is not None else border.border_width


def get_length(paddingDeclaration: CssDeclaration) -> float:
    if paddingDeclaration is None:
        return 0.0
    length = cssutil.length_to_point(paddingDeclaration.value)
    if mathutil.are_equal(length, -sys.float_info.max):
        length = 0.0
    return length


def get_prefered_cell_width(cellDeclarations: CssDeclarationCollection, colDeclarations: CssDeclarationCollection, spannedColDeclarations: list[CssDeclarationCollection], isCellEmpty: bool) -> PreferredWidth:
    # First, try to get width from the cell itself.
    result = get_preferred_width(cellDeclarations, isCellEmpty)
    if result is not None:
        return result

    # Second, try to get width from the corresponding COL element.
    result = get_preferred_width(colDeclarations, isCellEmpty)

    # If the cell spans more than one COL element, try to sum widths specified on all of them.
    if result is not None and spannedColDeclarations is not None:

        sum_value_raw = result.value_raw
        for single_spanned_col_declaration in spannedColDeclarations:
            additional_width = get_preferred_width(single_spanned_col_declaration, isCellEmpty)
            if additional_width is None or additional_width.type_ != result.type_:
                # We can sum only compatible widths that have the same type.
                result = None
                break
            sum_value_raw += additional_width.value_raw

        # If all widths specified on all COL elements are compatible, return their sum. Otherwise, return no width.
        if result is not None:
            result = PreferredWidth.from_raw_safe(result.type_, sum_value_raw)

    return result


@overload
def get_preferred_width(propertyValue: CssPropertyValue, /) -> PreferredWidth: ...
@overload
def get_preferred_width(cssDeclarations: CssDeclarationCollection, isCellEmpty: bool, /) -> PreferredWidth: ...
def get_preferred_width(propertyValue: CssPropertyValue | CssDeclarationCollection, isCellEmpty: bool = ..., /) -> PreferredWidth:
    if isCellEmpty is ...:
        # CssPropertyValue form
        if propertyValue.count != 1:
            return None

        preferred_width = None
        css_value = propertyValue.first_value
        if css_value.value_type == CssValueType.Percentage:
            width_percent_raw = css_value.double_value
            if width_percent_raw >= 0:
                width_percent_raw = PreferredWidth.limit_percents_to_safe_range(width_percent_raw)
                preferred_width = PreferredWidth.from_percent_safe(width_percent_raw)
        else:
            width_raw = cssutil.length_to_point(css_value)
            if width_raw >= 0:
                width_raw = PreferredWidth.limit_points_to_safe_range(width_raw)
                preferred_width = PreferredWidth.from_points_safe(width_raw)
        return preferred_width

    # CssDeclarationCollection form
    cssDeclarations = propertyValue
    result = None

    min_width = None
    min_width_declaration = cssDeclarations["min-width"]
    if min_width_declaration is not None:
        min_width = get_preferred_width(min_width_declaration.value)
        # "min-width" doesn't work for table cells in browsers when its value is percentage.
        if min_width.type_ == PreferredWidthType.Percent:
            min_width = None

    # WORDSNET-18622 If a width value is specified, it should be compared with a "min-width" value,
    # and the result is the maximum value among them.
    # Otherwise, if the cell is empty, the result is the "min-width" value,
    # and if the cell is not empty, the result is None that'll be converted to "auto" later.
    cell_width_declaration = cssDeclarations["width"]
    if cell_width_declaration is not None:
        result = get_preferred_width(cell_width_declaration.value)
        if (result is not None
                and min_width is not None
                and min_width.type_ == result.type_
                and result.value < min_width.value):
            result = min_width
    elif isCellEmpty:
        result = min_width

    return result


def setup_paddings(cellDeclarations: CssDeclarationCollection, appliedBorders: CssBoxBorders, cellFormat: CellFormat) -> None:
    # Table borders are already integrated to cell borders if they are "collapsed"
    # and it is wise to use them.

    # WORDSNET-21609 We should add half-width of a border only if the padding value is greater than 0,
    # WORDSNET-23850 Only the left and the right paddings should be adjusted.

    if cellFormat.right_padding > 0 and cellDeclarations[htmlconstants.AsposePaddingRight] is None:
        cellFormat.right_padding += get_border_width(cellFormat.borders.right, appliedBorders.right) / 2

    if cellFormat.left_padding > 0 and cellDeclarations[htmlconstants.AsposePaddingLeft] is None:
        cellFormat.left_padding += get_border_width(cellFormat.borders.left, appliedBorders.left) / 2


def to_cell_format(cellFormat: CellFormat, cellDeclarations: CssDeclarationCollection, colDeclarations: CssDeclarationCollection, spannedColDeclarations: list[CssDeclarationCollection], appliedBorders: CssBoxBorders, adjustPaddings: bool, isBorderCollapsed: bool, isCellEmpty: bool) -> None:
    # WORDSNET-23850 If borders are collapsed then we add half-width of a border to the left and
    # the right paddings only to mimic MS Word's behavior.
    if adjustPaddings and isBorderCollapsed:
        setup_paddings(cellDeclarations, appliedBorders, cellFormat)

    preferred_width = get_prefered_cell_width(
        cellDeclarations,
        colDeclarations,
        spannedColDeclarations,
        isCellEmpty)
    if preferred_width is None:
        return
    if preferred_width.type_ == PreferredWidthType.Percent:
        cellFormat.preferred_width = preferred_width
        return

    cell_width = preferred_width.value

    if adjustPaddings:
        # WORDSNET-9414 Left and right paddings and borders don't affect cell width in MS Word but they
        # increase total cell width in HTML. Here we adjust the HTML cell width accordingly.

        padding_left = get_length(cellDeclarations["padding-left"])
        cell_width += padding_left
        cell_width += get_border_width(cellFormat.borders.left, appliedBorders.left) / 2

        padding_right = get_length(cellDeclarations["padding-right"])
        cell_width += padding_right
        cell_width += get_border_width(cellFormat.borders.right, appliedBorders.right) / 2

    if cell_width > 0:
        # WORDSNET-9872 We should limit cell's width to max allowed value.
        cell_width = min(cell_width, __max_cell_width)

        cellFormat.preferred_width = PreferredWidth.from_points_safe(cell_width)


def to_table(declarations: CssDeclarationCollection, table: Table, appliedLeftBorder: CssBorder, appliedRightBorder: CssBorder) -> None:
    width_declaration = declarations["width"]
    if width_declaration is None:
        return

    preferred_width = get_preferred_width(width_declaration.value)
    if preferred_width is None:
        return

    if preferred_width.is_fixed and preferred_width.is_positive:
        # WORDSNET-20289 HTML table width is based on preffered table width and HTML border width.
        width = preferred_width.value
        # WORDSNET-21609 Table direction should be taken into account while getting borders.
        is_rtl = table.first_row.table_pr.final_pr.bidi
        left_border = (table.first_row.first_cell.cell_format.borders.right
                       if is_rtl
                       else table.first_row.first_cell.cell_format.borders.left)
        right_border = (table.first_row.last_cell.cell_format.borders.left
                        if is_rtl
                        else table.first_row.last_cell.cell_format.borders.right)
        width -= get_border_width(left_border, appliedLeftBorder) / 2
        width -= get_border_width(right_border, appliedRightBorder) / 2

        # WORDSNET-9872 We should limit table's width to max allowed value.
        width = mathutil.fit_to_range(width, 0.0, __max_table_width)
        preferred_width = PreferredWidth.from_points_safe(width)

    table.preferred_width = preferred_width