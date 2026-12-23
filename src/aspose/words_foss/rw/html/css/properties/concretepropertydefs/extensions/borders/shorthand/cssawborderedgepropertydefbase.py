from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssorderinsensitiveshorthandpropertydef import CssOrderInsensitiveShorthandPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.properties.shorthandpropertypart import ShorthandPropertyPart
else:
    CssPropertyValue = _lazy_import(globals(), 'CssPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue', 'CssPropertyValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    ShorthandPropertyPart = _lazy_import(globals(), 'ShorthandPropertyPart', 'aspose.words_foss.rw.html.css.properties.shorthandpropertypart', 'ShorthandPropertyPart')


class CssAWBorderEdgePropertyDefBase(CssOrderInsensitiveShorthandPropertyDef):
    def __init__(self, shorthandPropertyName: str, widthPropertyName: str, stylePropertyName: str, colorPropertyName: str) -> None:
        super().__init__(shorthandPropertyName, False)



        self.__width_property_name = widthPropertyName
        self.__style_property_name = stylePropertyName
        self.__color_property_name = colorPropertyName
        self.__individual_properties: list[ShorthandPropertyPart] = None

    @property
    def color_property_name(self) -> str:
        return self.__color_property_name

    def create_shorthand_value(self, individualDeclarations: CssDeclarationCollection) -> CssPropertyValue:
        values = CssValueList()

        widthDeclaration = individualDeclarations[self.width_property_name]
        if widthDeclaration is not None:
            values.add(widthDeclaration.value.first_value)

        styleDeclaration = individualDeclarations[self.style_property_name]
        if styleDeclaration is not None:
            values.add(styleDeclaration.value.first_value)

        colorDeclaration = individualDeclarations[self.color_property_name]
        if colorDeclaration is not None:
            values.add(colorDeclaration.value.first_value)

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

    @property
    def style_property_name(self) -> str:
        return self.__style_property_name

    @property
    def width_property_name(self) -> str:
        return self.__width_property_name