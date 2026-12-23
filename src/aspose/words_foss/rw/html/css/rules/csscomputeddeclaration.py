from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellformat import CellFormat
    from aspose.words_foss.rw.html.css.properties.csspropertydef import CssPropertyDef
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue


class CssComputedDeclaration(CssDeclaration):
    def __init__(self, propertyDef: CssPropertyDef, value: CssPropertyValue, important: bool, originalSpecifiedValue: CssPropertyValue) -> None:
        super().__init__(value, important)
        self.__property_def: CssPropertyDef = propertyDef
        self.__original_specified_value: CssPropertyValue = originalSpecifiedValue

    @property
    def original_specified_value(self) -> CssPropertyValue:
        return self.__original_specified_value

    @property
    def property_(self) -> str:
        return self.__property_def.name

    def to_cell_format(self, cellFormat: CellFormat) -> None:
        self.__property_def.to_cell_format(self.value, cellFormat)

    def to_document(self, document: Document) -> None:
        self.__property_def.to_document(self.value, document)

    def to_horizontal_rule(self, horizontalRuleShape: 'Shape') -> None:
        self.__property_def.to_horizontal_rule(self.value, horizontalRuleShape)

    def to_row(self, row: Row) -> None:
        self.__property_def.to_row(self.value, row)

    def to_shape(self, shape: 'Shape') -> None:
        self.__property_def.to_shape(self.value, shape)

    def to_table(self, table: Table) -> None:
        self.__property_def.to_table(self.value, table)