from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssorderinsensitiveshorthandpropertydef import CssOrderInsensitiveShorthandPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.properties.cssindividualpropertydef import CssIndividualPropertyDef
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.properties.shorthandpropertypart import ShorthandPropertyPart
else:
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    ShorthandPropertyPart = _lazy_import(globals(), 'ShorthandPropertyPart', 'aspose.words_foss.rw.html.css.properties.shorthandpropertypart', 'ShorthandPropertyPart')


class CssAWBorderPropertyDef(CssOrderInsensitiveShorthandPropertyDef):

    def __init__(self) -> None:
        self.__individual_properties: list[ShorthandPropertyPart] = None
        super().__init__(htmlconstants.AsposeBorder, False)

    def create_individual_declarations(self, cssValues: CssValueList, important: bool, isInQuirksMode: bool) -> CssDeclarationCollection:
        from aspose.words_foss.rw.html.css.properties import csspropertydeffactory

        # -aw-border: [-aw-border-style] [-aw-border-width] [-aw-border-color];
        if cssValues.count == 0:
            return None

        result = CssDeclarationCollectionBuilder()
        cssValuesCopy = CssValueList(cssValues)

        style_declarations = self.get_property_declarations(
            csspropertydeffactory.get_individual_property_def(htmlconstants.AsposeBorderTopStyle),
            csspropertydeffactory.get_individual_property_def(htmlconstants.AsposeBorderRightStyle),
            csspropertydeffactory.get_individual_property_def(htmlconstants.AsposeBorderBottomStyle),
            csspropertydeffactory.get_individual_property_def(htmlconstants.AsposeBorderLeftStyle),
            cssValuesCopy,
            important,
            isInQuirksMode,
        )
        if style_declarations.count != 0:
            result.add_or_replace(style_declarations)

        width_declarations = self.get_property_declarations(
            csspropertydeffactory.get_individual_property_def(htmlconstants.AsposeBorderTopWidth),
            csspropertydeffactory.get_individual_property_def(htmlconstants.AsposeBorderRightWidth),
            csspropertydeffactory.get_individual_property_def(htmlconstants.AsposeBorderBottomWidth),
            csspropertydeffactory.get_individual_property_def(htmlconstants.AsposeBorderLeftWidth),
            cssValuesCopy,
            important,
            isInQuirksMode,
        )
        if width_declarations.count != 0:
            result.add_or_replace(width_declarations)

        color_declarations = self.get_property_declarations(
            csspropertydeffactory.get_individual_property_def(htmlconstants.AsposeBorderTopColor),
            csspropertydeffactory.get_individual_property_def(htmlconstants.AsposeBorderRightColor),
            csspropertydeffactory.get_individual_property_def(htmlconstants.AsposeBorderBottomColor),
            csspropertydeffactory.get_individual_property_def(htmlconstants.AsposeBorderLeftColor),
            cssValuesCopy,
            important,
            isInQuirksMode,
        )
        if color_declarations.count != 0:
            result.add_or_replace(color_declarations)

        return result.get_declarations() if cssValuesCopy.count == 0 else None

    def create_shorthand_value(self, individualDeclarations: CssDeclarationCollection) -> CssPropertyValue:
        return None

    def get_individual_properties(self) -> list[ShorthandPropertyPart]:
        if self.__individual_properties is not None:
            return self.__individual_properties

        self.__individual_properties = [
            ShorthandPropertyPart(htmlconstants.AsposeBorderTopStyle, True),
            ShorthandPropertyPart(htmlconstants.AsposeBorderRightStyle, True),
            ShorthandPropertyPart(htmlconstants.AsposeBorderBottomStyle, True),
            ShorthandPropertyPart(htmlconstants.AsposeBorderLeftStyle, True),
            ShorthandPropertyPart(htmlconstants.AsposeBorderTopWidth, False),
            ShorthandPropertyPart(htmlconstants.AsposeBorderRightWidth, False),
            ShorthandPropertyPart(htmlconstants.AsposeBorderBottomWidth, False),
            ShorthandPropertyPart(htmlconstants.AsposeBorderLeftWidth, False),
            ShorthandPropertyPart(htmlconstants.AsposeBorderTopColor, False),
            ShorthandPropertyPart(htmlconstants.AsposeBorderRightColor, False),
            ShorthandPropertyPart(htmlconstants.AsposeBorderBottomColor, False),
            ShorthandPropertyPart(htmlconstants.AsposeBorderLeftColor, False),
        ]
        return self.__individual_properties

    @staticmethod
    def get_property_declarations(topPropertyDef: CssIndividualPropertyDef, rightLeftPropertyDefs: CssIndividualPropertyDef, bottomPropertyDefs: CssIndividualPropertyDef, leftPropertyDefs: CssIndividualPropertyDef, cssValues: CssValueList, important: bool, isInQuirksMode: bool) -> CssDeclarationCollection:
        declaration_builder = CssDeclarationCollectionBuilder()

        value_index = 0
        while value_index < cssValues.count:
            top_declaration, affected_values_count = topPropertyDef.create_individual_declaration(
                cssValues, value_index, important, isInQuirksMode)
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
        # AWBorder declarations are already reduced to -aw-border-(top|right|bottom|left) shorthand properties before
        # because CssShorthandPropertyDef.Reduce() reduces them first.
        border_top_declaration = declarationsBuilder[htmlconstants.AsposeBorderTop]
        border_right_declaration = declarationsBuilder[htmlconstants.AsposeBorderRight]
        border_bottom_declaration = declarationsBuilder[htmlconstants.AsposeBorderBottom]
        border_left_declaration = declarationsBuilder[htmlconstants.AsposeBorderLeft]

        if (border_top_declaration is not None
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