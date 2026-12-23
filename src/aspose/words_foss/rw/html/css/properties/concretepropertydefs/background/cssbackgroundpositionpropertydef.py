from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualpropertydef import CssIndividualPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssbackgroundpositionpropertyvalue import CssBackgroundPositionPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    CssBackgroundPositionPropertyValue = _lazy_import(globals(), 'CssBackgroundPositionPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssbackgroundpositionpropertyvalue', 'CssBackgroundPositionPropertyValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssBackgroundPositionPropertyDef(CssIndividualPropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "background-position",
            False,
            CssBackgroundPositionPropertyValue(CssValue.zero_percentage(), CssValue.zero_percentage()),
        )

    def create_individual_declaration(self, cssValues: CssValueList, startIndex: int, important: bool, isInQuirksMode: bool) -> tuple[CssDeclaration, int]:
        affected_values = 0
        if startIndex >= cssValues.count:
            return (None, affected_values)

        declaration = None
        if (self.is_supported_x_value(cssValues[startIndex])
                and (startIndex + 1 < cssValues.count)
                and self.is_supported_y_value(cssValues[startIndex + 1])):
            declaration = self.create_declaration(
                CssValueList(cssValues[startIndex], cssValues[startIndex + 1]),
                important,
                isInQuirksMode)
            if declaration is not None:
                affected_values = 2

        if declaration is None and self.is_supported_x_value(cssValues[startIndex]):
            declaration = self.create_declaration(
                CssValueList(cssValues[startIndex]),
                important,
                isInQuirksMode)
            if declaration is not None:
                affected_values = 1

        return (declaration, affected_values)

    def create_inherit_declaration(self, important: bool) -> CssDeclaration:
        return CssSpecifiedDeclaration(
            self.name,
            CssBackgroundPositionPropertyValue(CssValue.inherit(), CssValue.inherit()),
            important)

    def create_property_value(self, cssValues: CssValueList, isInQuirksMode: bool) -> CssPropertyValue:
        # [ [ <percentage> | <length> | left | center | right ] [ <percentage> | <length> | top | center | bottom ]? ] | [ [ left | center | right ] || [ top | center | bottom ] ] | inherit
        property_value = None
        count = cssValues.count
        if count == 1:
            # If only one value is specified, the second value is assumed to be 'center'.
            if self.is_supported_x_value(cssValues[0]):
                property_value = CssBackgroundPositionPropertyValue(cssValues[0], CssValue.center())
        elif count == 2:
            if self.is_supported_x_value(cssValues[0]) and self.is_supported_y_value(cssValues[1]):
                property_value = CssBackgroundPositionPropertyValue(cssValues[0], cssValues[1])
        return property_value

    @staticmethod
    def is_supported_x_value(cssValue: CssValue) -> bool:
        return (cssValue.value_type == CssValueType.Length
                or cssValue.value_type == CssValueType.Percentage
                or cssValue.equals(CssValue.left())
                or cssValue.equals(CssValue.center())
                or cssValue.equals(CssValue.right())
                # WORDSNET-10223 We must read 'x' position in number values
                # which is applied by some browsers in quirks mode.
                or cssValue.value_type == CssValueType.Number)

    @staticmethod
    def is_supported_y_value(cssValue: CssValue) -> bool:
        return (cssValue.value_type == CssValueType.Length
                or cssValue.value_type == CssValueType.Percentage
                or cssValue.equals(CssValue.top())
                or cssValue.equals(CssValue.center())
                or cssValue.equals(CssValue.bottom())
                # WORDSNET-10223 We must read 'y' position in number values
                # which is applied by some browsers in quirks mode.
                or cssValue.value_type == CssValueType.Number)