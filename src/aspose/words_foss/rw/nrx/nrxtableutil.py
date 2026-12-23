from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.tables.tablestyleoptions import TableStyleOptions
    from aspose.words_foss.model.formatting import tableattr
else:
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')
    TableStyleOptions = _lazy_import(globals(), 'TableStyleOptions', 'aspose.words_foss.model.tables.tablestyleoptions', 'TableStyleOptions')


def has_attr_in_table_styles(doc: DocumentBase, tablePr: TablePr, key: int) -> bool:
    style = doc.styles.get_by_istd(tablePr.istd, False)
    while style is not None:
        if style.row_pr.contains_key(key):
            return True

        if style.table_pr.contains_key(key):
            return True

        style = style.get_base_style()
    return False


def nrx_to_table_style_options(value: int) -> TableStyleOptions:
    return TablePr.invert_table_bands(TableStyleOptions(value))


def set_position_attribute(tablePr: TablePr, key: int, xmlValue: int) -> None:

    # Do not write 0 values from oxml to the model. MS Word disregards them and removes them on re-saving.
    if xmlValue != 0:
        # Write the decremented value.
        xmlValue = ((xmlValue - 1 + 2**31) & 0xFFFFFFFF) - 2**31
        tablePr[key] = xmlValue


def table_style_options_to_nrx(options: TableStyleOptions) -> int:
    return int(TablePr.invert_table_bands(options))