from __future__ import annotations
import sys


from aspose.words_foss.model.tables import table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.tables import cellmerge
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import cssboxborders
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders import CssBoxBorders
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.reader.htmlcell import HtmlCell
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.reader.htmlrowgroup import HtmlRowGroup
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    cellmerge = _lazy_import(globals(), 'cellmerge', 'aspose.words_foss.model.tables', 'cellmerge')
    cssboxborders = _lazy_import(globals(), 'cssboxborders', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'cssboxborders')


class HtmlRow:
    def __init__(self, node: HtmlElementNode, rowDeclarations: CssDeclarationCollection, rowGroup: HtmlRowGroup) -> None:

        self.__node: HtmlElementNode = node
        self.__row_group: HtmlRowGroup = rowGroup

        self.__css_borders: CssBoxBorders = cssboxborders.CssBoxBorders.create_borders(rowDeclarations, False)
        self.__max_cell_height_in_row: float = -sys.float_info.max
        self.__declarations: CssDeclarationCollection = rowDeclarations
        self.__cells: list[HtmlCell] = []

    def add(self, cell: HtmlCell) -> None:
        self.__cells.append(cell)

    @property
    def cell_count(self) -> int:
        return len(self.__cells)

    @property
    def css_borders(self) -> CssBoxBorders:
        return self.__css_borders

    @property
    def declarations(self) -> CssDeclarationCollection:
        return self.__declarations

    def get_column_count_without_trailing_empty_extra_cells(self) -> int:
        trailing_empty_cell_count = 0
        i = len(self.__cells) - 1
        while i >= 0 and self.is_empty(self.__cells[i]):
            trailing_empty_cell_count += 1
            i -= 1

        return len(self.__cells) - trailing_empty_cell_count

    @staticmethod
    def is_empty(cell: HtmlCell) -> bool:
        # Vertically merged cells are also treated as non-empty and are not affected by the fix applied in WORDSNET-20250
        # We've added this restriction in order to preserve behavior that had been covered by tests.
        return (cell is None) or (
            (cell.node is None) and (cell.vertical_merge == cellmerge.CellMerge.None_)
        )

    @property
    def max_cell_height_in_row(self) -> float:
        return self.__max_cell_height_in_row

    @max_cell_height_in_row.setter
    def max_cell_height_in_row(self, value: float) -> None:
        self.__max_cell_height_in_row = value

    @property
    def model_cell_count(self) -> int:
        return min(self.cell_count, table.Table.MaxColumns)

    @property
    def node(self) -> HtmlElementNode:
        return self.__node

    def remove_last_cell(self) -> None:
        index = len(self.__cells) - 1
        if index >= 0:
            self.__cells.pop(index)

    @property
    def row_group(self) -> HtmlRowGroup:
        return self.__row_group

    def __getitem__(self, index: int) -> HtmlCell:
        if not 0 <= index < len(self.__cells):
            raise ArgumentOutOfRangeException()
        return self.__cells[index]

    def __setitem__(self, index: int, value: HtmlCell) -> None:
        if not 0 <= index < len(self.__cells):
            raise ArgumentOutOfRangeException()
        self.__cells[index] = value