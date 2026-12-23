from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualpropertydef import CssIndividualPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csstextdecorationpropertyvalue import CssTextDecorationPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
else:
    CssTextDecorationPropertyValue = _lazy_import(globals(), 'CssTextDecorationPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csstextdecorationpropertyvalue', 'CssTextDecorationPropertyValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class CssMsoPaginationPropertyDef(CssIndividualPropertyDef):

    def __init__(self) -> None:
        super().__init__("mso-pagination", False, None)

    def create_individual_declaration(self, cssValues: CssValueList, startIndex: int, important: bool, isInQuirksMode: bool) -> tuple[CssDeclaration, int]:
        affected_values = 0
        return None, affected_values

    def create_property_value(self, cssValues: CssValueList, isInQuirksMode: bool) -> CssPropertyValue:
        for value in cssValues:
            if not self.is_mso_pagination_value(value):
                return None
        return CssTextDecorationPropertyValue(cssValues)

    @staticmethod
    def is_mso_pagination_value(value: CssValue) -> bool:
        return value.equals_any(CssValue.none(), CssValue.widow_orphan(), CssValue.lines_together(), CssValue.no_line_numbers())