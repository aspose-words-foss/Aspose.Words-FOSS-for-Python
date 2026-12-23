from __future__ import annotations
from aspose.words_foss.model.styles.tablestyle_partial_part_1 import TableStyle_partial_part_1
from aspose.words_foss.model.styles.tablestyle_partial_part_2 import TableStyle_partial_part_2

from aspose.words_foss.model.formatting.iborderattrsource import IBorderAttrSource
from aspose.words_foss.model.formatting.icellattrsource import ICellAttrSource
from aspose.words_foss.model.formatting.irowattrsource import IRowAttrSource
from aspose.words_foss.model.formatting.ishadingattrsource import IShadingAttrSource
from aspose.words_foss.model.styles.style import Style
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.borders.bordercollection import BorderCollection
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.styles.conditionalstylecollection import ConditionalStyleCollection
    from dotnet.collections import SortedList
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    BorderCollection = _lazy_import(globals(), 'BorderCollection', 'aspose.words_foss.model.borders.bordercollection', 'BorderCollection')
    CellPr = _lazy_import(globals(), 'CellPr', 'aspose.words_foss.model.tables.cellpr', 'CellPr')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')


class TableStyle(TableStyle_partial_part_1, TableStyle_partial_part_2, Style, ICellAttrSource, IRowAttrSource, IBorderAttrSource, IShadingAttrSource):
    __fetch_order: list[TableStyleOverrideType] = [
        TableStyleOverrideType.BottomRightCell,
        TableStyleOverrideType.BottomLeftCell,
        TableStyleOverrideType.TopRightCell,
        TableStyleOverrideType.TopLeftCell,
        TableStyleOverrideType.LastRow,
        TableStyleOverrideType.FirstRow,
        TableStyleOverrideType.LastColumn,
        TableStyleOverrideType.FirstColumn,
        TableStyleOverrideType.OddRowBanding,
        TableStyleOverrideType.EvenRowBanding,
        TableStyleOverrideType.OddColumnBanding,
        TableStyleOverrideType.EvenColumnBanding,
    ]
    __fetch_order_desc: list[TableStyleOverrideType] = [
        TableStyleOverrideType.EvenColumnBanding,
        TableStyleOverrideType.OddColumnBanding,
        TableStyleOverrideType.EvenRowBanding,
        TableStyleOverrideType.OddRowBanding,
        TableStyleOverrideType.FirstColumn,
        TableStyleOverrideType.LastColumn,
        TableStyleOverrideType.FirstRow,
        TableStyleOverrideType.LastRow,
        TableStyleOverrideType.TopLeftCell,
        TableStyleOverrideType.TopRightCell,
        TableStyleOverrideType.BottomLeftCell,
        TableStyleOverrideType.BottomRightCell,
    ]

    def __init__(self) -> None:
        super().__init__(StyleType.Table)
        self.__table_pr: TablePr = TablePr()
        self.__row_pr: TablePr = TablePr()
        self.__cell_pr: CellPr = CellPr()
        self.__borders: BorderCollection = None
        self.__conditional_styles: ConditionalStyleCollection = None

    @property
    def borders(self) -> BorderCollection:
        if self.__borders is None:
            self.__borders = BorderCollection(self)
        return self.__borders

    def clear_cell_attrs(self) -> None:
        self.__cell_pr.clear()

    def clear_row_attrs(self) -> None:
        # WORDSNET-12776
        # Added clearing both objects, because we get values from them.
        self.__row_pr.clear()
        self.__table_pr.clear()

    def get_direct_cell_attr(self, key: int) -> object:
        # AM. Word ignores borders defined in table style CellPr
        if key in CellPr.PossibleBorderKeys.values:
            return None

        return self.__cell_pr[key]

    @property
    def possible_border_keys(self) -> SortedList[BorderType, int]:
        return TablePr.PossibleBorderKeys

    def reset_to_default_attrs(self) -> None:
        # WORDSNET-12776
        # Added clearing both objects, because we get values from them.
        self.__row_pr.clear()
        self.__table_pr.clear()

    def set_border_attr(self, key: int, value: object) -> None:
        self.__table_pr.set_attr(key, value)

    def set_cell_attr(self, key: int, value: object) -> None:
        self.__cell_pr.set_attr(key, value)

    def set_row_attr(self, key: int, value: object) -> None:
        self.__table_pr[key] = value

    @property
    def table_pr(self) -> TablePr:
        return self.__table_pr

    @table_pr.setter
    def table_pr(self, value: TablePr) -> None:
        self.__table_pr = value