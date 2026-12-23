from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.borders import shading
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrboolex
    from aspose.words_foss.model.borders import border
    from aspose.words_foss.model.formatting import charactercategory
    from aspose.words_foss.model.text import complexfontname
    from aspose.words_foss.model.text import emphasismark
    from aspose.words_foss.model.text import fareastlayout
    from aspose.words_foss.model.text import fittext
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import hyphenrule
    from aspose.words_foss.model.text import ligature
    from aspose.words_foss.model.text import linebreakclear
    from aspose.words_foss.model.math import mathscript
    from aspose.words_foss.model.math import mathstyle
    from aspose.words_foss.model.text import numform
    from aspose.words_foss.model.text import numspacing
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.text import runverticalalignment
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.text import stylisticsets
    from aspose.words_foss.model.text import texteffect
    from aspose.words_foss.model.text import underline as underline_mod
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
else:
    attrboolex = _lazy_import(globals(), 'attrboolex', 'aspose.words_foss.model.formatting', 'attrboolex')
    border = _lazy_import(globals(), 'border', 'aspose.words_foss.model.borders', 'border')
    charactercategory = _lazy_import(globals(), 'charactercategory', 'aspose.words_foss.model.formatting', 'charactercategory')
    complexfontname = _lazy_import(globals(), 'complexfontname', 'aspose.words_foss.model.text', 'complexfontname')
    emphasismark = _lazy_import(globals(), 'emphasismark', 'aspose.words_foss.model.text', 'emphasismark')
    fareastlayout = _lazy_import(globals(), 'fareastlayout', 'aspose.words_foss.model.text', 'fareastlayout')
    fittext = _lazy_import(globals(), 'fittext', 'aspose.words_foss.model.text', 'fittext')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    hyphenrule = _lazy_import(globals(), 'hyphenrule', 'aspose.words_foss.model.text', 'hyphenrule')
    ligature = _lazy_import(globals(), 'ligature', 'aspose.words_foss.model.text', 'ligature')
    linebreakclear = _lazy_import(globals(), 'linebreakclear', 'aspose.words_foss.model.text', 'linebreakclear')
    mathscript = _lazy_import(globals(), 'mathscript', 'aspose.words_foss.model.math', 'mathscript')
    mathstyle = _lazy_import(globals(), 'mathstyle', 'aspose.words_foss.model.math', 'mathstyle')
    numform = _lazy_import(globals(), 'numform', 'aspose.words_foss.model.text', 'numform')
    numspacing = _lazy_import(globals(), 'numspacing', 'aspose.words_foss.model.text', 'numspacing')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    runverticalalignment = _lazy_import(globals(), 'runverticalalignment', 'aspose.words_foss.model.text', 'runverticalalignment')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    stylisticsets = _lazy_import(globals(), 'stylisticsets', 'aspose.words_foss.model.text', 'stylisticsets')
    texteffect = _lazy_import(globals(), 'texteffect', 'aspose.words_foss.model.text', 'texteffect')
    underline_mod = _lazy_import(globals(), 'underline_mod', 'aspose.words_foss.model.text', 'underline')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.alternatecontent import AlternateContent
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.text.emphasismark import EmphasisMark
    from aspose.words_foss.model.text.fareastlayout import FarEastLayout
    from aspose.words_foss.model.revisions.fieldnumberrevision import FieldNumberRevision
    from aspose.words_foss.model.text.linebreakclear import LineBreakClear
    from aspose.words_foss.model.math.mathscript import MathScript
    from aspose.words_foss.model.math.mathstyle import MathStyle
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.text.runverticalalignment import RunVerticalAlignment
    from aspose.words_foss.model.text.texteffect import TextEffect
    from aspose.words_foss.model.text.underline import Underline


