from __future__ import annotations
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import csswidthstyleconverter
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssbackgroundcolor import CssBackgroundColor
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdirection import CssDirection
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.model.tables.tablealignment import TableAlignment
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    csswidthstyleconverter = _lazy_import(globals(), 'csswidthstyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'csswidthstyleconverter')
    CssBackgroundColor = _lazy_import(globals(), 'CssBackgroundColor', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssbackgroundcolor', 'CssBackgroundColor')
    CssDirection = _lazy_import(globals(), 'CssDirection', 'aspose.words_foss.rw.html.css.cssdirection', 'CssDirection')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    TableAlignment = _lazy_import(globals(), 'TableAlignment', 'aspose.words_foss.model.tables.tablealignment', 'TableAlignment')


def apply_alignment(table: Table, styleTracker: CssStyleTracker) -> None:
    # In HTML, containers with right-to-left direction (for example, <div dir=rtl>) align their child tables
    # to the right edge of the page.
    if styleTracker.current_element_info.ParentBlockElement.BlockLevelDirection == CssDirection.Rtl:
        alignment = TableAlignment.Right
    else:
        alignment = TableAlignment.Left

    text_align_declaration = styleTracker.parent_text_align()

    if text_align_declaration is not None:
        if text_align_declaration.value.equals(CssValue.aw_left()):
            alignment = TableAlignment.Left
        elif text_align_declaration.value.equals(CssValue.aw_right()):
            alignment = TableAlignment.Right
        elif text_align_declaration.value.equals(CssValue.aw_center()):
            alignment = TableAlignment.Center

    alignment = html_to_word_table_alignment(alignment, table.bidi)
    if table.alignment != alignment:
        table.alignment = alignment


def apply_background_color(table: Table, backgroundColor: CssBackgroundColor) -> None:
    shading = Shading()
    backgroundColor.to_shading(shading)
    if shading.is_visible:
        # Word applies shading to every row and every cell.
        for row in table.rows:
            row.table_pr.shading = shading.clone()

            for cell in row.cells:
                # Preserve cell shading processed before.
                if not cell.cell_pr.contains(cellattr.Shading):
                    cell.cell_pr.shading = shading.clone()


def apply_border_spacing(table: Table, declarations: CssDeclarationCollection) -> None:
    border_spacing_length = declarations.get_length("border-spacing")
    cell_spacing = border_spacing_length if not mathutil.is_min_value(border_spacing_length) else 0.0

    border_collapse_declaration = declarations["border-collapse"]
    is_border_separate = (border_collapse_declaration is None) or \
        border_collapse_declaration.value.equals(CssValue.separate())

    # WORDSNET-1587 For HTML import, we should set cell spacing only if it is not zero, because
    # in MS Word when zero cell spacing is specified, the table appears differently
    # from the case where cell spacing is not specified at all. Looks like MS Word glitch.
    # WORDSNET-11389 We should set zero cell spacing when 'border-collapsed' value is 'separate'.
    if not mathutil.is_zero(cell_spacing) or is_border_separate:
        # Divide HTML cell spacing by two since in MS Word a half of cell spacing is stored.
        table.cell_spacing = cell_spacing / 2.0


def apply_margin(declarations: CssDeclarationCollection, table: Table) -> None:
    left_margin_is_auto = declarations.contains_identifier("margin-left", "auto")
    right_margin_is_auto = declarations.contains_identifier("margin-right", "auto")

    # If both left and right margins are not auto, we shouldn't change the table's alignment, because it is defined
    # by other attributes and properties.
    if not left_margin_is_auto and not right_margin_is_auto:
        return

    alignment = TableAlignment.Left
    if left_margin_is_auto:
        alignment = TableAlignment.Center if right_margin_is_auto else TableAlignment.Right
    table.alignment = html_to_word_table_alignment(alignment, table.bidi)


def html_to_word_table_alignment(alignment: TableAlignment, isRtlTable: bool) -> TableAlignment:
    result = alignment
    if isRtlTable:
        if alignment == TableAlignment.Left:
            result = TableAlignment.Right
        elif alignment == TableAlignment.Right:
            result = TableAlignment.Left
        # Other alignment values have no opposites.
    return result


def to_table(table: Table, topCaptionCount: int, bottomCaptionCount: int, appliedLeftBorder: CssBorder, appliedRightBorder: CssBorder, cssStyleTracker: CssStyleTracker) -> None:

    # Table direction affects table alignment so we apply direction before alignment.
    table.bidi = cssStyleTracker.is_block_rtl()

    # Apply the alignment declared by "align" attribute of the table's parent. This alignment can be overridden
    # by "align" attribute on the table itself, which is translated to table's CSS properties, so it is processed
    # before the CSS properties.
    apply_alignment(table, cssStyleTracker)
    apply_border_spacing(table, cssStyleTracker.element_declarations)

    apply_margin(cssStyleTracker.element_declarations, table)
    for declaration in cssStyleTracker.element_declarations:
        declaration.to_table(table)
    csswidthstyleconverter.to_table(
        cssStyleTracker.element_declarations,
        table,
        appliedLeftBorder,
        appliedRightBorder)

    apply_background_color(table, CssBackgroundColor(cssStyleTracker.background.get_paragraph_background_color()))