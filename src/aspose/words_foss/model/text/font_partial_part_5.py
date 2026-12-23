from __future__ import annotations
from aspose.foundation.base.language import Language
from aspose.words_foss.model.text.run import Run
from aspose.foundation import _fast_paths
from aspose.words_foss import _conversion_cache
from aspose.words_foss.model.document.revisionsview import RevisionsView
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.foundation.bidi import unicodeutil
    from aspose.foundation.bidi.unicodeblocks import UnicodeBlocks
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.words_foss.model.formatting.charactercategory import CharacterCategory
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text.runverticalalignment import RunVerticalAlignment
    from aspose.words_foss.model.themes.themefont import ThemeFont
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    unicodeutil = _lazy_import(globals(), 'unicodeutil', 'aspose.foundation.bidi', 'unicodeutil')
    UnicodeBlocks = _lazy_import(globals(), 'UnicodeBlocks', 'aspose.foundation.bidi.unicodeblocks', 'UnicodeBlocks')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    CharacterCategory = _lazy_import(globals(), 'CharacterCategory', 'aspose.words_foss.model.formatting.charactercategory', 'CharacterCategory')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    RunVerticalAlignment = _lazy_import(globals(), 'RunVerticalAlignment', 'aspose.words_foss.model.text.runverticalalignment', 'RunVerticalAlignment')


