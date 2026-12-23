from __future__ import annotations
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.borders.shading import Shading
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    CellPr = _lazy_import(globals(), 'CellPr', 'aspose.words_foss.model.tables.cellpr', 'CellPr')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')


def reset_border_theme_attrs(border: Border) -> None:
    if border is not None:
        border.theme_shade = ""
        border.theme_tint = ""
        border.theme_color_internal = ""


def reset_cell_theme_attrs(cell: Cell) -> None:
    reset_shading_theme_attrs(cell.cell_pr.shading)

    for border_key in CellPr.AllBorderKeys:
        reset_border_theme_attrs(cell.cell_pr[border_key])


def reset_row_theme_attrs(row: Row) -> None:
    reset_shading_theme_attrs(row.table_pr.shading)

    for border_key in TablePr.PossibleBorderKeys.values:
        reset_border_theme_attrs(row.table_pr[border_key])


def reset_shading_theme_attrs(shading: Shading) -> None:
    if shading is not None:
        shading.theme_shade = ""
        shading.theme_tint = ""
        shading.theme_color = ""

        shading.theme_fill_shade = ""
        shading.theme_fill_tint = ""
        shading.theme_fill = ""