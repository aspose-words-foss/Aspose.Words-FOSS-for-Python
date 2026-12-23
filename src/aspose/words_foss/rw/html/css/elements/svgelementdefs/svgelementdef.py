from __future__ import annotations
import re

from aspose.words_foss.rw.html.css.elements.elementdef import ElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.common import w3cnamespaces
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.rules.values.cssnumbervalue import CssNumberValue
    from aspose.words_foss.rw.html.css.parser.cssparser import CssParser
    from aspose.words_foss.rw.html.css.properties.csspropertydeffactory import get_individual_property_def
    from aspose.words_foss.rw.html.css.properties.csspropertydeffactory import get_property_def
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CssIdentifierValue = _lazy_import(globals(), 'CssIdentifierValue', 'aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue', 'CssIdentifierValue')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssNumberValue = _lazy_import(globals(), 'CssNumberValue', 'aspose.words_foss.rw.html.css.rules.values.cssnumbervalue', 'CssNumberValue')
    CssParser = _lazy_import(globals(), 'CssParser', 'aspose.words_foss.rw.html.css.parser.cssparser', 'CssParser')
    get_individual_property_def = _lazy_import(globals(), 'get_individual_property_def', 'aspose.words_foss.rw.html.css.properties.csspropertydeffactory', 'get_individual_property_def')
    get_property_def = _lazy_import(globals(), 'get_property_def', 'aspose.words_foss.rw.html.css.properties.csspropertydeffactory', 'get_property_def')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class SvgElementDef(ElementDef):
    __styling_attribute_names: list[str] = [
    'height', 'width', 'font', 'font-size', 'font-size-adjust', 'font-stretch', 'font-style',
    'font-variant', 'font-weight', 'direction', 'letter-spacing', 'unicode-bidi', 'word-spacing',
    'clip', 'color', 'cursor', 'display', 'overflow', 'visibility', 'clip-path', 'clip-rule',
    'mask', 'opacity', 'enable-background', 'filter', 'flood-color', 'flood-opacity',
    'lighting-color', 'stop-color', 'stop-opacity', 'pointer-events', 'color-interpolation',
    'color-interpolation-filters', 'color-profile', 'color-rendering', 'fill', 'fill-opacity',
    'fill-rule', 'image-rendering', 'marker', 'marker-end', 'marker-mid', 'marker-start',
    'shape-rendering', 'stroke', 'stroke-dashoffset', 'stroke-linecap', 'stroke-linejoin',
    'stroke-miterlimit', 'stroke-opacity', 'stroke-width', 'text-rendering', 'alignment-baseline',
    'baseline-shift', 'dominant-baseline', 'glyph-orientation-horizontal',
    'glyph-orientation-vertical', 'kerning', 'text-anchor', 'writing-mode',
]

    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:

        SvgElementDef.handle_font_family_property(element, cssDeclarations)
        SvgElementDef.handle_text_decoration_property(element, cssDeclarations)
        SvgElementDef.handle_stroke_dasharray_property(element, cssDeclarations)
        SvgElementDef.handle_simple_value_attributes(element, cssDeclarations)

    @staticmethod
    def get_non_whitespace_substrings(value: str, *separators: str) -> list[str]:

        sub_value_list: list[str] = []
        parts: list[str] = []
        current: list[str] = []
        for ch in value:
            is_separator = (ch in separators) if separators else ch.isspace()
            if is_separator:
                parts.append("".join(current))
                current = []
            else:
                current.append(ch)
        parts.append("".join(current))

        for sub_value in parts:
            trimmed_sub_value = sub_value.strip()
            if trimmed_sub_value:
                sub_value_list.append(trimmed_sub_value)

        return sub_value_list

    @staticmethod
    def handle_font_family_property(element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        value = element.get_attribute_value("font-family")
        if value is None or not stringutil.has_chars(value.strip()):
            return

        css_value_collection = CssValueList()
        for font_name in SvgElementDef.get_non_whitespace_substrings(value, ","):
            # WORDSNET-17895 Replace first pair of inner quotes to support for quoted family names
            # if the passed string complies with requirements.
            # The requirements are different from one browser to another. Here is the rules of IE.
            unquoted_font_name = (
                re.sub("^[\"']|[\"']$", "", font_name)
                if re.search("^([\"'])([^\"'\\s])+?(.)*$", font_name)
                else font_name
            )

            if css_value_collection.count > 0:
                css_value_collection.add(CssValue.comma())
            css_value_collection.add(CssValue.create_font_family_value(unquoted_font_name))

        property_def = get_individual_property_def("font-family")
        declarations = property_def.create_declarations(css_value_collection, False, False)

        if declarations is None:
            return

        cssDeclarations.add_or_replace(declarations)

    @staticmethod
    def handle_simple_value_attributes(element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        for attribute_name in SvgElementDef.__styling_attribute_names:
            value = element.get_attribute_value(attribute_name)
            if value is None or not stringutil.has_chars(value.strip()):
                continue

            css_value = CssParser.parse_value(value)
            if css_value is None:
                continue

            if (css_value.value_type == CssValueType.Number) and (
                attribute_name == "width"
                or attribute_name == "height"
                or attribute_name == "font-size"
                or attribute_name == "letter-spacing"
            ):
                css_value = CssLengthValue(css_value.double_value, CssUnit.Px)

            property_def = get_property_def(attribute_name)
            declarations = property_def.create_declarations(css_value, False, False)
            if declarations is not None:
                cssDeclarations.add_or_replace(declarations)

    @staticmethod
    def handle_stroke_dasharray_property(element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        value = element.get_attribute_value("stroke-dasharray")
        if value is None or not stringutil.has_chars(value.strip()):
            return

        css_value_collection = CssValueList()
        for dash_length_string in SvgElementDef.get_non_whitespace_substrings(value, ",", " "):
            dash_length = formatterpal.parse_double(dash_length_string)
            css_value_collection.add(CssNumberValue(dash_length))

        property_def = get_individual_property_def("stroke-dasharray")
        declarations = property_def.create_declarations(css_value_collection, False, False)

        if declarations is None:
            return

        cssDeclarations.add_or_replace(declarations)

    @staticmethod
    def handle_text_decoration_property(element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        value = element.get_attribute_value("text-decoration")
        if value is None or not stringutil.has_chars(value.strip()):
            return

        css_value_collection = CssValueList()
        for decoration_value in SvgElementDef.get_non_whitespace_substrings(value, " "):
            css_value_collection.add(CssIdentifierValue(decoration_value))

        property_def = get_individual_property_def("text-decoration")
        declarations = property_def.create_declarations(css_value_collection, False, False)

        if declarations is None:
            return

        cssDeclarations.add_or_replace(declarations)