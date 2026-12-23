from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.properties.cssindividualpropertydef import CssIndividualPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue import CssFontFamilyPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssstringvalue import CssStringValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    CssFontFamilyPropertyValue = _lazy_import(globals(), 'CssFontFamilyPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue', 'CssFontFamilyPropertyValue')
    CssIdentifierValue = _lazy_import(globals(), 'CssIdentifierValue', 'aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue', 'CssIdentifierValue')
    CssStringValue = _lazy_import(globals(), 'CssStringValue', 'aspose.words_foss.rw.html.css.rules.values.cssstringvalue', 'CssStringValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssFontFamilyPropertyDef(CssIndividualPropertyDef):
    @overload
    def __init__(self, propertyName: str, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, propertyName: str = ..., /) -> None:
        # Initial value depends on user agent
        if propertyName is ...:
            propertyName = "font-family"
        super().__init__(propertyName, True, None)

    def create_individual_declaration(self, cssValues: CssValueList, startIndex: int, important: bool, isInQuirksMode: bool) -> tuple[CssDeclaration, int]:
        end_of_set = False
        value_index = startIndex
        prev_value_type = CssValueType.Comma
        wrong_value = False
        affected_values = 0
        while (value_index < cssValues.count) and not end_of_set and not wrong_value:
            value = cssValues[value_index]
            if prev_value_type == CssValueType.Comma:
                if value.value_type == CssValueType.String or value.value_type == CssValueType.Identifier:
                    affected_values += 1
                else:
                    wrong_value = True
            elif prev_value_type == CssValueType.Identifier:
                if value.value_type == CssValueType.Identifier or value.value_type == CssValueType.Comma:
                    affected_values += 1
                else:
                    end_of_set = True
            elif prev_value_type == CssValueType.String:
                if value.value_type == CssValueType.Comma:
                    affected_values += 1
                else:
                    end_of_set = True
            else:
                pass
            prev_value_type = value.value_type
            value_index += 1

        if affected_values == 0 or wrong_value or prev_value_type == CssValueType.Comma:
            affected_values = 0
            return (None, 0)

        return (self.create_declaration(cssValues.get_range(startIndex, affected_values), important, isInQuirksMode), affected_values)

    def create_property_value(self, cssValues: CssValueList, isInQuirksMode: bool) -> CssPropertyValue:
        # [[ <family-name> | <generic-family> ] [, <family-name>| <generic-family>]* ] | inherit
        # Font family names must either be given quoted as strings, or unquoted as a sequence of one or more identifiers.
        font_family_values = CssValueList()
        legal_values = True
        prev_value_type = CssValueType.Comma
        family_name_identifier = ""
        i = 0
        while (i < cssValues.count) and legal_values:
            value = cssValues[i]
            if prev_value_type == CssValueType.Comma:
                if value.value_type == CssValueType.String:
                    font_family_values.add(value)
                elif value.value_type == CssValueType.Identifier:
                    # Font family name can be a sequence of one or more identifiers.
                    family_name_identifier = value.value
                else:
                    legal_values = False
            elif prev_value_type == CssValueType.Identifier:
                if value.value_type == CssValueType.Identifier:
                    if family_name_identifier != "":
                        family_name_identifier += " "
                    family_name_identifier += value.value
                elif value.value_type == CssValueType.Comma:
                    if " " in family_name_identifier:
                        font_family_value = CssStringValue(family_name_identifier)
                    else:
                        font_family_value = CssIdentifierValue(family_name_identifier)
                    font_family_values.add(font_family_value)
                    family_name_identifier = ""
                else:
                    legal_values = False
            elif prev_value_type == CssValueType.String:
                legal_values = value.value_type == CssValueType.Comma
            else:
                pass
            prev_value_type = value.value_type
            i += 1
        if legal_values and family_name_identifier != "":
            font_family_values.add(CssValue.create_font_family_value(family_name_identifier))

        return CssFontFamilyPropertyValue(font_family_values) if legal_values else None