from __future__ import annotations

from abc import ABC, abstractmethod
from typing import overload

from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import nullableboolutil
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssbackgroundcolor import CssBackgroundColor
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.csstextdecoration import CssTextDecoration
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssverticalalign import CssVerticalAlign
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.text.runverticalalignment import RunVerticalAlignment
    from aspose.words_foss.model.styles.style import Style
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    nullableboolutil = _lazy_import(globals(), 'nullableboolutil', 'aspose.foundation.base', 'nullableboolutil')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    CssBackgroundColor = _lazy_import(globals(), 'CssBackgroundColor', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssbackgroundcolor', 'CssBackgroundColor')
    CssBorder = _lazy_import(globals(), 'CssBorder', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder', 'CssBorder')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    CssVerticalAlign = _lazy_import(globals(), 'CssVerticalAlign', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssverticalalign', 'CssVerticalAlign')
    RunVerticalAlignment = _lazy_import(globals(), 'RunVerticalAlignment', 'aspose.words_foss.model.text.runverticalalignment', 'RunVerticalAlignment')


class FontFormatter(ABC):
    def __init__(self, applyOverridableStyles: bool) -> None:
        self.__apply_overridable_styles: bool = applyOverridableStyles

    @staticmethod
    def apply_background_color(font: Font, backgroundColor: CssBackgroundColor) -> None:
        backgroundColor.to_shading(font.parent)

    @staticmethod
    def apply_border(font: Font, border: CssBorder) -> None:
        if not border.is_undefined:
            border.to_model_border(font.border)

    @staticmethod
    def apply_color(font: Font, declarations: CssDeclarationCollection) -> None:
        color = declarations.get_color("color")
        if color is not None:
            font.color_internal = color

    @staticmethod
    def apply_declarations(font: Font, declarations: CssDeclarationCollection) -> None:
        FontFormatter.apply_color(font, declarations)
        FontFormatter.apply_display(font, declarations)
        FontFormatter.apply_font_style(font, declarations)
        FontFormatter.apply_font_variant(font, declarations)
        FontFormatter.apply_font_weight(font, declarations)
        FontFormatter.apply_letter_spacing(font, declarations)
        FontFormatter.apply_text_transform(font, declarations)
        FontFormatter.apply_visibility(font, declarations)

    @staticmethod
    def apply_display(font: Font, declarations: CssDeclarationCollection) -> None:
        display_declaration = declarations["display"]
        if display_declaration is None:
            return

        css_value = display_declaration.value.first_value

        # According to the specification, if 'display:none' is declared for an element, all the child elements
        # should be hidden, no matter what 'display' property value they have. This behavior cannot be implemented
        # using the IFontApplicable mechanism; it is implemented in DocumentStyleResolver class.
        # But this function is used when we create document styles based on CSS rules declared in a HTML document.
        if css_value.equals(CssValue.none()):
            font.hidden = True

    @staticmethod
    def apply_font_style(font: Font, declarations: CssDeclarationCollection) -> None:
        is_italic = cssutil.is_italic_font(declarations, "font-style")
        if nullableboolutil.has_value(is_italic):
            font.italic = is_italic == NullableBool.True_
            font.italic_bi = is_italic == NullableBool.True_

    @staticmethod
    def apply_font_variant(font: Font, declarations: CssDeclarationCollection) -> None:
        declaration = declarations["font-variant"]
        if declaration is None:
            return

        css_value = declaration.value.first_value

        font.small_caps = css_value.equals(CssValue.small_caps())

    @staticmethod
    def apply_font_weight(font: Font, declarations: CssDeclarationCollection) -> None:
        is_bold = cssutil.is_bold_font(declarations, "font-weight")
        if nullableboolutil.has_value(is_bold):
            font.bold = is_bold == NullableBool.True_
            font.bold_bi = is_bold == NullableBool.True_

    @staticmethod
    def apply_letter_spacing(font: Font, declarations: CssDeclarationCollection) -> None:
        declaration = declarations["letter-spacing"]
        if declaration is None:
            return

        css_value = declaration.value.first_value

        # Default is 0. Can be negative.
        spacing = 0.0 if css_value.equals(CssValue.normal()) else cssutil.length_to_point(css_value)
        if not mathutil.is_min_value(spacing):
            font.spacing = spacing

    @overload
    def apply_special_formatting(self, font: Font, declarations: CssDeclarationCollection, textDecoration: CssTextDecoration, isInsideHtmlParagraph: bool, /) -> None: ...
    @overload
    def apply_special_formatting(self, font: Font, styleType: StyleType, declarations: CssDeclarationCollection, /) -> None: ...
    @abstractmethod
    def apply_special_formatting(self, font: Font, declarations: CssDeclarationCollection | StyleType, textDecoration: CssTextDecoration | CssDeclarationCollection, isInsideHtmlParagraph: bool = ..., /) -> None:
        raise NotImplementedError

    @staticmethod
    def apply_text_transform(font: Font, declarations: CssDeclarationCollection) -> None:
        declaration = declarations["text-transform"]
        if declaration is None:
            return

        css_value = declaration.value.first_value

        font.all_caps = css_value.equals(CssValue.upper_case())

    @staticmethod
    def apply_vertical_align(font: Font, verticalAlign: CssVerticalAlign) -> None:
        vertical_align_value = verticalAlign.vertical_align_value
        if vertical_align_value is None:
            return

        css_value = vertical_align_value.first_value
        if css_value.value_type == CssValueType.Identifier:
            if css_value.equals(CssValue.sub()):
                font.vertical_alignment = RunVerticalAlignment.Subscript
            elif css_value.equals(CssValue.super()):
                font.vertical_alignment = RunVerticalAlignment.Superscript
            elif css_value.equals(CssValue.baseline()):
                font.vertical_alignment = RunVerticalAlignment.Baseline
        else:
            length = cssutil.length_to_point(css_value)
            if not mathutil.is_min_value(length):
                font.position = length

    @staticmethod
    def apply_visibility(font: Font, declarations: CssDeclarationCollection) -> None:
        declaration = declarations["vertical-align"]
        if declaration is None:
            return

        css_value = declaration.value.first_value

        if css_value.equals(CssValue.hidden()) or css_value.equals(CssValue.collapse()):
            font.hidden = True

    @overload
    def format(self, font: Font, cssStyleTracker: CssStyleTracker, /) -> None: ...
    @overload
    def format(self, font: Font, styleType: StyleType, declarations: CssDeclarationCollection, /) -> None: ...
    def format(self, font: Font, cssStyleTracker: CssStyleTracker | StyleType, declarations: CssDeclarationCollection = ..., /) -> None:
        if isinstance(cssStyleTracker, StyleType):
            style_type = cssStyleTracker
            FontFormatter.apply_declarations(font, declarations)
            FontFormatter.apply_border(font, CssBorder.create_box_border(declarations))
            FontFormatter.apply_vertical_align(font, CssVerticalAlign(declarations))
            FontFormatter.apply_background_color(font, CssBackgroundColor(declarations))
            self.apply_special_formatting(font, style_type, declarations)
            return

        tracker = cssStyleTracker
        decls = tracker.element_declarations
        text_decoration = tracker.text_decoration

        # WORDSNET-27579: an element mapped to a built-in character style must not get user-agent default
        # formatting in the "use builder formatting" mode, because it would override the character style.
        if not self.__apply_overridable_styles:
            overridable_properties = FontFormatter.get_overridable_properties(font.style, tracker)
            decls = decls.without_user_agent_declarations(overridable_properties)

            # This removes underline from hyperlinks.
            if arrayutil.contains(overridable_properties, "text-decoration"):
                text_decoration = text_decoration.without_underline()

        FontFormatter.apply_declarations(font, decls)

        FontFormatter.apply_border(font, tracker.inline_border)
        FontFormatter.apply_vertical_align(font, tracker.sub_sup_script)
        FontFormatter.apply_background_color(font, CssBackgroundColor(tracker.background.get_font_background_color()))

        # Apply 'lang' attribute values.
        font.locale_id = tracker.locale_id
        font.locale_id_bi = tracker.locale_id_bi
        font.locale_id_far_east = tracker.locale_id_far_east

        parent_block = tracker.current_element_info.ParentBlockElement
        is_inside_html_paragraph = (parent_block is not None) and (parent_block.Element.element_name == "p")

        self.apply_special_formatting(font, decls, text_decoration, is_inside_html_paragraph)

    @staticmethod
    def get_overridable_properties(fontStyle: Style, styleTracker: CssStyleTracker) -> list[str]:
        # MS Word propagates character styles to inner inline elements, so look up the HTML tree
        # for the element that applies the character style.
        element_name = styleTracker.find_nearest_inline_overridable_parent_element()

        if element_name == "a":
            if fontStyle.style_identifier == StyleIdentifier.Hyperlink:
                # "Hyperlink" text is blue and underlined by default.
                return ["color", "text-decoration"]
        elif element_name == "strong":
            if fontStyle.style_identifier == StyleIdentifier.Strong:
                # "Strong" text is bold by default.
                return ["font-weight"]
        elif element_name == "em":
            if fontStyle.style_identifier == StyleIdentifier.Emphasis:
                # "Emphasis" text is italic by default.
                return ["font-style"]
        return arrayutil.EmptyStringArray