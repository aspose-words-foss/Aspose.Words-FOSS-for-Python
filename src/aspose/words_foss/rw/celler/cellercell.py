from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tables.cellpr import CellPr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    CellPr = _lazy_import(globals(), 'CellPr', 'aspose.words_foss.model.tables.cellpr', 'CellPr')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cell import Cell


class CellerCell:
    def __init__(self, cellPr: CellPr, cellNode: "Cell") -> None:
        self.__col_span = 1
        self.__row_span = 1
        self.__unmerged_row_span = 1
        self.__cell_pr = cellPr
        self.__cell_node = cellNode

    @property
    def cell_node(self) -> "Cell":
        return self.__cell_node

    @property
    def cell_pr(self) -> CellPr:
        return self.__cell_pr

    @property
    def col_span(self) -> int:
        return self.__col_span

    @col_span.setter
    def col_span(self, value: int) -> None:
        self.__col_span = value

    @staticmethod
    def create_horizontally_merged_cell(cellPr: CellPr, cellNode: "Cell") -> "CellerCell":
        cell = CellerCell.create_normal_cell(cellPr, cellNode)

        cell_pr_dest = cell.__cell_pr
        cell_pr_dest.horizontal_merge = CellMerge.Previous

        # Borders not cloned in the above constructor if they are in the inherited mode.
        # Another thing that looks like a hack and hard to explain why.
        cell_pr_dest.border_top = cellPr.border_top
        cell_pr_dest.border_left = cellPr.border_left
        cell_pr_dest.border_bottom = cellPr.border_bottom
        cell_pr_dest.border_right = cellPr.border_right
        cell_pr_dest.border_diagonal_down = cellPr.border_diagonal_down
        cell_pr_dest.border_diagonal_up = cellPr.border_diagonal_up

        return cell

    @staticmethod
    def create_normal_cell(cellPr: CellPr, cellNode: "Cell") -> "CellerCell":
        # TODO 2 I don't like this. Clone because we will resolve default borders and don't want to modify original document.
        return CellerCell(attrcollectionextension.clone(cellPr), cellNode)

    @staticmethod
    def create_pad_cell() -> "CellerCell":
        return CellerCell(CellPr(), None)

    @property
    def is_pad(self) -> bool:
        return self.__cell_node is None

    @property
    def row_span(self) -> int:
        return self.__row_span

    @row_span.setter
    def row_span(self, value: int) -> None:
        self.__row_span = value

    @property
    def unmerged_row_span(self) -> int:
        return self.__unmerged_row_span

    @unmerged_row_span.setter
    def unmerged_row_span(self, value: int) -> None:
        self.__unmerged_row_span = value