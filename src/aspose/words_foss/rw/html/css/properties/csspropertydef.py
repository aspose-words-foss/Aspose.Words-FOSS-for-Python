from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
else:
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellformat import CellFormat
    from aspose.words_foss.rw.html.css.properties.csscascadecontext import CssCascadeContext
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.tables.row import Row
    from aspose.words_foss.model.tables.table import Table


class CssPropertyDef:
    def __init__(self, name: str, inherited: bool) -> None:
        self.__name = name
        self.__inherited = inherited

    @overload
    def create_declarations(self, cssValue: CssValue, important: bool, isInQuirksMode: bool, /) -> CssDeclarationCollection: ...
    @overload
    def create_declarations(self, cssValues: CssValueList, important: bool, isInQuirksMode: bool, /) -> CssDeclarationCollection: ...
    def create_declarations(self, cssValue: CssValue | CssValueList, important: bool, isInQuirksMode: bool, /) -> CssDeclarationCollection:
        if isinstance(cssValue, CssValueList):
            raise NotImplementedError
        return self.create_declarations(CssValueList(cssValue), important, isInQuirksMode)

    @property
    def inherited(self) -> bool:
        return self.__inherited

    @property
    def initial_value(self) -> CssPropertyValue:
        return None

    @property
    def name(self) -> str:
        return self.__name

    def to_cell_format(self, propertyValue: CssPropertyValue, cellFormat: CellFormat) -> None:
        pass

    def to_computed_value(self, specifiedValue: CssPropertyValue, cssContext: CssCascadeContext) -> CssPropertyValue:
        # If we don't know how this property computes its value, leave it unchanged.
        return specifiedValue

    def to_document(self, propertyValue: CssPropertyValue, document: Document) -> None:
        pass

    def to_horizontal_rule(self, propertyValue: CssPropertyValue, horizontalRuleShape: "Shape") -> None:
        pass

    def to_row(self, propertyValue: CssPropertyValue, row: Row) -> None:
        pass

    def to_shape(self, propertyValue: CssPropertyValue, shape: "Shape") -> None:
        pass

    def to_table(self, propertyValue: CssPropertyValue, table: Table) -> None:
        pass