from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssshorthandpropertydef import CssShorthandPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
else:
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')


class CssOrderInsensitiveShorthandPropertyDef(CssShorthandPropertyDef):

    def __init__(self, name: str, inherited: bool) -> None:
        super().__init__(name, inherited)

    def create_individual_declarations(self, cssValues: CssValueList, important: bool, isInQuirksMode: bool) -> CssDeclarationCollection:
        if cssValues.count == 0:
            return None

        result = CssDeclarationCollectionBuilder()
        individual_properties = list(self.get_individual_properties())

        value_index = 0
        while value_index < cssValues.count:
            property_found = False
            property_index = 0
            while property_index < len(individual_properties) and not property_found:
                individual_property = individual_properties[property_index]
                individual_declarations, affected_values = individual_property.create_individual_declarations(
                    cssValues,
                    value_index,
                    important,
                    isInQuirksMode,
                )
                if individual_declarations is not None:
                    property_found = True
                    result.add_or_replace(individual_declarations)
                    del individual_properties[property_index]
                    value_index += affected_values

                property_index += 1

            if not property_found:
                return None

        if result.count == 0:
            return None

        for individual_property in individual_properties:
            if individual_property.required:
                return None

            initial_declarations = individual_property.create_initial_declarations(important)
            if initial_declarations is not None:
                result.add_or_replace(initial_declarations)

        return result.get_declarations()