from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssorderinsensitiveshorthandpropertydef import CssOrderInsensitiveShorthandPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssliststylepropertyvalue import CssListStylePropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.properties.shorthandpropertypart import ShorthandPropertyPart
else:
    CssListStylePropertyValue = _lazy_import(globals(), 'CssListStylePropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssliststylepropertyvalue', 'CssListStylePropertyValue')
    ShorthandPropertyPart = _lazy_import(globals(), 'ShorthandPropertyPart', 'aspose.words_foss.rw.html.css.properties.shorthandpropertypart', 'ShorthandPropertyPart')


class CssListStylePropertyDef(CssOrderInsensitiveShorthandPropertyDef):
    def __init__(self) -> None:
        self.__individual_properties: list[ShorthandPropertyPart] = None
        super().__init__("list-style", True)

    def create_shorthand_value(self, individualDeclarations: CssDeclarationCollection) -> CssPropertyValue:
        type_declaration = individualDeclarations["list-style-type"]
        image_declaration = individualDeclarations["list-style-image"]
        position_declaration = individualDeclarations["list-style-position"]


        return CssListStylePropertyValue(
            type_declaration.value.first_value if type_declaration is not None else None,
            image_declaration.value.first_value if image_declaration is not None else None,
            position_declaration.value.first_value if position_declaration is not None else None,
        )

    def get_individual_properties(self) -> list[ShorthandPropertyPart]:
        if self.__individual_properties is None:
            self.__individual_properties = [
                ShorthandPropertyPart("list-style-type", False),
                ShorthandPropertyPart("list-style-image", False),
                ShorthandPropertyPart("list-style-position", False),
            ]
        return self.__individual_properties