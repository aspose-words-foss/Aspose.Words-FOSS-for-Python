from __future__ import annotations
from typing import overload

from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.borders.shading import Shading
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import officecolor
    from aspose.words_foss.model.formatting import tableattr
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.styles.conditionalstyle import ConditionalStyle
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.styles.tablestyle import TableStyle
    from aspose.words_foss.model.themes.theme import Theme
else:
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    officecolor = _lazy_import(globals(), 'officecolor', 'aspose.words_foss.model.text', 'officecolor')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    CellPr = _lazy_import(globals(), 'CellPr', 'aspose.words_foss.model.tables.cellpr', 'CellPr')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')
    TableStyle = _lazy_import(globals(), 'TableStyle', 'aspose.words_foss.model.styles.tablestyle', 'TableStyle')


@overload
def apply_theme(conditionalStyles: list[ConditionalStyle], theme: Theme, /) -> None: ...

@overload
def apply_theme(styleParaPr: ParaPr, theme: Theme, /) -> None: ...

def apply_theme(conditionalStyles: list[ConditionalStyle] | ParaPr, theme: Theme, /) -> None:
    if isinstance(conditionalStyles, ParaPr):
        for border_key in ParaPr.PossibleBorderKeys:
            update_border_color_from_theme(conditionalStyles[border_key.value], theme)
        return
    for conditional_style in conditionalStyles:
        if (conditional_style is not None
                and conditional_style.has_cell_formatting
                and conditional_style.cell_pr.shading is not None):
            update_shading_color_from_theme(conditional_style.cell_pr.shading, theme)


def max_component_delta(color1: DrColor, color2: DrColor) -> int:
    max_r = abs(color1.r - color2.r)
    max_g = abs(color1.g - color2.g)
    max_b = abs(color1.b - color2.b)
    return max(max(max_r, max_g), max_b)


@overload
def update(doc: 'Document', /) -> None: ...

@overload
def update(style: Style, theme: Theme, /) -> None: ...

@overload
def update(styles: 'StyleCollection', theme: Theme, /) -> None: ...

@overload
def update(row: Row, /) -> None: ...

@overload
def update(cell: Cell, /) -> None: ...

@overload
def update(runPr: RunPr, theme: Theme, /) -> None: ...

def update(doc: 'Document | Style | StyleCollection | Row | Cell | RunPr', theme: Theme = ..., /) -> None:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.styles.stylecollection import StyleCollection

    if isinstance(doc, Document):
        update(doc.styles, doc.get_theme_internal())
    elif isinstance(doc, Style):
        table_style = doc if isinstance(doc, TableStyle) else None
        if table_style is not None:
            apply_theme(table_style.conditional_styles.defined_styles, theme)
        apply_theme(doc.para_pr, theme)
    elif isinstance(doc, StyleCollection):
        if theme is None:
            return
        for style in doc:
            update(style, theme)
    elif isinstance(doc, Row):
        doc_theme = doc.document.get_theme_internal()
        if doc_theme is None:
            return
        table_pr = doc.table_pr
        if table_pr.contains(tableattr.Shading):
            update_shading_color_from_theme(table_pr.shading, doc_theme)
        for border_key in TablePr.PossibleBorderKeys.values:
            update_border_color_from_theme(table_pr[border_key], doc_theme)
    elif isinstance(doc, Cell):
        doc_theme = doc.document.get_theme_internal()
        if doc_theme is None:
            return
        cell_pr = doc.cell_pr
        if cell_pr.contains(cellattr.Shading):
            update_shading_color_from_theme(cell_pr.shading, doc_theme)
        for border_key in CellPr.AllBorderKeys:
            update_border_color_from_theme(cell_pr[border_key], doc_theme)
    elif isinstance(doc, RunPr):
        # ThemeColor should be specified.
        theme_color = doc[fontattr.ThemeColor]
        if theme_color is None:
            return
        new_color = officecolor.resolve(
            theme_color,
            doc[fontattr.ThemeTint],
            doc[fontattr.ThemeShade],
            theme,
        )
        # Don't want to update colors too often so let some threshold.
        # WORDSNET-16424 Do not update color when resolved color is empty.
        if (new_color is not None
                and not new_color.is_empty
                and max_component_delta(doc.color, new_color) > 3):
            doc.color = new_color


def update_border_color_from_theme(border: Border, docTheme: Theme) -> None:
    if docTheme is None or border is None:
        return
    final_theme_color = officecolor.resolve(
        border.theme_color_internal,
        border.theme_tint,
        border.theme_shade,
        docTheme,
    )
    if final_theme_color is not None:
        border.color_internal = final_theme_color


def update_shading_color_from_theme(shading: Shading, docTheme: Theme) -> None:
    # Apply background theme color and shading.
    final_theme_color = officecolor.resolve(
        shading.theme_fill,
        shading.theme_fill_tint,
        shading.theme_fill_shade,
        docTheme,
    )
    if final_theme_color is not None:
        shading.background_pattern_color_internal = final_theme_color

    # Apply foreground theme color and shading.
    final_theme_color = officecolor.resolve(
        shading.theme_color,
        shading.theme_tint,
        shading.theme_shade,
        docTheme,
    )
    if final_theme_color is not None:
        shading.foreground_pattern_color_internal = final_theme_color