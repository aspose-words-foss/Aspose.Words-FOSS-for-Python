from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssorderinsensitiveshorthandpropertydef import CssOrderInsensitiveShorthandPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssbackgroundpositionpropertyvalue import CssBackgroundPositionPropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssbackgroundpropertyvalue import CssBackgroundPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.properties.shorthandpropertypart import ShorthandPropertyPart
else:
    CssBackgroundPropertyValue = _lazy_import(globals(), 'CssBackgroundPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssbackgroundpropertyvalue', 'CssBackgroundPropertyValue')
    ShorthandPropertyPart = _lazy_import(globals(), 'ShorthandPropertyPart', 'aspose.words_foss.rw.html.css.properties.shorthandpropertypart', 'ShorthandPropertyPart')


class CssBackgroundPropertyDef(CssOrderInsensitiveShorthandPropertyDef):
    def __init__(self) -> None:
        self.__individual_properties: list[ShorthandPropertyPart] = None
        super().__init__("background", False)

    def create_shorthand_value(self, individualDeclarations: CssDeclarationCollection) -> CssPropertyValue:
        color_declaration = individualDeclarations["background-color"]
        image_declaration = individualDeclarations["background-image"]
        repeat_declaration = individualDeclarations["background-repeat"]
        attachment_declaration = individualDeclarations["background-attachment"]
        position_declaration = individualDeclarations["background-position"]


        return CssBackgroundPropertyValue(
            color_declaration.value.first_value if color_declaration is not None else None,
            image_declaration.value.first_value if image_declaration is not None else None,
            repeat_declaration.value.first_value if repeat_declaration is not None else None,
            attachment_declaration.value.first_value if attachment_declaration is not None else None,
            position_declaration.value if position_declaration is not None else None)

    def get_individual_properties(self) -> list[ShorthandPropertyPart]:
        if self.__individual_properties is not None:
            return self.__individual_properties

        self.__individual_properties = [
            ShorthandPropertyPart("background-color", False),
            ShorthandPropertyPart("background-image", False),
            ShorthandPropertyPart("background-repeat", False),
            ShorthandPropertyPart("background-attachment", False),
            ShorthandPropertyPart("background-position", False),
        ]
        return self.__individual_properties