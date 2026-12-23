from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssshorthandpropertydef import CssShorthandPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontpropertyvalue import CssFontPropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.rw.html.css.properties.shorthandpropertypart import ShorthandPropertyPart
else:
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssFontPropertyValue = _lazy_import(globals(), 'CssFontPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontpropertyvalue', 'CssFontPropertyValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    ShorthandPropertyPart = _lazy_import(globals(), 'ShorthandPropertyPart', 'aspose.words_foss.rw.html.css.properties.shorthandpropertypart', 'ShorthandPropertyPart')


class CssFontPropertyDef(CssShorthandPropertyDef):
    def __init__(self) -> None:
        self.__individual_properties: list[ShorthandPropertyPart] | None = None
        super().__init__("font", True)
        # Empty constructor.

    def create_individual_declarations(self, cssValues: CssValueList, important: bool, isInQuirksMode: bool) -> CssDeclarationCollection:
        from aspose.words_foss.rw.html.css.properties import csspropertydeffactory

        # [ [ <'font-style'> || <'font-variant'> || <'font-weight'> ]? <'font-size'> [ / <'line-height'> ]? <'font-family'> ] |
        # caption | icon | menu | message-box | small-caption | status-bar | inherit
        if cssValues.count == 0:
            return None

        # Try to find caption | icon | menu | message-box | small-caption | status-bar | inherit
        if cssValues.count == 1:
            system_font_declarations = self.try_create_from_system_font(cssValues[0])
            if system_font_declarations is not None:
                return system_font_declarations

        # The properties that can be set, are (in order):
        #   font-style font-variant font-weight font-size/line-height font-family
        # The font-size and font-family values are required. If one of the other values are missing, the default values
        # will be inserted, if any.
        # The order of the values is not completely free: font-style, font-variant and font-weight must be defined,
        # if any, before the font-size value.
        # The line-height value must be defined immediately after the font-size, preceded by a mandatory /. Finally,
        # the font-family is mandatory and must be the last value defined (inherit value does not work).

        css_values_copy = CssValueList(cssValues)
        result = CssDeclarationCollectionBuilder()

        affected_values = 0
        size_declaration = None
        font_size_value_index = -1
        for index in range(css_values_copy.count - 1, -1, -1):
            if index > 0 and css_values_copy[index - 1].equals(CssValue.solidus()):
                continue

            # Font-size value cannot be number in standards and quirks modes.
            if css_values_copy[index].value_type == CssValueType.Number:
                continue

            font_size_property_def = csspropertydeffactory.get_individual_property_def("font-size")
            size_declaration, affected_values = font_size_property_def.create_individual_declaration(
                css_values_copy,
                index,
                important,
                isInQuirksMode)
            if size_declaration is not None:
                result.add(size_declaration)
                font_size_value_index = index
                for _ in range(affected_values):
                    css_values_copy.remove_at(font_size_value_index)
                break

        # font-size part is mandatory.
        if size_declaration is None:
            return None
        # font-family is mandatory and must be the last value defined (must be after font-size).
        if font_size_value_index > css_values_copy.count - 1:
            return None

        line_height_property_def = csspropertydeffactory.get_individual_property_def("line-height")
        if css_values_copy[font_size_value_index].equals(CssValue.solidus()):
            css_values_copy.remove_at(font_size_value_index)
            if font_size_value_index > css_values_copy.count - 1:
                return None

            line_height_declaration, affected_values = line_height_property_def.create_individual_declaration(
                css_values_copy,
                font_size_value_index,
                important,
                isInQuirksMode)
            # Line height part is mandatory when solidus exists.
            if line_height_declaration is None:
                return None

            result.add(line_height_declaration)
            for _ in range(affected_values):
                css_values_copy.remove_at(font_size_value_index)
        else:
            result.add_or_replace(line_height_property_def.create_initial_declaration(important))

        # font-family is mandatory and must be the last value defined (must be after font-size).
        if font_size_value_index > css_values_copy.count - 1:
            return None

        font_family_property_def = csspropertydeffactory.get_individual_property_def("font-family")
        font_family_declaration, affected_values = font_family_property_def.create_individual_declaration(
            css_values_copy,
            font_size_value_index,
            important,
            isInQuirksMode)
        if font_family_declaration is None:
            return None

        result.add(font_family_declaration)
        for _ in range(affected_values):
            css_values_copy.remove_at(font_size_value_index)

        additional_properties = []
        additional_properties.append(csspropertydeffactory.get_individual_property_def("font-style"))
        additional_properties.append(csspropertydeffactory.get_individual_property_def("font-variant"))
        additional_properties.append(csspropertydeffactory.get_individual_property_def("font-weight"))

        property_index = 0
        while property_index < len(additional_properties) and css_values_copy.count != 0:
            prop = additional_properties[property_index]
            property_declaration, affected_values = prop.create_individual_declaration(
                css_values_copy,
                0,
                important,
                isInQuirksMode)
            if property_declaration is not None:
                result.add_or_replace(property_declaration)
                additional_properties.pop(property_index)
                for _ in range(affected_values):
                    css_values_copy.remove_at(0)
                property_index = 0
            else:
                property_index += 1

        if css_values_copy.count != 0:
            return None

        for prop in additional_properties:
            result.add_or_replace(prop.create_initial_declaration(important))

        return result.get_declarations()

    def create_shorthand_value(self, individualDeclarations: CssDeclarationCollection) -> CssPropertyValue:
        font_style_declaration = individualDeclarations["font-style"]
        font_size_declaration = individualDeclarations["font-size"]
        font_family_declaration = individualDeclarations["font-family"]
        font_variant_declaration = individualDeclarations["font-variant"]
        font_weight_declaration = individualDeclarations["font-weight"]
        line_height_declaration = individualDeclarations["line-height"]

        return CssFontPropertyValue(
            font_style_declaration.value.first_value if font_style_declaration is not None else None,
            font_variant_declaration.value.first_value if font_variant_declaration is not None else None,
            font_weight_declaration.value.first_value if font_weight_declaration is not None else None,
            font_size_declaration.value.first_value,
            line_height_declaration.value.first_value if line_height_declaration is not None else None,
            font_family_declaration.value.first_value,
        )

    def get_individual_properties(self) -> list[ShorthandPropertyPart]:
        # The properties that can be set, are (in order): "font-style font-variant font-weight font-size/line-height font-family"
        if self.__individual_properties is not None:
            return self.__individual_properties

        self.__individual_properties = [
            ShorthandPropertyPart("font-style", False),
            ShorthandPropertyPart("font-variant", False),
            ShorthandPropertyPart("font-weight", False),
            ShorthandPropertyPart("font-size", True),
            ShorthandPropertyPart("line-height", False),
            ShorthandPropertyPart("font-family", True),
        ]
        return self.__individual_properties

    @staticmethod
    def try_create_from_system_font(cssValue: CssValue) -> CssDeclarationCollection:
        # At the moment we just recognize these values, but don't do anything with the font.
        if (cssValue.equals(CssValue.caption()) or cssValue.equals(CssValue.icon())
                or cssValue.equals(CssValue.menu()) or cssValue.equals(CssValue.message_box())
                or cssValue.equals(CssValue.small_caption()) or cssValue.equals(CssValue.status_bar())):
            return CssDeclarationCollection.Empty

        return None