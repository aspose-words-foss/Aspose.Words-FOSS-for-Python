from __future__ import annotations

from dotnet.drawing import Color
from aspose.words_foss.model.text.emphasismark import EmphasisMark
from aspose.words_foss.model.text.texteffect import TextEffect
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.text.numspacing import NumSpacing
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.themes.themefont import ThemeFont
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    NumSpacing = _lazy_import(globals(), 'NumSpacing', 'aspose.words_foss.model.text.numspacing', 'NumSpacing')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    ThemeFont = _lazy_import(globals(), 'ThemeFont', 'aspose.words_foss.model.themes.themefont', 'ThemeFont')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')


class Font_partial_part_2:
    @property
    def emphasis_mark(self) -> EmphasisMark:
        return EmphasisMark(self.fetch_attr(fontattr.EmphasisMark))

    @emphasis_mark.setter
    def emphasis_mark(self, value: EmphasisMark) -> None:
        self._Font__parent.set_run_attr(fontattr.EmphasisMark, value)

    def fetch_attr(self, key: int) -> object:
        from aspose.words_foss.model.text import inlinehelper

        doc = self._Font__doc.fetch_document_or_glossary_main() if self._Font__doc is not None else None
        view = doc.revisions_view if doc is not None else RevisionsView.Original
        return inlinehelper.fetch_attr(self._Font__parent, key, view)

    @property
    def highlight_color(self) -> Color:
        return self.highlight_color_internal.to_native_color()

    @highlight_color.setter
    def highlight_color(self, value: Color) -> None:
        self.highlight_color_internal = DrColor.from_native_color(value)

    @property
    def highlight_color_internal(self) -> DrColor:
        return self.fetch_attr(fontattr.HighlightColor)

    @highlight_color_internal.setter
    def highlight_color_internal(self, value: DrColor) -> None:
        self._Font__parent.set_run_attr(fontattr.HighlightColor, value)

    @property
    def kerning(self) -> float:
        return convertutilcore.half_point_to_point(int(self.fetch_attr(fontattr.Kerning)))

    @kerning.setter
    def kerning(self, value: float) -> None:
        self._Font__parent.set_run_attr(fontattr.Kerning, convertutilcore.point_to_half_point(value))

    @property
    def name_ascii(self) -> str:
        return ComplexFontName.resolve(self.fetch_attr(fontattr.NameAscii), self.theme)

    @name_ascii.setter
    def name_ascii(self, value: str) -> None:
        argumentutil.check_has_chars(value, "value")
        self._Font__parent.set_run_attr(fontattr.NameAscii, ComplexFontName.from_name(value))

    @property
    def name_bi(self) -> str:
        return ComplexFontName.resolve(self.fetch_attr(fontattr.NameBi), self.theme)

    @name_bi.setter
    def name_bi(self, value: str) -> None:
        argumentutil.check_has_chars(value, "value")
        self._Font__parent.set_run_attr(fontattr.NameBi, ComplexFontName.from_name(value))

    @property
    def name_far_east(self) -> str:
        return ComplexFontName.resolve(self.fetch_attr(fontattr.NameFarEast), self.theme)

    @name_far_east.setter
    def name_far_east(self, value: str) -> None:
        argumentutil.check_has_chars(value, "value")
        self._Font__parent.set_run_attr(fontattr.NameFarEast, ComplexFontName.from_name(value))

    @property
    def name_other(self) -> str:
        return ComplexFontName.resolve(self.fetch_attr(fontattr.NameOther), self.theme)

    @name_other.setter
    def name_other(self, value: str) -> None:
        argumentutil.check_has_chars(value, "value")
        self._Font__parent.set_run_attr(fontattr.NameOther, ComplexFontName.from_name(value))

    @property
    def number_spacing(self) -> NumSpacing:
        return NumSpacing(self.fetch_attr(fontattr.OpenTypeNumSpacing))

    @number_spacing.setter
    def number_spacing(self, value: NumSpacing) -> None:
        self._Font__parent.set_run_attr(fontattr.OpenTypeNumSpacing, value)

    @property
    def position(self) -> float:
        return convertutilcore.half_point_to_point(int(self.fetch_attr(fontattr.Position)))

    @position.setter
    def position(self, value: float) -> None:
        self._Font__parent.set_run_attr(fontattr.Position, convertutilcore.point_to_half_point(value))

    @property
    def scaling(self) -> int:
        return int(self.fetch_attr(fontattr.Scaling))

    @scaling.setter
    def scaling(self, value: int) -> None:
        self._Font__parent.set_run_attr(fontattr.Scaling, value)

    @property
    def spacing(self) -> float:
        return convertutilcore.twip_to_point(self.spacing_raw)

    @spacing.setter
    def spacing(self, value: float) -> None:
        self.spacing_raw = convertutilcore.point_to_twip(value)

    @property
    def spacing_raw(self) -> int:
        return int(self.fetch_attr(fontattr.Spacing))

    @spacing_raw.setter
    def spacing_raw(self, value: int) -> None:
        self._Font__parent.set_run_attr(fontattr.Spacing, value)

    @property
    def text_effect(self) -> TextEffect:
        return TextEffect(self.fetch_attr(fontattr.TextEffect))

    @text_effect.setter
    def text_effect(self, value: TextEffect) -> None:
        self._Font__parent.set_run_attr(fontattr.TextEffect, value)

    @property
    def theme_font_ascii(self) -> ThemeFont:
        return self.fetch_attr(fontattr.NameAscii).theme_font

    @theme_font_ascii.setter
    def theme_font_ascii(self, value: ThemeFont) -> None:
        self._Font__parent.set_run_attr(
            fontattr.NameAscii,
            ComplexFontName.from_name(self.name_ascii)
            if value == ThemeFont.None_
            else ComplexFontName.from_theme(value, ThemeFontCore.Ascii),
        )

    @property
    def theme_font_bi(self) -> ThemeFont:
        return self.fetch_attr(fontattr.NameBi).theme_font

    @theme_font_bi.setter
    def theme_font_bi(self, value: ThemeFont) -> None:
        self._Font__parent.set_run_attr(
            fontattr.NameBi,
            ComplexFontName.from_name(self.name_bi)
            if value == ThemeFont.None_
            else ComplexFontName.from_theme(value, ThemeFontCore.Bidi),
        )

    @property
    def theme_font_far_east(self) -> ThemeFont:
        return self.fetch_attr(fontattr.NameFarEast).theme_font

    @theme_font_far_east.setter
    def theme_font_far_east(self, value: ThemeFont) -> None:
        self._Font__parent.set_run_attr(
            fontattr.NameFarEast,
            ComplexFontName.from_name(self.name_far_east)
            if value == ThemeFont.None_
            else ComplexFontName.from_theme(value, ThemeFontCore.EastAsia),
        )

    @property
    def theme_font_other(self) -> ThemeFont:
        return self.fetch_attr(fontattr.NameOther).theme_font

    @theme_font_other.setter
    def theme_font_other(self, value: ThemeFont) -> None:
        self._Font__parent.set_run_attr(
            fontattr.NameOther,
            ComplexFontName.from_name(self.name_other)
            if value == ThemeFont.None_
            else ComplexFontName.from_theme(value, ThemeFontCore.HAnsi),
        )

    @property
    def underline(self) -> Underline:
        return Underline(self.fetch_attr(fontattr.Underline))

    @underline.setter
    def underline(self, value: Underline) -> None:
        self._Font__parent.set_run_attr(fontattr.Underline, value)

    @property
    def underline_color(self) -> Color:
        return self.underline_color_internal.to_native_color()

    @underline_color.setter
    def underline_color(self, value: Color) -> None:
        self.underline_color_internal = DrColor.from_native_color(value)

    @property
    def underline_color_internal(self) -> DrColor:
        return self.fetch_attr(fontattr.UnderlineColor)

    @underline_color_internal.setter
    def underline_color_internal(self, value: DrColor) -> None:
        self._Font__parent.set_run_attr(fontattr.UnderlineColor, value)