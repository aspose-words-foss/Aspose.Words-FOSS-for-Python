from __future__ import annotations

from typing import overload

from aspose.words_foss.model.tables.cell import Cell
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders import CssBoxBorders
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
else:
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')


class HtmlCell:
    @overload
    def __init__(self, node: HtmlElementNode, cssBorders: CssBoxBorders, /) -> None: ...
    @overload
    def __init__(self, cssBorders: CssBoxBorders, /) -> None: ...
    def __init__(self, node: HtmlElementNode | CssBoxBorders, cssBorders: CssBoxBorders = ..., /) -> None:
        self.__node: HtmlElementNode = None
        self.__css_borders: CssBoxBorders = None
        self.__horizontal_merge: CellMerge = CellMerge(0)
        self.__vertical_merge: CellMerge = CellMerge(0)
        self.__horizontal_merge_first_cell: HtmlCell = None
        self.__vertical_merge_first_cell: HtmlCell = None
        self.__col_span: int = 0
        self.__row_span: int = 0
        self.__model_cell: Cell = None
        self.__unrestricted_col_span: int = 0
        if cssBorders is ...:
            self.__css_borders = node
            self.__col_span = 1
            self.__row_span = 1
        else:
            self.__css_borders = cssBorders
            self.__col_span = 1
            self.__row_span = 1
            self.__node = node

    @property
    def col_span(self) -> int:
        return self.__col_span

    @col_span.setter
    def col_span(self, value: int) -> None:
        self.__col_span = value

    @property
    def css_borders(self) -> CssBoxBorders:
        return self.__css_borders

    @property
    def horizontal_merge(self) -> CellMerge:
        return self.__horizontal_merge

    @horizontal_merge.setter
    def horizontal_merge(self, value: CellMerge) -> None:
        self.__horizontal_merge = value

    @property
    def horizontal_merge_first_cell(self) -> HtmlCell:
        return self.__horizontal_merge_first_cell

    @horizontal_merge_first_cell.setter
    def horizontal_merge_first_cell(self, value: HtmlCell) -> None:
        self.__horizontal_merge_first_cell = value

    @property
    def model_cell(self) -> Cell:
        return self.__model_cell

    @model_cell.setter
    def model_cell(self, value: Cell) -> None:
        self.__model_cell = value

    @property
    def node(self) -> HtmlElementNode:
        return self.__node

    @property
    def row_span(self) -> int:
        return self.__row_span

    @row_span.setter
    def row_span(self, value: int) -> None:
        self.__row_span = value

    @property
    def unrestricted_col_span(self) -> int:
        return self.__unrestricted_col_span

    @unrestricted_col_span.setter
    def unrestricted_col_span(self, value: int) -> None:
        self.__unrestricted_col_span = value

    @property
    def vertical_merge(self) -> CellMerge:
        return self.__vertical_merge

    @vertical_merge.setter
    def vertical_merge(self, value: CellMerge) -> None:
        self.__vertical_merge = value

    @property
    def vertical_merge_first_cell(self) -> HtmlCell:
        return self.__vertical_merge_first_cell

    @vertical_merge_first_cell.setter
    def vertical_merge_first_cell(self, value: HtmlCell) -> None:
        self.__vertical_merge_first_cell = value