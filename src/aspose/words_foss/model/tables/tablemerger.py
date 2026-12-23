from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.tables.table import Table
from aspose.words_foss.model.tables.tablemerger_partial_part_1 import TableMerger_partial_part_1
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.formatting import tableattr
else:
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')


class TableMerger(TableMerger_partial_part_1):
    __attributes_ignored: list[int] = [
    4020, 4040, 4050, 4060, 4070, 4080, 4090, 4100, 4120, 4230, 4250, 4260, 4320, 4360, 4400, 5105,
    5106, 5107,
]
    __attributes_ignored_new: list[int] = [4005, 4010, 4140, 4251, 4261, 4330, 4340, 5104]
    __attributes_ignored_combined: list[int]

    def __init__(self) -> None:
        super().__init__()
        self.__adjacent_table_lists: list[list[Table]] = []
        self.__is_table_normal_missing_on_loading: bool = False
        self.__write_width_before_table_x: bool = False

    @classmethod
    def _static_init(cls) -> None:
        # Sort the attributes array, to be on the safe side if someone changes the numbers.
        cls.__attributes_ignored.sort()

        # Merge old and new attributes to use with the new logic.
        cls.__attributes_ignored_combined = (
            cls.__attributes_ignored + cls.__attributes_ignored_new
        )
        cls.__attributes_ignored_combined.sort()

    @staticmethod
    def is_next_table_merge_needed(table: Table, combineGrids: bool) -> bool:
        # Merging tables when one or both of them are in SDTs is not implemented.
        # MS Word itself does not handle the case very well.
        # TestTableMergeSdt demonstrates different cases when an error occurs in MS Word during saving
        # if editing the document results in adjacent tables wrapped in SDT.

        # So the code below just checks siblings, it does not ascend/descend SDTs.
        next_node = table.next_non_annotation_sibling
        is_next_sibling_table = (next_node is not None) and (
            next_node.node_type == NodeType.Table
        )
        is_next_table_merge_needed = is_next_sibling_table and (
            TableMerger.is_table_merge_needed(table, next_node, combineGrids)
        )

        return is_next_table_merge_needed

    @staticmethod
    def is_table_merge_needed(table1: Table, table2: Table, combineGrids: bool) -> bool:
        # WORDSNET-10543 If at least one of the tables has no cells, then we do not compare their formatting at all.
        if not table1.has_cells or not table2.has_cells:
            return False

        TableMerger.validate_table_style(table1)
        TableMerger.validate_table_style(table2)

        row1 = table1.first_row
        row2 = table2.first_row

        # TestJira6025HideMarkCustomer shows that different styles prevent merging.
        # One exception is missing style vs default style. Compare resolved Istds.
        if row1.table_pr.istd != row2.table_pr.istd:
            return False

        both_grids_applied = (
            table1.is_calculated_grid_applied and table2.is_calculated_grid_applied
        )
        ignored_attributes = (
            TableMerger.__attributes_ignored_combined
            if both_grids_applied or combineGrids
            else TableMerger.__attributes_ignored
        )
        # Compare table formatting excluding row exclusive attributes.
        if not row1.table_pr.equals(row2.table_pr, ignored_attributes):
            return False

        # Finally do deep comparison including inner paragraphs.
        if not row1.is_same_row_floating_positioning(row2):
            return False

        return True

    @property
    def is_table_normal_missing_on_loading(self) -> bool:
        return self.__is_table_normal_missing_on_loading

    @is_table_normal_missing_on_loading.setter
    def is_table_normal_missing_on_loading(self, value: bool) -> None:
        self.__is_table_normal_missing_on_loading = value

    def set_is_table_normal_missing_on_loading(self, table: Table) -> None:
        # If already set, do not reset.
        if self.is_table_normal_missing_on_loading:
            return

        if table.document is None or table.document.styles is None:
            return

        self.is_table_normal_missing_on_loading = (
            table.document.styles.get_by_sti(StyleIdentifier.TableNormal, False) is None
        )

    @staticmethod
    def validate_table_style(table: Table) -> None:
        table_pr = table.first_row.table_pr

        if table_pr.contains(tableattr.Istd):
            table_style = table.document.styles.get_by_istd(table_pr.istd, False)
            if table_style is not None and table_style.type_ != StyleType.Table:
                table_pr.set_attr(tableattr.Istd, styleindex.TableNormal)

    @property
    def write_width_before_table_x(self) -> bool:
        return self.__write_width_before_table_x

    @write_width_before_table_x.setter
    def write_width_before_table_x(self, value: bool) -> None:
        self.__write_width_before_table_x = value


TableMerger._static_init()