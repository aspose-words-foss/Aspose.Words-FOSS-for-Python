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


class CssTextDecorationPropertyDef(CssIndividualPropertyDef):
    def __init__(self) -> None:
        super().__init__("text-decoration", False, CssTextDecorationPropertyValue.None_)

    def create_individual_declaration(self, cssValues: CssValueList, startIndex: int, important: bool, isInQuirksMode: bool) -> tuple[CssDeclaration, int]:
        return None, 0

    def create_property_value(self, cssValues: CssValueList, isInQuirksMode: bool) -> CssPropertyValue:
        # text-decoration CSS property accepts the values: none | [ underline || overline || line-through || blink ] | inherit.
        if cssValues.count == 1 and cssValues[0].equals(CssValue.none()):
            property_value = CssTextDecorationPropertyValue.None_
        elif cssValues.count >= 1:
            all_values_are_valid = True
            for i in range(cssValues.count):
                value = cssValues[i]
                if not self.is_text_decoration_value(value):
                    all_values_are_valid = False
                    break
            property_value = CssTextDecorationPropertyValue(cssValues) if all_values_are_valid else None
        else:
            property_value = None

        return property_value

    @staticmethod
    def is_text_decoration_value(value: CssValue) -> bool:
        return value.equals_any(CssValue.underline(), CssValue.overline(), CssValue.line_through(), CssValue.blink())