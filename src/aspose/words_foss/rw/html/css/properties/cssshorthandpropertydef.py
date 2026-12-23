from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.properties.csspropertydef import CssPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.properties.shorthandpropertypart import ShorthandPropertyPart
else:
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')


class CssShorthandPropertyDef(CssPropertyDef):

    def __init__(self, name: str, inherited: bool) -> None:
        super().__init__(name, inherited)

    def can_reduce(self, declarationsBuilder: CssDeclarationCollection) -> bool:
        individual_properties = self.get_individual_properties()
        found_anything = False
        for shorthand_property_part in individual_properties:
            if declarationsBuilder[shorthand_property_part.property_name] is not None:
                found_anything = True
            elif shorthand_property_part.required:
                return False
        return found_anything

    @overload
    def create_declarations(self, cssValues: CssValueList, important: bool, isInQuirksMode: bool, /) -> CssDeclarationCollection: ...
    @overload
    def create_declarations(self, cssValue: CssValue, important: bool, isInQuirksMode: bool, /) -> CssDeclarationCollection: ...
    def create_declarations(self, cssValues: CssValueList | CssValue, important: bool, isInQuirksMode: bool, /) -> CssDeclarationCollection:
        if not isinstance(cssValues, CssValueList):
            return CssPropertyDef.create_declarations(self, cssValues, important, isInQuirksMode)

        if cssValues.count == 0:
            return None

        result: CssDeclarationCollection
        if cssValues.count == 1 and cssValues[0].equals(CssValue.inherit()):
            inherit_declarations = CssDeclarationCollectionBuilder()
            for individual_property in self.get_individual_properties():
                property_inherit_declarations = individual_property.create_inherit_declarations(important)
                inherit_declarations.add_or_replace(property_inherit_declarations)
            result = inherit_declarations.get_declarations()
        elif cssValues.count == 1 and cssValues[0].equals(CssValue.initial()):
            # The initial CSS keyword applies the initial value of a property to an element.
            # It is allowed on every CSS property and causes the element for which it is specified to use the initial value of the property.
            initial_declarations = CssDeclarationCollectionBuilder()
            for individual_property in self.get_individual_properties():
                property_initial_declarations = individual_property.create_initial_declarations(important)
                if property_initial_declarations is not None:
                    initial_declarations.add_or_replace(property_initial_declarations)
            result = initial_declarations.get_declarations()
        else:
            result = self.create_individual_declarations(cssValues, important, isInQuirksMode)

        if result is not None and result.count != 0:
            return result
        return None

    def create_individual_declarations(self, cssValues: CssValueList, important: bool, isInQuirksMode: bool) -> CssDeclarationCollection:
        raise NotImplementedError

    def create_shorthand_value(self, individualDeclarations: CssDeclarationCollection) -> CssPropertyValue:
        raise NotImplementedError

    def get_individual_properties(self) -> list[ShorthandPropertyPart]:
        raise NotImplementedError

    def reduce(self, declarationsBuilder: CssDeclarationCollectionBuilder) -> None:
        individual_properties = self.get_individual_properties()

        found_declarations: list[CssDeclaration] = []

        inherit_declarations_count = 0
        important_count = 0
        for individual_property in individual_properties:
            declaration = declarationsBuilder[individual_property.property_name]
            if declaration is None:
                return

            found_declarations.append(declaration)
            if declaration.important:
                important_count += 1
            if declaration.value.is_inherit:
                inherit_declarations_count += 1

        # We reduce only two or more individual declarations into a shorthand one. One individual declaration we ignore.
        if (len(found_declarations) > 1 and
                (important_count == 0 or important_count == len(found_declarations)) and
                (inherit_declarations_count == 0 or inherit_declarations_count == len(found_declarations))):
            shorthand_value = self.create_shorthand_value(CssDeclarationCollection(found_declarations))
            if shorthand_value is not None:
                for declaration in found_declarations:
                    declarationsBuilder.remove(declaration.property_)
                declarationsBuilder.add_or_replace(
                    CssSpecifiedDeclaration(self.name, shorthand_value, important_count != 0))