class Font_partial_part_5:
    @property
    def character_category_hint(self) -> CharacterCategory:
        return CharacterCategory(self.fetch_attr(fontattr.CharacterCategoryHint))

    @property
    def font_style(self) -> FontStyle:
        result = FontStyle.Regular
        if self.bold:
            result |= FontStyle.Bold
        if self.italic:
            result |= FontStyle.Italic
        return result

    def get_actual_size(self, isIgnoreSmallCaps: bool) -> float:
        from aspose.words_foss.model.text.font import Font

        result = self.size
        if not isIgnoreSmallCaps and self.small_caps:
            result *= Font._Font__small_caps_size_factor
        if self.subscript or self.superscript:
            result *= Font._Font__subscript_size_factor
        return float(result)

    def get_character_category(self) -> CharacterCategory:
        c = _conversion_cache.CURRENT.get()
        run = self.parent_run if c is not None and _fast_paths.ENABLED else None
        if run is None or not run.text:
            return self._get_character_category_port()
        ctx = c.inline_ctx.get(id(run))
        if ctx is None:  # why: the run's formatting context is built by its first inherited lookup
            from aspose.words_foss.model.text import inlinehelper

            inlinehelper.fetch_inherited_attr(run, fontattr.ComplexScript)
            ctx = c.inline_ctx.get(id(run))
            if ctx is None:
                return self._get_character_category_port()
        font_doc = self._Font__doc
        doc = font_doc.fetch_document_or_glossary_main() if font_doc is not None else None
        view = doc.revisions_view if doc is not None else RevisionsView.Original
        parent = self._Font__parent
        key = (id(ctx[-1]), id(font_doc), view, run.text[0], run.run_pr[fontattr.CharacterCategoryHint],
               parent.get_direct_run_attr(fontattr.ComplexScript), parent.get_direct_run_attr(fontattr.Bidi),
               parent.get_direct_run_attr(fontattr.NameAscii, view), parent.get_direct_run_attr(fontattr.NameOther, view),
               parent.get_direct_run_attr(fontattr.NameFarEast, view),
               parent.get_direct_run_attr(fontattr.LocaleIdFarEast, view))
        try:
            value = c.char_category.get(key, _conversion_cache.MISS)
        except TypeError:  # why: a direct value that is not hashable
            return self._get_character_category_port()
        if value is _conversion_cache.MISS:
            value = c.char_category[key] = self._get_character_category_port()
            c.hold(font_doc)
        return value

    def _get_character_category_port(self) -> CharacterCategory:
        run = self.parent_run
        if run is None or not stringutil.has_chars(run.text):
            return CharacterCategory.Ascii

        if self.complex_script or self.bidi:
            return CharacterCategory.ComplexScript

        # Special case from spec.
        if self.name_ascii == self.name_other and self.name_far_east == "Times New Roman":
            return CharacterCategory.Ascii

        hint_value = run.run_pr[fontattr.CharacterCategoryHint]
        hint = CharacterCategory(hint_value) if hint_value is not None else CharacterCategory.Other
        lang_east_asia = self.locale_id_far_east

        ch = ord(run.text[0])
        if ch > 0xFFFF:
            ch = 0xD800 + ((ch - 0x10000) >> 10)
        block = unicodeutil.get_unicode_block(ch)

        if (block == UnicodeBlocks.BasicLatin or block == UnicodeBlocks.ArabicPresentationFormsA
                or block == UnicodeBlocks.ArabicPresentationFormsB or block == UnicodeBlocks.Hebrew
                or block == UnicodeBlocks.Arabic or block == UnicodeBlocks.Syriac
                or block == UnicodeBlocks.ArabicSupplement or block == UnicodeBlocks.Thaana
                or (block == UnicodeBlocks.AlphabeticPresentationForms and ch >= 0xfb1d)):
            return CharacterCategory.Ascii

        if (hint == CharacterCategory.FarEast and block == UnicodeBlocks.Latin1Supplement
                and (ch == 0x00a1 or ch == 0x00a4 or ch == 0x00a7 or ch == 0x00a8 or ch == 0x00aa
                     or ch == 0x00ad or ch == 0x00af or ch == 0x00d7 or ch == 0x00f7
                     or (ch >= 0x00b0 and ch <= 0x00b4)
                     or (ch >= 0x00b6 and ch <= 0x00ba)
                     or (ch >= 0x00bc and ch <= 0x00bf))):
            return CharacterCategory.FarEast

        if (hint == CharacterCategory.FarEast
                and (lang_east_asia == Language.ChineseTraditional
                     or lang_east_asia == Language.ChineseSimplified)
                and (block == UnicodeBlocks.LatinExtendedAdditional
                     or (block == UnicodeBlocks.Latin1Supplement and ch == 0x00e0)
                     or ch == 0x00e1 or ch == 0x00ec or ch == 0x00ed or ch == 0x00f2
                     or ch == 0x00f3 or ch == 0x00f9 or ch == 0x00fa or ch == 0x00fc
                     or (ch >= 0x00e8 and ch <= 0x00ea))):
            return CharacterCategory.FarEast

        if (hint == CharacterCategory.FarEast
                and (block == UnicodeBlocks.LatinExtendedA or block == UnicodeBlocks.LatinExtendedB
                     or block == UnicodeBlocks.GeneralPunctuation
                     or block == UnicodeBlocks.SuperscriptsAndSubscripts
                     or block == UnicodeBlocks.SpacingModifierLetters
                     or block == UnicodeBlocks.CombiningDiacriticalMarks
                     or block == UnicodeBlocks.CurrencySymbols
                     or block == UnicodeBlocks.LetterlikeSymbols
                     or block == UnicodeBlocks.NumberForms or block == UnicodeBlocks.Arrows
                     or block == UnicodeBlocks.MathematicalOperators
                     or block == UnicodeBlocks.MiscellaneousTechnical
                     or block == UnicodeBlocks.ControlPictures
                     or block == UnicodeBlocks.OpticalCharacterRecognition
                     or block == UnicodeBlocks.EnclosedAlphanumerics
                     or block == UnicodeBlocks.BoxDrawing
                     or block == UnicodeBlocks.BlockElements
                     or block == UnicodeBlocks.GeometricShapes
                     or block == UnicodeBlocks.MiscellaneousSymbols
                     or block == UnicodeBlocks.Dingbats
                     or block == UnicodeBlocks.CJKRadicalsSupplement
                     or block == UnicodeBlocks.PrivateUseArea
                     or block == UnicodeBlocks.Cyrillic or block == UnicodeBlocks.IPAExtensions
                     or (block == UnicodeBlocks.GreekAndCoptic and ch <= 0x03cf))):
            return CharacterCategory.FarEast

        if (block == UnicodeBlocks.HangulJamo or block == UnicodeBlocks.KangxiRadicals
                or block == UnicodeBlocks.IdeographicDescriptionCharacters
                or block == UnicodeBlocks.CJKSymbolsAndPunctuation
                or block == UnicodeBlocks.Hiragana or block == UnicodeBlocks.Katakana
                or block == UnicodeBlocks.Bopomofo or block == UnicodeBlocks.HangulCompatibilityJamo
                or block == UnicodeBlocks.Kanbun or block == UnicodeBlocks.EnclosedCJKLettersAndMonths
                or block == UnicodeBlocks.CJKCompatibility
                or block == UnicodeBlocks.CJKUnifiedIdeographsExtensionA
                or block == UnicodeBlocks.YiSyllables or block == UnicodeBlocks.YiRadicals
                or block == UnicodeBlocks.HangulSyllables or block == UnicodeBlocks.HighSurrogates
                or block == UnicodeBlocks.HighPrivateUseSurrogates
                or block == UnicodeBlocks.LowSurrogates
                or block == UnicodeBlocks.CJKCompatibilityIdeographs
                or block == UnicodeBlocks.CJKCompatibilityForms
                or block == UnicodeBlocks.SmallFormVariants
                or block == UnicodeBlocks.HalfwidthAndFullwidthForms
                or (block == UnicodeBlocks.CJKUnifiedIdeographs and ch <= 0x9faf)
                or (block == UnicodeBlocks.AlphabeticPresentationForms and ch <= 0xfb1c)):
            return CharacterCategory.FarEast

        return CharacterCategory.Other

    def get_font_name(self, category: CharacterCategory) -> str:
        # Duplication of WordUtil.GetFontNameByCategory() - code moved here for speed.
        if category == CharacterCategory.Ascii:
            return self.name_ascii
        if category == CharacterCategory.ComplexScript:
            return self.name_bi
        if category == CharacterCategory.FarEast:
            return self.name_far_east
        return self.name_other

    def get_font_style(self, charCategory: CharacterCategory) -> FontStyle:
        if (charCategory == CharacterCategory.FarEast
                or (charCategory == CharacterCategory.Other
                    and self.character_category_hint == CharacterCategory.FarEast)):
            is_bold = self.bold_bi
            is_italic = self.italic_bi
        else:
            is_bold = self.bold
            is_italic = self.italic

        if is_bold:
            result = FontStyle.Bold
            if is_italic:
                result |= FontStyle.Italic
        else:
            result = FontStyle.Italic if is_italic else FontStyle.Regular

        return result

    def get_locale_id(self, category: CharacterCategory) -> int:
        if category == CharacterCategory.ComplexScript:
            return self.locale_id_bi
        if category == CharacterCategory.FarEast:
            return self.locale_id_far_east
        return self.locale_id

    @property
    def line_spacing(self) -> float:
        character_category = self.get_character_category()
        font_style = self.get_font_style(character_category)
        size = float(self.size_bi) if self.bidi else float(self.size)

        # Line spacing depends from font family, font style and font size.
        font = self.font_provider.fetch_dr_font(self.name, size, font_style)

        # Line spacing depends from the font metrics. FOSS
        return font.line_spacing_points

    @property
    def locale_id(self) -> int:
        return int(self.fetch_attr(fontattr.LocaleId))

    @locale_id.setter
    def locale_id(self, value: int) -> None:
        self._Font__parent.set_run_attr(fontattr.LocaleId, value)

    @property
    def locale_id_bi(self) -> int:
        return int(self.fetch_attr(fontattr.LocaleIdBi))

    @locale_id_bi.setter
    def locale_id_bi(self, value: int) -> None:
        self._Font__parent.set_run_attr(fontattr.LocaleIdBi, value)

    @property
    def locale_id_far_east(self) -> int:
        return int(self.fetch_attr(fontattr.LocaleIdFarEast))

    @locale_id_far_east.setter
    def locale_id_far_east(self, value: int) -> None:
        self._Font__parent.set_run_attr(fontattr.LocaleIdFarEast, value)

    @property
    def name(self) -> str:
        character_category = self.get_character_category()
        if character_category == CharacterCategory.Other:
            return self.name_other
        if character_category == CharacterCategory.FarEast:
            return self.name_far_east
        if character_category == CharacterCategory.ComplexScript:
            return self.name_bi
        return self.name_ascii

    @name.setter
    def name(self, value: str) -> None:
        argumentutil.check_has_chars(value, "value")
        # Have to be on separate lines for autoporting to work.
        self.name_ascii = value
        self.name_bi = value
        self.name_far_east = value
        self.name_other = value

    @property
    def parent_run(self) -> Run:
        parent = self._Font__parent
        return parent if isinstance(parent, Run) else None

    @property
    def size(self) -> float:
        return convertutilcore.half_point_to_point(int(self.fetch_attr(fontattr.Size)))

    @size.setter
    def size(self, value: float) -> None:
        self._Font__parent.set_run_attr(
            fontattr.Size, convertutilcore.point_to_half_point(value))

    @property
    def size_bi(self) -> float:
        return convertutilcore.half_point_to_point(int(self.fetch_attr(fontattr.SizeBi)))

    @size_bi.setter
    def size_bi(self, value: float) -> None:
        self._Font__parent.set_run_attr(
            fontattr.SizeBi, convertutilcore.point_to_half_point(value))

    @property
    def subscript(self) -> bool:
        return self.vertical_alignment == RunVerticalAlignment.Subscript

    @subscript.setter
    def subscript(self, value: bool) -> None:
        # WORDSNET-2004 We shouldn't set Subscript to false if current vertical alignment is superscript,
        # because by doing so we would change superscript to baseline and reset the Superscript property.
        # It is better to keep vertical alignment unchanged.
        if not value and self.superscript:
            return

        self.vertical_alignment = (RunVerticalAlignment.Subscript if value
                                   else RunVerticalAlignment.Baseline)

    @property
    def superscript(self) -> bool:
        return self.vertical_alignment == RunVerticalAlignment.Superscript

    @superscript.setter
    def superscript(self, value: bool) -> None:
        # WORDSNET-2004 We shouldn't set Superscript to false if current vertical alignment is subscript,
        # because by doing so we would change subscript to baseline and reset the Subscript property.
        # It is better to keep vertical alignment unchanged.
        if not value and self.subscript:
            return

        self.vertical_alignment = (RunVerticalAlignment.Superscript if value
                                   else RunVerticalAlignment.Baseline)

    @property
    def theme_font(self) -> ThemeFont:
        character_category = self.get_character_category()
        if character_category == CharacterCategory.Other:
            return self.theme_font_other
        if character_category == CharacterCategory.FarEast:
            return self.theme_font_far_east
        if character_category == CharacterCategory.ComplexScript:
            return self.theme_font_bi
        return self.theme_font_ascii

    @theme_font.setter
    def theme_font(self, value: ThemeFont) -> None:
        # Seems Word logic is quite complex here,
        # but we just apply the value with a corresponding region for a while.
        self.theme_font_ascii = value
        self.theme_font_bi = value
        self.theme_font_far_east = value
        self.theme_font_other = value

    @property
    def vertical_alignment(self) -> RunVerticalAlignment:
        return RunVerticalAlignment(self.fetch_attr(fontattr.VerticalAlignment))

    @vertical_alignment.setter
    def vertical_alignment(self, value: RunVerticalAlignment) -> None:
        self._Font__parent.set_run_attr(fontattr.VerticalAlignment, value)