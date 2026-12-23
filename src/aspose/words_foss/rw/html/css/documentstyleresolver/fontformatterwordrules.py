from __future__ import annotations

from typing import overload

from aspose.foundation.base.language import Language
from aspose.words_foss.rw.html.css.documentstyleresolver.fontformatter import FontFormatter
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.text.texteffect import TextEffect
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.common import formatterpal
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.formatting.charactercategory import CharacterCategory
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssbackgroundcolor import CssBackgroundColor
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.csstextdecoration import CssTextDecoration
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csstextdecorationpropertyvalue import CssTextDecorationPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.model.fonts.documentfontprovider import DocumentFontProvider
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.model.formatting import fontattr
else:
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    CharacterCategory = _lazy_import(globals(), 'CharacterCategory', 'aspose.words_foss.model.formatting.charactercategory', 'CharacterCategory')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    CssBackgroundColor = _lazy_import(globals(), 'CssBackgroundColor', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssbackgroundcolor', 'CssBackgroundColor')
    CssBorder = _lazy_import(globals(), 'CssBorder', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder', 'CssBorder')
    CssTextDecorationPropertyValue = _lazy_import(globals(), 'CssTextDecorationPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csstextdecorationpropertyvalue', 'CssTextDecorationPropertyValue')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')


class FontFormatterWordRules(FontFormatter):
    def __init__(self, fontProvider: DocumentFontProvider, isLoadingHtmlAltChunk: bool) -> None:
        super().__init__(False)
        self.__font_provider: DocumentFontProvider = fontProvider
        self.__is_loading_html_alt_chunk: bool = isLoadingHtmlAltChunk

    @staticmethod
    def apply_background_color(font: Font, declarations: CssDeclarationCollection) -> None:
        background_color = CssBackgroundColor(declarations)
        background_color.to_shading(font.parent)

    @staticmethod
    def apply_border(font: Font, declarations: CssDeclarationCollection) -> None:
        # Only top border seems to be taken into account by MS Word.
        top_border = CssBorder.create_border(declarations, BorderType.Top, False)
        if top_border.is_undefined:
            return

        top_border.to_model_border(font.border)

    def apply_declarations(self, font: Font, declarations: CssDeclarationCollection, isInsideHtmlParagraph: bool, applyCharacterCategoryHint: bool, applyNoneTextDecoration: bool) -> None:
        FontFormatterWordRules.apply_font_size(font, declarations)
        if self.__is_loading_html_alt_chunk:
            self.apply_font_family(font, declarations, isInsideHtmlParagraph, applyCharacterCategoryHint)
        else:
            self.apply_mso_font_family(font, declarations, applyCharacterCategoryHint)
            FontFormatterWordRules.apply_mso_language(font, declarations)
        FontFormatterWordRules.apply_border(font, declarations)
        FontFormatterWordRules.apply_background_color(font, declarations)
        FontFormatterWordRules.apply_text_decoration(font, declarations, applyNoneTextDecoration)

    def apply_font_family(self, font: Font, declarations: CssDeclarationCollection, isInsideHtmlParagraph: bool, applyCharacterCategoryHint: bool) -> None:
        # Mimics observable behavior of MS Word for text imported from elements other than <p>.
        if not isInsideHtmlParagraph:
            font.name_far_east = "Times New Roman"

        # We don't support @font-face rules when loading HTML with MS Word rules.
        font_name = declarations.get_font_name(..., None, self.__font_provider)
        if stringutil.has_chars(font_name):
            font.name_ascii = font_name
            font.name_other = font_name

            # WORDSNET-21707 MS Word sets complex script language if the corresponding font family supports it.
            tt_font = self.__font_provider.get_tt_font(font_name, FontStyle.Regular)
            if (tt_font is not None) and tt_font.unicode_ranges.is_complex_script_supported():
                font.name_bi = font_name

            if applyCharacterCategoryHint:
                font.parent.set_run_attr(fontattr.CharacterCategoryHint, CharacterCategory.Ascii)

    @staticmethod
    def apply_font_size(font: Font, declarations: CssDeclarationCollection) -> None:
        font_size_declaration = declarations["font-size"]
        if font_size_declaration is None:
            return

        font_size = cssutil.length_to_point(font_size_declaration.value)
        if mathutil.is_min_value(font_size):
            return

        font.size = font_size
        font.size_bi = font_size

    def apply_mso_font_family(self, font: Font, declarations: CssDeclarationCollection, applyCharacterCategoryHint: bool) -> None:
        mso_ascii_font_family = declarations.get_identifier("mso-ascii-font-family")
        if stringutil.has_chars(mso_ascii_font_family):
            font.name_ascii = mso_ascii_font_family

        mso_far_east_font_family = declarations.get_identifier("mso-fareast-font-family")
        if stringutil.has_chars(mso_far_east_font_family):
            font.name_far_east = mso_far_east_font_family

        mso_hansi_font_family = declarations.get_identifier("mso-hansi-font-family")
        if stringutil.has_chars(mso_hansi_font_family):
            font.name_other = mso_hansi_font_family

        mso_bidi_font_family = declarations.get_identifier("mso-bidi-font-family")
        if stringutil.has_chars(mso_bidi_font_family):
            font.name_bi = mso_bidi_font_family

        font_name = declarations.get_font_name(..., None, self.__font_provider)
        if stringutil.has_chars(font_name):
            if not stringutil.has_chars(mso_ascii_font_family):
                font.name_ascii = font_name

            if not stringutil.has_chars(mso_hansi_font_family):
                font.name_other = font_name

            # WORDSNET-21707 MS Word sets complex script language if the corresponding font family supports it.
            tt_font = self.__font_provider.get_tt_font(font_name, FontStyle.Regular)
            if ((tt_font is not None) and
                    tt_font.unicode_ranges.is_complex_script_supported() and
                    not stringutil.has_chars(mso_bidi_font_family)):
                font.name_bi = font_name

            if applyCharacterCategoryHint:
                font.parent.set_run_attr(fontattr.CharacterCategoryHint, CharacterCategory.Ascii)

        # Applying theme fonts. Theme fonts may override the font families previously set.
        FontFormatterWordRules.apply_theme_font(font, declarations, "mso-ascii-theme-font", fontattr.NameAscii)
        FontFormatterWordRules.apply_theme_font(font, declarations, "mso-hansi-theme-font", fontattr.NameOther)
        FontFormatterWordRules.apply_theme_font(font, declarations, "mso-fareast-theme-font", fontattr.NameFarEast)
        FontFormatterWordRules.apply_theme_font(font, declarations, "mso-bidi-theme-font", fontattr.NameBi)

    @staticmethod
    def apply_mso_language(font: Font, declarations: CssDeclarationCollection) -> None:
        ansi_language_declaration = declarations["mso-ansi-language"]
        if (ansi_language_declaration is not None) and (ansi_language_declaration.value.count == 1):
            font.locale_id = FontFormatterWordRules.parse_mso_locale_id(ansi_language_declaration.value.first_value)

        fareast_language_declaration = declarations["mso-fareast-language"]
        if (fareast_language_declaration is not None) and (fareast_language_declaration.value.count == 1):
            font.locale_id_far_east = FontFormatterWordRules.parse_mso_locale_id(fareast_language_declaration.value.first_value)

        bidi_language_declaration = declarations["mso-bidi-language"]
        if (bidi_language_declaration is not None) and (bidi_language_declaration.value.count == 1):
            font.locale_id_bi = FontFormatterWordRules.parse_mso_locale_id(bidi_language_declaration.value.first_value)

    @staticmethod
    def apply_propagated_text_decoration(font: Font, textDecoration: CssTextDecoration) -> None:
        if textDecoration.underline != NullableBool.NotDefined:
            font.underline = Underline.Single if textDecoration.underline == NullableBool.True_ else Underline.None_

        if textDecoration.strike_through != NullableBool.NotDefined:
            font.strike_through = textDecoration.strike_through == NullableBool.True_

    @overload
    def apply_special_formatting(self, font: Font, declarations: CssDeclarationCollection, textDecoration: CssTextDecoration, isInsideHtmlParagraph: bool, /) -> None: ...
    @overload
    def apply_special_formatting(self, font: Font, styleType: StyleType, declarations: CssDeclarationCollection, /) -> None: ...
    def apply_special_formatting(self, font: Font, declarations: CssDeclarationCollection | StyleType, textDecoration: CssTextDecoration | CssDeclarationCollection, isInsideHtmlParagraph: bool = ..., /) -> None:
        if isinstance(declarations, StyleType):
            # The style form: the style type arrives in the first declarations slot,
            # the collection in the textDecoration slot.
            style_type = declarations
            style_declarations = textDecoration

            # In MS Word, 'text-decoration: none' is applied to characters styles only.
            apply_none_text_decoration = style_type == StyleType.Character

            # For some reason, MS Word applies character category hint to styles.
            # We mimic this behavior when loading altChunks.
            self.apply_declarations(font, style_declarations, True, self.__is_loading_html_alt_chunk, apply_none_text_decoration)
            return

        self.apply_declarations(font, declarations, isInsideHtmlParagraph, False, True)
        FontFormatterWordRules.apply_propagated_text_decoration(font, textDecoration)

    @staticmethod
    def apply_text_decoration(font: Font, declarations: CssDeclarationCollection, applyNoneTextDecoration: bool) -> None:

        text_decoration_declaration = declarations["text-decoration"]
        if text_decoration_declaration is None:
            return

        text_declaration_value = text_decoration_declaration.value
        if not isinstance(text_declaration_value, CssTextDecorationPropertyValue):
            return

        if text_declaration_value.is_none:
            if applyNoneTextDecoration:
                font.strike_through = False
                font.underline = Underline.None_
                font.double_strike_through = False
                font.text_effect = TextEffect.None_
        else:
            if text_declaration_value.is_line_through:
                font.strike_through = True
            if text_declaration_value.is_underline:
                font.underline = Underline.Single

    @staticmethod
    def apply_theme_font(font: Font, declarations: CssDeclarationCollection, propertyName: str, fontAttr: int) -> None:
        theme_font_identifier = declarations.get_identifier(propertyName)
        if not stringutil.has_chars(theme_font_identifier):
            return

        theme_font_core = FontFormatterWordRules.parse_mso_theme_font_identifier(theme_font_identifier)
        if theme_font_core == ThemeFontCore.None_:
            return

        font.parent.set_run_attr(fontAttr, ComplexFontName.from_theme(theme_font_core))

    @staticmethod
    def parse_mso_locale_id(cssValue: CssValue) -> int:
        # The language tag may be in a hexadecimal form (for example `mso-ansi-language:#0471`).
        if cssValue.value_type == CssValueType.Hash:
            hash_text = cssValue.text
            utf16_length = len(hash_text.encode("utf-16-le", "surrogatepass")) // 2
            if utf16_length == 4:
                locale_id = formatterpal.try_parse_hex(hash_text)
                # Note that the condition also covers the case where parsing fails and returns int.MinValue.
                if (locale_id >= 0) and (locale_id <= 0xFFFF):
                    return locale_id
        elif cssValue.value_type == CssValueType.Identifier:
            # MS Word has some limitations and slightly different behavior during resolving locale ID.
            # Currently, we use the old dictionary from the built-in locale converter.
            return localeconverter.wml_tag_to_locale(cssValue.value)

        return int(Language.InvariantCulture)

    @staticmethod
    def parse_mso_theme_font_identifier(themeFont: str) -> ThemeFontCore:
        # For values 'major-latin' and 'minor-latin' MS Word sets w:asciiTheme="majorHAnsi" and
        # w:asciiTheme="minorHAnsi" respectively. We follow this behavior.
        theme_font_lower = themeFont.lower()
        if theme_font_lower == "minor-latin":
            return ThemeFontCore.MinorHAnsi
        if theme_font_lower == "minor-bidi":
            return ThemeFontCore.MinorBidi
        if theme_font_lower == "minor-fareast":
            return ThemeFontCore.MinorEastAsia
        if theme_font_lower == "major-latin":
            return ThemeFontCore.MajorHAnsi
        if theme_font_lower == "major-bidi":
            return ThemeFontCore.MajorBidi
        if theme_font_lower == "major-fareast":
            return ThemeFontCore.MajorEastAsia
        return ThemeFontCore.None_