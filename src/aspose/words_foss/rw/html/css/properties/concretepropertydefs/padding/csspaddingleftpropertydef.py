from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingindividualpropertydefbase import CssPaddingIndividualPropertyDefBase
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellformat import CellFormat
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue


class CssPaddingLeftPropertyDef(CssPaddingIndividualPropertyDefBase):

    def __init__(self) -> None:
        super().__init__("padding-left")

    def to_cell_format(self, propertyValue: CssPropertyValue, cellFormat: CellFormat) -> None:

        css_value = propertyValue.first_value
        ok, padding = CssPaddingIndividualPropertyDefBase.convert_value_to_padding(css_value)
        if ok:
            cellFormat.left_padding = padding

    def to_table(self, propertyValue: CssPropertyValue, table: Table) -> None:

        css_value = propertyValue.first_value
        ok, padding = CssPaddingIndividualPropertyDefBase.convert_value_to_padding(css_value)
        if ok:
            table.left_padding = padding