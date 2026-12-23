from __future__ import annotations
from aspose.words_foss.model.document import convertutil
from aspose.foundation.base import convertutilcore
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.tables.table import Table
from aspose.words_foss.model.validation.tablevalidator_partial_part_1 import TableValidator_partial_part_1
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import tableattr
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.validation.documentvalidatoractions import DocumentValidatorActions
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    DocumentValidatorActions = _lazy_import(globals(), 'DocumentValidatorActions', 'aspose.words_foss.model.validation.documentvalidatoractions', 'DocumentValidatorActions')


class TableValidator(TableValidator_partial_part_1):
    __max_allowed_extent: int = convertutilcore.point_to_twip(convertutil.millimeter_to_point(1.0))

    def __init__(self, saveActions: DocumentValidatorActions, saveInfo: SaveInfo) -> None:
        self.__updated_tables: HashSetGeneric[Table] = HashSetGeneric()
        self.__html_block_rows: HashSetGeneric[Row] = HashSetGeneric()
        self.__is_normalize_horizontal_merge: bool = (saveActions & DocumentValidatorActions.NormalizeHorizontalMerge) != 0
        self.__explicit_auto_preferred_width: bool = (saveActions & DocumentValidatorActions.ExplicitAutoPreferredWidth) != 0
        self.__word_table_limits: bool = (saveActions & DocumentValidatorActions.WordTableLimits) != 0
        self.__save_info: SaveInfo = saveInfo

    @staticmethod
    def remove_disregarded_properties(tablePr: TablePr) -> None:
        # Remove tblpXSpec attribute if its value is Left.
        if tablePr.horizontal_alignment == HorizontalAlignment.Left:
            tablePr.remove(tableattr.HorizontalAlignment)
        # Page alignment works with the layout logic; MS Word removes Left alignment on re-saving,
        # so the model is left as is here.

        if not tablePr.is_floating:
            # Remove relative vertical position Page if other floating-position-related properties are default.
            tablePr.remove(tableattr.RelativeVerticalPosition)

            # Remove FrameDistanceFrom* attributes if the table is not floating.
            tablePr.remove(tableattr.FrameDistanceFromLeft)
            tablePr.remove(tableattr.FrameDistanceFromTop)
            tablePr.remove(tableattr.FrameDistanceFromRight)
            tablePr.remove(tableattr.FrameDistanceFromBottom)

    def revert(self) -> None:
        if self.__html_block_rows.count == 0:
            return

        for row in self.__html_block_rows:
            row.document.html_block_collection.remove_formatting(row.table_pr)

    @staticmethod
    def validate_table_pr(table: Table) -> None:
        if table.first_row is None:
            return

        # Conflicting table x/y and alignment attributes are resolved by removing tblpX, tblpY.
        table_pr = table.first_row.table_pr
        ha = table_pr.horizontal_alignment
        is_horizontal_alignment_specified = (ha != HorizontalAlignment.None_)
        if is_horizontal_alignment_specified:
            table.remove_attr_from_all_rows(tableattr.FrameLeft)

        va = table_pr.vertical_alignment
        is_vertical_alignment_specified = (va != VerticalAlignment.None_) and (va != VerticalAlignment.Inline)
        if is_vertical_alignment_specified:
            table.remove_attr_from_all_rows(tableattr.FrameTop)

        # No model changes are needed for an invalid combination of paragraph-relative vertical position
        # and vertical alignment; the layout code handles it.