class RunPr_partial_part_2:
    @property
    def alternate_content(self) -> AlternateContent:
        return self.get_direct_attr(fontattr.AlternateContent)

    @alternate_content.setter
    def alternate_content(self, value: AlternateContent) -> None:
        self.set_attr(fontattr.AlternateContent, value)

    @property
    def are_all_complex_font_names_theme_font(self) -> bool:
        return (self.complex_name_ascii.is_theme_font
                and self.complex_name_bi.is_theme_font
                and self.complex_name_far_east.is_theme_font
                and self.complex_name_other.is_theme_font)

    @property
    def color(self) -> DrColor:
        return self.fetch_attr(fontattr.Color)

    @color.setter
    def color(self, value: DrColor) -> None:
        self.set_attr(fontattr.Color, value)

    @property
    def complex_name_ascii(self) -> ComplexFontName:
        return self.fetch_attr(fontattr.NameAscii)

    @complex_name_ascii.setter
    def complex_name_ascii(self, value: ComplexFontName) -> None:
        self.set_attr(fontattr.NameAscii, value)

    @property
    def complex_name_bi(self) -> ComplexFontName:
        return self.fetch_attr(fontattr.NameBi)

    @complex_name_bi.setter
    def complex_name_bi(self, value: ComplexFontName) -> None:
        self.set_attr(fontattr.NameBi, value)

    @property
    def complex_name_far_east(self) -> ComplexFontName:
        return self.fetch_attr(fontattr.NameFarEast)

    @complex_name_far_east.setter
    def complex_name_far_east(self, value: ComplexFontName) -> None:
        self.set_attr(fontattr.NameFarEast, value)

    @property
    def complex_name_other(self) -> ComplexFontName:
        return self.fetch_attr(fontattr.NameOther)

    @complex_name_other.setter
    def complex_name_other(self, value: ComplexFontName) -> None:
        self.set_attr(fontattr.NameOther, value)

    @property
    def complex_script(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.ComplexScript)

    @complex_script.setter
    def complex_script(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.ComplexScript, value)

    @property
    def default_capacity(self) -> int:
        # WORDSNET-21593 Reduce default capacity to optimize memory consumption.
        return 4

    @staticmethod
    def default_name_ascii() -> str:
        return RunPr_partial_part_2.fetch_default_attr(fontattr.NameAscii).name

    @staticmethod
    def default_name_bi() -> str:
        return RunPr_partial_part_2.fetch_default_attr(fontattr.NameBi).name

    @property
    def double_strike_through(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.DoubleStrikeThrough)

    @double_strike_through.setter
    def double_strike_through(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.DoubleStrikeThrough, value)

    @property
    def emphasis_mark(self) -> EmphasisMark:
        return self.fetch_attr(fontattr.EmphasisMark)

    @emphasis_mark.setter
    def emphasis_mark(self, value: EmphasisMark) -> None:
        self.set_attr(fontattr.EmphasisMark, value)

    @property
    def far_east_layout(self) -> FarEastLayout:
        return self.get_direct_attr(fontattr.FarEastLayout)

    @far_east_layout.setter
    def far_east_layout(self, value: FarEastLayout) -> None:
        self.set_attr(fontattr.FarEastLayout, value)

    @staticmethod
    def fetch_default_attr(key: int) -> object:
        from aspose.words_foss.model.text.runpr import RunPr

        return RunPr._RunPr__defaults.fetch_attr(key)

    def get_defaults(self) -> AttrCollection:
        from aspose.words_foss.model.text.runpr import RunPr

        return RunPr._RunPr__defaults

    @property
    def has_number_revision(self) -> bool:
        return self.number_revision is not None

    @property
    def has_theme_font(self) -> bool:
        return (self.complex_name_ascii.is_theme_font
                or self.complex_name_bi.is_theme_font
                or self.complex_name_far_east.is_theme_font
                or self.complex_name_other.is_theme_font)

    @property
    def highlight_color(self) -> DrColor:
        return self.fetch_attr(fontattr.HighlightColor)

    @highlight_color.setter
    def highlight_color(self, value: DrColor) -> None:
        self.set_attr(fontattr.HighlightColor, value)

    @staticmethod
    def init_defaults() -> RunPr:
        from aspose.words_foss.model.text.runpr import RunPr

        defaults = RunPr()

        defaults.add(fontattr.NameAscii, complexfontname.ComplexFontName.from_name(RunPr._RunPr__times_new_roman))
        defaults.add(fontattr.NameBi, complexfontname.ComplexFontName.from_name(RunPr._RunPr__times_new_roman))
        defaults.add(fontattr.NameFarEast, complexfontname.ComplexFontName.from_name(RunPr._RunPr__times_new_roman))
        defaults.add(fontattr.NameOther, complexfontname.ComplexFontName.from_name(RunPr._RunPr__times_new_roman))

        defaults.add(fontattr.LineBreakClear, linebreakclear.LineBreakClear.None_)

        defaults.add(fontattr.Size, 20)  # half points
        defaults.add(fontattr.SizeBi, 20)  # half points
        defaults.add(fontattr.Bold, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.BoldBi, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.Italic, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.ItalicBi, attrboolex.AttrBoolEx.False_)

        defaults.add(fontattr.Color, DrColor.Empty)
        defaults.add(fontattr.Istd, styleindex.DefaultParagraphFont)

        # These are complex attributes. Be careful not to modify the actual values in them.
        defaults.add(fontattr.Border, border.Border())
        defaults.add(fontattr.Shading, shading.Shading())

        defaults.add(fontattr.StrikeThrough, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.DoubleStrikeThrough, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.Shadow, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.Outline, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.Emboss, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.Engrave, attrboolex.AttrBoolEx.False_)

        defaults.add(fontattr.VerticalAlignment, runverticalalignment.RunVerticalAlignment.Baseline)
        defaults.add(fontattr.SmallCaps, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.AllCaps, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.Hidden, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.WebHidden, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.SpecialHidden, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.Underline, underline_mod.Underline.None_)
        defaults.add(fontattr.UnderlineColor, DrColor.Empty)

        defaults.add(fontattr.Scaling, 100)
        defaults.add(fontattr.Spacing, 0)
        defaults.add(fontattr.Position, 0)
        defaults.add(fontattr.Kerning, 0)

        defaults.add(fontattr.HighlightColor, DrColor.Empty)
        defaults.add(fontattr.TextEffect, texteffect.TextEffect.None_)
        defaults.add(fontattr.NoProofing, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.Bidi, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.ComplexScript, attrboolex.AttrBoolEx.False_)
        defaults.add(fontattr.SnapToGrid, attrboolex.AttrBoolEx.True_)

        defaults.add(fontattr.LocaleId, RunPr.ProcessOrUserDefaultLanguageId)
        defaults.add(fontattr.LocaleIdBi, RunPr.ProcessOrUserDefaultLanguageId)
        defaults.add(fontattr.LocaleIdFarEast, RunPr.ProcessOrUserDefaultLanguageId)

        defaults.add(fontattr.CharacterCategoryHint, charactercategory.CharacterCategory.Other)
        # See "MS-DOC chapter 2.6.1 Character Properties". Used only in WML and DOC formats.
        defaults.add(fontattr.HyphenRule, hyphenrule.HyphenRule.Normal)
        defaults.add(fontattr.HyphenChar, 0)

        defaults.add(fontattr.ThemeColor, "")
        defaults.add(fontattr.ThemeShade, "")
        defaults.add(fontattr.ThemeTint, "")
        defaults.add(fontattr.UnderlineThemeColor, "")
        defaults.add(fontattr.UnderlineThemeShade, "")
        defaults.add(fontattr.UnderlineThemeTint, "")

        defaults.add(fontattr.MathIsLiteral, False)
        defaults.add(fontattr.MathIsNormalText, False)
        defaults.add(fontattr.MathScript, mathscript.MathScript.Default)
        defaults.add(fontattr.MathStyle, mathstyle.MathStyle.Default)
        defaults.add(fontattr.MathIsAlignmentPoint, False)

        defaults.add(fontattr.MathIsOMath, False)
        defaults.add(fontattr.EmphasisMark, emphasismark.EmphasisMark.None_)

        defaults.add(fontattr.EffectGlow, RunPr.dml_null_effect())
        defaults.add(fontattr.EffectShadow, RunPr.dml_null_effect())
        defaults.add(fontattr.EffectReflection, RunPr.dml_null_effect())
        defaults.add(fontattr.EffectOutline, RunPr.dml_null_effect())
        defaults.add(fontattr.EffectFill, RunPr.dml_null_effect())
        defaults.add(fontattr.EffectScene3D, RunPr.dml_null_effect())
        defaults.add(fontattr.EffectProps3D, RunPr.dml_null_effect())
        defaults.add(fontattr.OpenTypeLigature, ligature.Ligature.None_)
        defaults.add(fontattr.OpenTypeNumForm, numform.NumForm.Default)
        defaults.add(fontattr.OpenTypeNumSpacing, numspacing.NumSpacing.Default)
        defaults.add(fontattr.OpenTypeStylisticSets, stylisticsets.StylisticSets.Default)
        defaults.add(fontattr.OpenTypeContextualAlternates, False)

        defaults.add(fontattr.FarEastLayout, fareastlayout.FarEastLayout())
        defaults.add(fontattr.FitText, fittext.FitText(0, 0))

        defaults.add(fontattr.RsidRPr, 0)
        defaults.add(fontattr.RsidR, 0)

        return defaults

    @property
    def is_o_math(self) -> bool:
        return self.fetch_attr(fontattr.MathIsOMath)

    @is_o_math.setter
    def is_o_math(self, value: bool) -> None:
        self.set_attr(fontattr.MathIsOMath, value, value)

    @property
    def line_break_clear(self) -> LineBreakClear:
        return self.fetch_attr(fontattr.LineBreakClear)

    @line_break_clear.setter
    def line_break_clear(self, value: LineBreakClear) -> None:
        self.set_attr(fontattr.LineBreakClear, value)

    @property
    def math_is_alignment_point(self) -> bool:
        return self.fetch_attr(fontattr.MathIsAlignmentPoint)

    @math_is_alignment_point.setter
    def math_is_alignment_point(self, value: bool) -> None:
        self.set_attr(fontattr.MathIsAlignmentPoint, value, value)

    @property
    def math_is_literal(self) -> bool:
        return self.fetch_attr(fontattr.MathIsLiteral)

    @math_is_literal.setter
    def math_is_literal(self, value: bool) -> None:
        self.set_attr(fontattr.MathIsLiteral, value, value)

    @property
    def math_is_normal_text(self) -> bool:
        return self.fetch_attr(fontattr.MathIsNormalText)

    @math_is_normal_text.setter
    def math_is_normal_text(self, value: bool) -> None:
        self.set_attr(fontattr.MathIsNormalText, value, value)

    @property
    def math_script(self) -> MathScript:
        return self.fetch_attr(fontattr.MathScript)

    @math_script.setter
    def math_script(self, value: MathScript) -> None:
        self.set_attr(fontattr.MathScript, value, value != mathscript.MathScript.Default)

    @property
    def math_style(self) -> MathStyle:
        return self.fetch_attr(fontattr.MathStyle)

    @math_style.setter
    def math_style(self, value: MathStyle) -> None:
        self.set_attr(fontattr.MathStyle, value, value != mathstyle.MathStyle.Default)

    @property
    def no_proofing(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.NoProofing)

    @no_proofing.setter
    def no_proofing(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.NoProofing, value)

    @property
    def number_revision(self) -> FieldNumberRevision:
        return self.get_direct_attr(revisionattr.NumberRevision)

    @number_revision.setter
    def number_revision(self, value: FieldNumberRevision) -> None:
        self.set_attr(revisionattr.NumberRevision, value)

    def remove_run_attr(self, key: int) -> None:
        self.remove(key)

    @overload
    def set_symbol_fonts(self, symbolFontName: str, /) -> None: ...
    @overload
    def set_symbol_fonts(self, symbolFontName: ComplexFontName, /) -> None: ...
    def set_symbol_fonts(self, symbolFontName: str | ComplexFontName, /) -> None:
        if isinstance(symbolFontName, complexfontname.ComplexFontName):
            if symbolFontName.is_theme_font:
                self.complex_name_ascii = symbolFontName
                self.complex_name_other = symbolFontName
            else:
                self.set_symbol_fonts(symbolFontName.name)
            return
        if stringutil.has_chars(symbolFontName):
            # RK By looking at MS gold files, it seems only these two attributes must be set when reading symbol font.
            self.name_other = symbolFontName
            self.name_ascii = symbolFontName

            # WORDSNET-28407 Set symbolic font to format revision as well.
            if self.format_revision is not None:
                rev_pr = self.format_revision.rev_pr
                rev_pr.name_other = symbolFontName
                rev_pr.name_ascii = symbolFontName

    @property
    def text_effect(self) -> TextEffect:
        return self.fetch_attr(fontattr.TextEffect)

    @text_effect.setter
    def text_effect(self, value: TextEffect) -> None:
        self.set_attr(fontattr.TextEffect, value)

    def theme_color_inheritance_hack(self, dstAttrs: AttrCollection) -> None:
        has_theme_color = self.contains(fontattr.ThemeColor)

        # WORDSNET-14587 When we expand with global defaults and there is no ThemeColor
        # in styles hierarchy and in direct attributes, then we will get this global
        # ThemeColor in dstAttrs. So, remove global default ThemeColor from destination
        # collection to eliminate possible difference in comparisons.
        if ((not has_theme_color and self.contains(fontattr.Color))
                or dstAttrs.is_default_value(fontattr.ThemeColor)):
            dstAttrs.remove(fontattr.ThemeColor)

        # "ThemeShade", "ThemeTint" have meaningful when "ThemeColor" is specified.
        if not has_theme_color:
            return

        # WORDSNET-14174 Replace value of the "ThemeShape" attribute with global default value
        # to fix inheritance logic. ThemeColor, ThemeShade, ThemeTint attributes MSW uses like
        # a single complex attribute.
        if dstAttrs.contains(fontattr.ThemeShade) and not self.contains(fontattr.ThemeShade):
            dstAttrs.set_attr(fontattr.ThemeShade, "")

        if dstAttrs.contains(fontattr.ThemeTint) and not self.contains(fontattr.ThemeTint):
            dstAttrs.set_attr(fontattr.ThemeTint, "")

    @property
    def underline(self) -> Underline:
        return self.fetch_attr(fontattr.Underline)

    @underline.setter
    def underline(self, value: Underline) -> None:
        self.set_attr(fontattr.Underline, value)

    @property
    def vertical_alignment(self) -> RunVerticalAlignment:
        return self.fetch_attr(fontattr.VerticalAlignment)

    @vertical_alignment.setter
    def vertical_alignment(self, value: RunVerticalAlignment) -> None:
        self.set_attr(fontattr.VerticalAlignment, value)

    @property
    def web_hidden(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.WebHidden)

    @web_hidden.setter
    def web_hidden(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.WebHidden, value)