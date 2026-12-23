from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.documentstyleresolver.fontformatter import FontFormatter
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssfontfaceprovider import CssFontFaceProvider
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.csstextdecoration import CssTextDecoration
    from aspose.words_foss.model.fonts.documentfontprovider import DocumentFontProvider
    from aspose.words_foss.model.text.font import Font
else:
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class FontFormatterHtmlRules(FontFormatter):
    def __init__(self, applyUserAgentStyles: bool, cssFontFaceProvider: CssFontFaceProvider, fontProvider: DocumentFontProvider) -> None:
        super().__init__(applyUserAgentStyles)
        self.__apply_user_agent_styles: bool = applyUserAgentStyles
        self.__css_font_face_provider: CssFontFaceProvider = cssFontFaceProvider
        self.__font_provider: DocumentFontProvider = fontProvider

    def apply_font_family(self, font: Font, declarations: CssDeclarationCollection) -> None:
        original_font_name = declarations.get_string(htmlconstants.OriginalFontFamily)
        if stringutil.has_chars(original_font_name):
            # The original font name might have been changed during export to HTML. Here we restore it.
            font.name = original_font_name
            return

        font_name = declarations.get_font_name(self.__css_font_face_provider, self.__font_provider)
        if stringutil.has_chars(font_name):
            font.name = font_name

    def apply_font_size(self, font: Font, declarations: CssDeclarationCollection) -> None:
        should_apply_size = False

        font_size_declaration = declarations["font-size"]
        if font_size_declaration is not None:
            should_apply_size = True

        if font_size_declaration is not None:
            font_size = cssutil.length_to_point(font_size_declaration.value)
        else:
            font_size = cssutil.DefaultFontSize
        if mathutil.is_min_value(font_size):
            return

        # The 'vertical-align' CSS property is translated to Font.Subscript or Font.Superscript.
        # In MS Word, text with Font.Subscript or Font.Superscript property set is rendered in smaller font
        # than specified, but in HTML the 'vertical-align' property does not affect the font size.
        # To compensate the font size reduction in MS Word we increase the font size specified in HTML.
        # This behavior is optional, however. When <sub> or <sup> elements are processed with formatting specified
        # in document builder, the font size of text imported from these elements is not changed.
        if self.__apply_user_agent_styles:
            vertical_align_declaration = declarations["vertical-align"]
            if vertical_align_declaration is not None and (
                vertical_align_declaration.value.equals(CssValue.sub())
                or vertical_align_declaration.value.equals(CssValue.super())
            ):
                # In MS Word, text with Font.Subscript or Font.Superscript property set is rendered in 2/3
                # of its specified size. To compensate the font size reduction we increase the font size
                # specified in HTML by 3/2 = 1.5
                sub_sup_font_scale = 1.5
                font_size *= sub_sup_font_scale
                should_apply_size = True

        # We apply font size either if it is declared explicitly (there is a 'font-size' declaration in CSS style)
        # or if font is sub/superscript and should be scaled.
        if should_apply_size:
            font.size = font_size
            font.size_bi = font_size

    @overload
    def apply_special_formatting(self, font: Font, declarations: CssDeclarationCollection, textDecoration: CssTextDecoration, isInsideHtmlParagraph: bool, /) -> None: ...
    @overload
    def apply_special_formatting(self, font: Font, styleType: StyleType, declarations: CssDeclarationCollection, /) -> None: ...
    def apply_special_formatting(self, font: Font, declarations: CssDeclarationCollection | StyleType, textDecoration: CssTextDecoration | CssDeclarationCollection, isInsideHtmlParagraph: bool = ..., /) -> None:
        if isinstance(declarations, StyleType):
            # The (font, styleType, declarations) overload: the declarations arrive third.
            style_declarations = textDecoration
            self.apply_font_size(font, style_declarations)
            self.apply_font_family(font, style_declarations)

            # WORDSNET-9025 'text-decoration' is not translated to style formatting. 'text-decoration' corresponds
            # to font Underline and StrikeThrough properties in AW document model. However, 'text-decoration' always specifies
            # the full set of decorations applied to text. For example, 'text-decoration:underline' means not only that text
            # is to be underlined, but also that the text has no line through it (has no decoration other than 'underline').
            # As a result, it is impossible in CSS to combine text decorations that come from CSS classes and from inline
            # style but it is possible in AW model. To match CSS rules we have to prevent combination of text decorations
            # in AW model, that is why we do not translate 'text-decoration' to AW styles. Text decorations are always imported
            # as direct formatting, and it is the only source of them in the result AW model.
            #
            # We have to clear corresponding properties out of the style's font formatting, because we might be applying
            # formatting to a built-in style that has text decoration applied by default (for example, the 'Hyperlink' style).
            self.clear_text_decoration(font)
            return

        # Default HTML font size is different from default AW font size, so we need to set it explicitly.
        # Note that we don't apply this to styles.
        if self.__apply_user_agent_styles:
            font.size = 12.0
            font.size_bi = 12.0

        self.apply_font_size(font, declarations)
        self.apply_font_family(font, declarations)

        self.apply_text_decoration(font, textDecoration)

    @staticmethod
    def apply_text_decoration(font: Font, textDecoration: CssTextDecoration) -> None:
        if textDecoration.strike_through == NullableBool.True_:
            font.strike_through = True
        if textDecoration.underline == NullableBool.True_:
            font.underline = Underline.Single
            if textDecoration.underline_color is not None:
                font.underline_color_internal = textDecoration.underline_color

    @staticmethod
    def clear_text_decoration(font: Font) -> None:
        font.parent.remove_run_attr(fontattr.Underline)
        font.parent.remove_run_attr(fontattr.UnderlineColor)
        font.parent.remove_run_attr(fontattr.StrikeThrough)