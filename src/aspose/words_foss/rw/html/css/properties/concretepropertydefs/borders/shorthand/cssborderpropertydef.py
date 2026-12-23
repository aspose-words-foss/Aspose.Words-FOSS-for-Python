from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssorderinsensitiveshorthandpropertydef import CssOrderInsensitiveShorthandPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.properties.cssindividualpropertydef import CssIndividualPropertyDef
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.properties.shorthandpropertypart import ShorthandPropertyPart
else:
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    ShorthandPropertyPart = _lazy_import(globals(), 'ShorthandPropertyPart', 'aspose.words_foss.rw.html.css.properties.shorthandpropertypart', 'ShorthandPropertyPart')


class CssBorderPropertyDef(CssOrderInsensitiveShorthandPropertyDef):
    def __init__(self) -> None:
        super().__init__("border", False)
        self.__individual_properties: list[ShorthandPropertyPart] = None

    def create_individual_declarations(self, cssValues: CssValueList, important: bool, isInQuirksMode: bool) -> CssDeclarationCollection:
        # border: [border-style] [border-width] [border-color]|initial|inherit;
        if cssValues.count == 0:
            return None

        from aspose.words_foss.rw.html.css.properties import csspropertydeffactory

        result = CssDeclarationCollectionBuilder()
        css_values_copy = CssValueList(cssValues)

        style_declarations = CssBorderPropertyDef.get_property_declarations(
            csspropertydeffactory.get_individual_property_def("border-top-style"),
            csspropertydeffactory.get_individual_property_def("border-right-style"),
            csspropertydeffactory.get_individual_property_def("border-bottom-style"),
            csspropertydeffactory.get_individual_property_def("border-left-style"),
            css_values_copy,
            important,
            isInQuirksMode,
        )
        if style_declarations.count != 0:
            result.add_or_replace(style_declarations)

        # WORDSNET-14913 Unlike individual "border-xxx-width" properties, the shorthand "border" property
        # does not accept quirky length values (unitless number values). That's why here we always create border width
        # declarations in the Standards mode and ignore the "is in Quirks mode" flag.
        width_declarations = CssBorderPropertyDef.get_property_declarations(
            csspropertydeffactory.get_individual_property_def("border-top-width"),
            csspropertydeffactory.get_individual_property_def("border-right-width"),
            csspropertydeffactory.get_individual_property_def("border-bottom-width"),
            csspropertydeffactory.get_individual_property_def("border-left-width"),
            css_values_copy,
            important,
            False,
        )
        if width_declarations.count != 0:
            result.add_or_replace(width_declarations)

        color_declarations = CssBorderPropertyDef.get_property_declarations(
            csspropertydeffactory.get_individual_property_def("border-top-color"),
            csspropertydeffactory.get_individual_property_def("border-right-color"),
            csspropertydeffactory.get_individual_property_def("border-bottom-color"),
            csspropertydeffactory.get_individual_property_def("border-left-color"),
            css_values_copy,
            important,
            isInQuirksMode,
        )
        if color_declarations.count != 0:
            result.add_or_replace(color_declarations)

        return result.get_declarations() if css_values_copy.count == 0 else None

    def create_shorthand_value(self, individualDeclarations: CssDeclarationCollection) -> CssPropertyValue:
        return None

    def get_individual_properties(self) -> list[ShorthandPropertyPart]:
        if self.__individual_properties is not None:
            return self.__individual_properties

        self.__individual_properties = [
            ShorthandPropertyPart("border-top-style", True),
            ShorthandPropertyPart("border-right-style", True),
            ShorthandPropertyPart("border-bottom-style", True),
            ShorthandPropertyPart("border-left-style", True),
            ShorthandPropertyPart("border-top-width", False),
            ShorthandPropertyPart("border-right-width", False),
            ShorthandPropertyPart("border-bottom-width", False),
            ShorthandPropertyPart("border-left-width", False),
            ShorthandPropertyPart("border-top-color", False),
            ShorthandPropertyPart("border-right-color", False),
            ShorthandPropertyPart("border-bottom-color", False),
            ShorthandPropertyPart("border-left-color", False),
        ]
        return self.__individual_properties

    @staticmethod
    def get_property_declarations(topPropertyDef: CssIndividualPropertyDef, rightLeftPropertyDefs: CssIndividualPropertyDef, bottomPropertyDefs: CssIndividualPropertyDef, leftPropertyDefs: CssIndividualPropertyDef, cssValues: CssValueList, important: bool, isInQuirksMode: bool) -> CssDeclarationCollection:
        declaration_builder = CssDeclarationCollectionBuilder()

        value_index = 0
        while value_index < cssValues.count:
            top_declaration, affected_values_count = topPropertyDef.create_individual_declaration(
                cssValues,
                value_index,
                important,
                isInQuirksMode,
            )
            if top_declaration is None:
                value_index += 1
                continue

            affected_values = CssValueList()
            while affected_values_count != 0:
                affected_values.add(cssValues[value_index])
                cssValues.remove_at(value_index)
                affected_values_count -= 1

            declaration_builder.add_or_replace(top_declaration)
            for edge_property_def in [rightLeftPropertyDefs, bottomPropertyDefs, leftPropertyDefs]:
                declaration_builder.add_or_replace(
                    edge_property_def.create_declarations(affected_values, important, isInQuirksMode))

            return declaration_builder.get_declarations()

        for edge_property_def in [topPropertyDef, rightLeftPropertyDefs, bottomPropertyDefs, leftPropertyDefs]:
            initial_declaration = edge_property_def.create_initial_declaration(important)
            if initial_declaration is not None:
                declaration_builder.add_or_replace(initial_declaration)

        return declaration_builder.get_declarations()

    def reduce(self, declarationsBuilder: CssDeclarationCollectionBuilder) -> None:
        # Border declarations are already reduced to border-(top|right|bottom|left) shorthand properties before
        # because CssShorthandPropertyDef.Reduce() reduces them first.
        border_top_declaration = declarationsBuilder["border-top"]
        border_right_declaration = declarationsBuilder["border-right"]
        border_bottom_declaration = declarationsBuilder["border-bottom"]
        border_left_declaration = declarationsBuilder["border-left"]

        if (border_top_declaration is not None
                and border_right_declaration is not None
                and border_bottom_declaration is not None
                and border_left_declaration is not None
                and border_top_declaration.equals(border_right_declaration)
                and border_top_declaration.equals(border_bottom_declaration)
                and border_top_declaration.equals(border_left_declaration)):
            declarationsBuilder.remove(border_top_declaration.property_)
            declarationsBuilder.remove(border_right_declaration.property_)
            declarationsBuilder.remove(border_bottom_declaration.property_)
            declarationsBuilder.remove(border_left_declaration.property_)

            declarationsBuilder.add_or_replace(CssSpecifiedDeclaration(
                self.name,
                border_top_declaration.value,
                border_top_declaration.important))