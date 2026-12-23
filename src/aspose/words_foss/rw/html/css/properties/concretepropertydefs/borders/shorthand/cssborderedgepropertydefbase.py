from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssorderinsensitiveshorthandpropertydef import CssOrderInsensitiveShorthandPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.properties.shorthandpropertypart import ShorthandPropertyPart
else:
    CssPropertyValue = _lazy_import(globals(), 'CssPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue', 'CssPropertyValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    ShorthandPropertyPart = _lazy_import(globals(), 'ShorthandPropertyPart', 'aspose.words_foss.rw.html.css.properties.shorthandpropertypart', 'ShorthandPropertyPart')


class CssBorderEdgePropertyDefBase(CssOrderInsensitiveShorthandPropertyDef):
    def __init__(self, shorthandPropertyName: str, widthPropertyName: str, stylePropertyName: str, colorPropertyName: str) -> None:
        self.__individual_properties: list[ShorthandPropertyPart] | None = None
        super().__init__(shorthandPropertyName, False)
        self.__width_property_name = widthPropertyName
        self.__style_property_name = stylePropertyName
        self.__color_property_name = colorPropertyName

    @property
    def color_property_name(self) -> str:
        return self.__color_property_name

    def create_shorthand_value(self, declarations: CssDeclarationCollection) -> CssPropertyValue:
        # Note that the shorthand property always sets all of the corresponding longhand properties.
        # If no value is specified for a longhand property, it is reset to the initial value.
        width_value = CssBorderEdgePropertyDefBase.get_longhand_value(declarations, self.width_property_name)
        style_value = CssBorderEdgePropertyDefBase.get_longhand_value(declarations, self.style_property_name)
        color_value = CssBorderEdgePropertyDefBase.get_longhand_value(declarations, self.color_property_name)

        # All three longhand property values must be specified or equal to 'initial'.
        if width_value is None or style_value is None or color_value is None:
            return None

        if (width_value.equals(CssValue.initial())
                and style_value.equals(CssValue.initial())
                and color_value.equals(CssValue.initial())):
            # 'border-xxx:none' is essentially an equivalent of 'border-xxx:initial'.
            return CssPropertyValue(CssValue.none())

        if (width_value.equals(CssValue.inherit())
                and style_value.equals(CssValue.inherit())
                and color_value.equals(CssValue.inherit())):
            return CssPropertyValue(CssValue.inherit())

        values = CssValueList()

        # No need to write 'initial' values, because they are implied by the shorthand property.
        if not width_value.equals(CssValue.initial()):
            values.add(width_value)
        if not style_value.equals(CssValue.initial()):
            values.add(style_value)
        if not color_value.equals(CssValue.initial()):
            values.add(color_value)

        return CssPropertyValue(values)

    def get_individual_properties(self) -> list[ShorthandPropertyPart]:
        if self.__individual_properties is not None:
            return self.__individual_properties

        self.__individual_properties = [
            ShorthandPropertyPart(self.width_property_name, False),
            ShorthandPropertyPart(self.style_property_name, False),
            ShorthandPropertyPart(self.color_property_name, False),
        ]
        return self.__individual_properties

    @staticmethod
    def get_longhand_value(declarations: CssDeclarationCollection, propertyName: str) -> CssValue:
        from aspose.words_foss.rw.html.css.properties import csspropertydeffactory

        declaration = declarations[propertyName]
        if declaration is None or declaration.value.count != 1:
            return None
        property_def = csspropertydeffactory.get_individual_property_def(propertyName)
        if property_def is None:
            return None
        value = declaration.value.first_value
        if property_def.initial_value == value:
            return CssValue.initial()
        return value

    @property
    def style_property_name(self) -> str:
        return self.__style_property_name

    @property
    def width_property_name(self) -> str:
        return self.__width_property_name