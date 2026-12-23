from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssshorthandpropertydef import CssShorthandPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssshorthand14propertyvalue import CssShorthand14PropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.properties.shorthandpropertypart import ShorthandPropertyPart
else:
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssShorthand14PropertyValue = _lazy_import(globals(), 'CssShorthand14PropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssshorthand14propertyvalue', 'CssShorthand14PropertyValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    ShorthandPropertyPart = _lazy_import(globals(), 'ShorthandPropertyPart', 'aspose.words_foss.rw.html.css.properties.shorthandpropertypart', 'ShorthandPropertyPart')


class CssShorthand14PropertyDefBase(CssShorthandPropertyDef):
    def __init__(self, name: str, topPropertyName: str, rightPropertyName: str, bottomPropertyName: str, leftPropertyName: str) -> None:
        self.__individual_properties: list[ShorthandPropertyPart] | None = None
        super().__init__(name, False)


        self.__top_property_name = topPropertyName
        self.__right_property_name = rightPropertyName
        self.__bottom_property_name = bottomPropertyName
        self.__left_property_name = leftPropertyName

    @property
    def bottom_property_name(self) -> str:
        return self.__bottom_property_name

    def create_individual_declarations(self, cssValues: CssValueList, important: bool, isInQuirksMode: bool) -> CssDeclarationCollection:
        if cssValues.count == 0 or cssValues.count > 4:
            return None

        result = CssDeclarationCollectionBuilder()

        individual_properties = self.get_individual_properties()

        values = CssValueList(cssValues)
        if values.count == 1:
            values.add(values[0])
        if values.count == 2:
            values.add(values[0])
        if values.count == 3:
            values.add(values[1])

        for i in range(4):
            individual_declarations, _affected_values = individual_properties[i].create_individual_declarations(
                values,
                i,
                important,
                isInQuirksMode,
            )
            if individual_declarations is None:
                return None

            result.add_or_replace(individual_declarations)

        return result.get_declarations()

    def create_shorthand_value(self, individualDeclarations: CssDeclarationCollection) -> CssPropertyValue:

        return CssShorthand14PropertyValue(
            individualDeclarations[self.top_property_name].value,
            individualDeclarations[self.right_property_name].value,
            individualDeclarations[self.bottom_property_name].value,
            individualDeclarations[self.left_property_name].value,
        )

    def get_individual_properties(self) -> list[ShorthandPropertyPart]:
        if self.__individual_properties is not None:
            return self.__individual_properties

        self.__individual_properties = [
            ShorthandPropertyPart(self.top_property_name, True),
            ShorthandPropertyPart(self.right_property_name, True),
            ShorthandPropertyPart(self.bottom_property_name, True),
            ShorthandPropertyPart(self.left_property_name, True),
        ]
        return self.__individual_properties

    @property
    def left_property_name(self) -> str:
        return self.__left_property_name

    @property
    def right_property_name(self) -> str:
        return self.__right_property_name

    @property
    def top_property_name(self) -> str:
        return self.__top_property_name