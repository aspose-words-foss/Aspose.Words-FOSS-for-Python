from __future__ import annotations
from aspose.words_foss.model.tables.tableformattingexpander_partial_part_1 import TableFormattingExpander_partial_part_1
from aspose.words_foss.model.tables.tableformattingexpander_partial_part_2 import TableFormattingExpander_partial_part_2
from aspose.foundation.base import enumutilpal
from aspose.words_foss.model.formatting import cellattr
from aspose.words_foss.model.formatting import tableattr
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.tables.table import Table
from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.styles.conditionalstyle import ConditionalStyle
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.themes.theme import Theme
    from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')


def _divide_truncating(dividend: int, divisor: int) -> int:
    quotient = abs(dividend) // abs(divisor)
    if (dividend < 0) != (divisor < 0):
        return -quotient
    return quotient


class TableFormattingExpander(TableFormattingExpander_partial_part_1, TableFormattingExpander_partial_part_2, DocumentVisitor):
    __auto_fit_grid_calculated_cell_attrs: list[int] = [
        cellattr.Sys_CellSpan,
        cellattr.Width,
    ]
    __auto_fit_grid_calculated_row_attrs: list[int] = [
        tableattr.Sys_GridBefore,
        tableattr.WidthBefore,
        tableattr.Sys_GridAfter,
        tableattr.WidthAfter,
    ]
    __table_style_override_type_count: int = enumutilpal.get_effective_array_length(
        type(TableStyleOverrideType.OddRowBanding), 14
    )

    def __init__(self) -> None:
        super().__init__()
        from aspose.words_foss.model.tables.cnfexpanderrowpr import CnfExpanderRowPr
        from aspose.words_foss.model.tables.cnfexpandercellpr import CnfExpanderCellPr
        from aspose.words_foss.model.tables.cnfexpanderparapr import CnfExpanderParaPr
        from aspose.words_foss.model.tables.cnfexpanderrunpr import CnfExpanderRunPr
        self.__table: Table = None
        self.__theme: Theme = None
        self.__style_table_pr: TablePr = None
        self.__style_row_pr: TablePr = None
        self.__style_cell_pr: CellPr = None
        self.__style_para_pr: ParaPr = None
        self.__style_run_pr: RunPr = None
        self.__conditional_styles: list[ConditionalStyle] = None
        self.__row_band_size: int = 0
        self.__col_band_size: int = 0
        self.__is_apply_first_row: bool = False
        self.__is_apply_last_row: bool = False
        self.__is_apply_first_col: bool = False
        self.__is_apply_last_col: bool = False
        self.__is_apply_row_band: bool = False
        self.__is_apply_col_band: bool = False
        self.__is_heading_row: bool = False
        self.__is_apply_nw: bool = False
        self.__is_apply_ne: bool = False
        self.__is_apply_sw: bool = False
        self.__is_apply_se: bool = False
        self.__row_index: int = 0
        self.__is_first_row: bool = False
        self.__is_last_row: bool = False
        self.__is_first_row_in_band: bool = False
        self.__is_last_row_in_band: bool = False
        self.__cell_index: int = 0
        self.__is_first_col: bool = False
        self.__is_last_col: bool = False
        self.__is_first_col_in_band: bool = False
        self.__is_last_col_in_band: bool = False
        self.__heading_row_count: int = 1
        self.__is_body_row_occurred: bool = False
        self.__is_in_toc_field: bool = False
        self.__row_pr_expander: 'CnfExpanderRowPr' = CnfExpanderRowPr()
        self.__cell_pr_expander: 'CnfExpanderCellPr' = CnfExpanderCellPr()
        self.__para_pr_expander: 'CnfExpanderParaPr' = CnfExpanderParaPr()
        self.__run_pr_expander: 'CnfExpanderRunPr' = CnfExpanderRunPr()
        self.__affected_nodes: list[Node] = []

    @property
    def col_band_now(self) -> TableStyleOverrideType:
        is_odd = mathutil.is_odd(_divide_truncating(self.data_col_index, self.__col_band_size))
        if is_odd:
            return TableStyleOverrideType.EvenColumnBanding
        return TableStyleOverrideType.OddColumnBanding

    @property
    def col_band_size(self) -> int:
        return self.__col_band_size

    @property
    def data_col_index(self) -> int:
        if self.__is_apply_first_col:
            return self.__cell_index - 1
        return self.__cell_index

    @property
    def data_row_index(self) -> int:
        # MS Word starts applying Odd/Even Banded Rows styles to rows located after header rows.
        # WORDSNET-20751, 21796. MS Word excludes rows marked as repeated on every new page (mIsHeadingRow) from banding
        # regardless of whether the First Row conditional style is enabled or not. Do the same.
        if self.__is_apply_first_row or self.__is_heading_row:
            return self.__row_index - self.__heading_row_count
        return self.__row_index

    def expand(self, table: Table) -> None:
        self.__table = table
        self.__theme = self.__table.document.get_theme_internal()
        table.accept(self)

    @property
    def is_col_band_now(self) -> bool:
        return self.__is_apply_col_band and not self.is_first_col_now and not self.is_last_col_now

    @property
    def is_first_col(self) -> bool:
        return self.__is_first_col

    @property
    def is_first_col_in_band(self) -> bool:
        return self.__is_first_col_in_band

    @property
    def is_first_col_now(self) -> bool:
        return self.__is_apply_first_col and self.__is_first_col

    @property
    def is_first_row(self) -> bool:
        return self.__is_first_row

    @property
    def is_first_row_in_band(self) -> bool:
        return self.__is_first_row_in_band

    @property
    def is_first_row_now(self) -> bool:
        return self.__is_apply_first_row and self.__is_first_row

    @property
    def is_last_col(self) -> bool:
        return self.__is_last_col

    @property
    def is_last_col_in_band(self) -> bool:
        return self.__is_last_col_in_band

    @property
    def is_last_col_now(self) -> bool:
        return self.__is_apply_last_col and self.__is_last_col

    @property
    def is_last_row(self) -> bool:
        return self.__is_last_row

    @property
    def is_last_row_in_band(self) -> bool:
        return self.__is_last_row_in_band

    @property
    def is_last_row_now(self) -> bool:
        return self.__is_apply_last_row and self.__is_last_row

    @property
    def is_ne_cell_now(self) -> bool:
        return self.__is_apply_ne and self.is_first_row and self.is_last_col

    @property
    def is_nw_cell_now(self) -> bool:
        return self.__is_apply_nw and self.is_first_row and self.is_first_col

    @property
    def is_row_band_now(self) -> bool:
        return self.__is_apply_row_band and not self.is_first_row_now and not self.is_last_row_now

    @property
    def is_se_cell_now(self) -> bool:
        return self.__is_apply_se and self.is_last_row and self.is_last_col

    @property
    def is_sw_cell_now(self) -> bool:
        return self.__is_apply_sw and self.is_last_row and self.is_first_col

    @staticmethod
    def override_inherited_cell_border(tableBorder: object, cellPr: CellPr, cellKey: int) -> None:
        if tableBorder is None:
            return

        # It looks that MS Word only overrides existing cell borders.
        cell_border = cellPr[cellKey]
        if cell_border is None:
            return

        cellPr[cellKey] = tableBorder.clone()

    @staticmethod
    def restore_direct_auto_fit_calculated_attrs(modelAttrs: WordAttrCollection, savedAttrs: list[object], savedAttrKeys: list[int]) -> None:

        for i in range(len(savedAttrKeys)):
            attr_key = savedAttrKeys[i]
            attr_value = savedAttrs[i]
            if attr_value is None:
                modelAttrs.remove(attr_key)
            else:
                modelAttrs.set_attr(attr_key, attr_value)

    @property
    def row_band_now(self) -> TableStyleOverrideType:
        is_odd = mathutil.is_odd(_divide_truncating(self.data_row_index, self.__row_band_size))
        if is_odd:
            return TableStyleOverrideType.EvenRowBanding
        return TableStyleOverrideType.OddRowBanding

    @property
    def row_band_size(self) -> int:
        return self.__row_band_size

    def save_direct_auto_fit_calculated_attrs(self, cellPr: WordAttrCollection, attrKeys: list[int]) -> list[object]:
        saved_attrs: list[object] = [None] * len(attrKeys)

        for i in range(len(attrKeys)):
            saved_attrs[i] = cellPr.get_direct_attr(attrKeys[i])

        return saved_attrs

    @property
    def theme(self) -> Theme:
        return self.__theme