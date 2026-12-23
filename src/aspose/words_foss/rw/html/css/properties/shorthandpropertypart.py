from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.properties.cssindividualpropertydef import CssIndividualPropertyDef
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
else:
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')


class ShorthandPropertyPart:
    def __init__(self, propertyName: str, required: bool) -> None:
        from aspose.words_foss.rw.html.css.properties import csspropertydeffactory

        self.__property_def: CssIndividualPropertyDef = (
            csspropertydeffactory.get_individual_property_def(propertyName)
        )
        self.__required: bool = required

    def create_individual_declarations(self, cssValues: CssValueList, startIndex: int, important: bool, isInQuirksMode: bool) -> tuple[CssDeclarationCollection, int]:
        declaration, affected_values = self.__property_def.create_individual_declaration(
            cssValues, startIndex, important, isInQuirksMode
        )
        collection = CssDeclarationCollection(declaration) if declaration is not None else None
        return (collection, affected_values)

    def create_inherit_declarations(self, important: bool) -> CssDeclarationCollection:
        return CssDeclarationCollection(self.__property_def.create_inherit_declaration(important))

    def create_initial_declarations(self, important: bool) -> CssDeclarationCollection:
        initial_declaration = self.__property_def.create_initial_declaration(important)
        return CssDeclarationCollection(initial_declaration) if initial_declaration is not None else None

    @property
    def property_name(self) -> str:
        return self.__property_def.property_name

    @property
    def required(self) -> bool:
        return self.__required