from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.themes import themecolorconverter
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.themes.themecolor import ThemeColor
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.text.textdmleffect import TextDmlEffect
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    TextDmlEffect = _lazy_import(globals(), 'TextDmlEffect', 'aspose.words_foss.model.text.textdmleffect', 'TextDmlEffect')


def _to_int32(value: float) -> int:
    # C# (int) cast of a double: truncates toward zero, saturates, NaN gives 0.
    if value != value:
        return 0
    if value >= 2147483647:
        return 2147483647
    if value <= -2147483648:
        return -2147483648
    return int(value)


class Font_partial_part_3:
    @property
    def border(self) -> Border:
        border = self._Font__parent.get_direct_run_attr(fontattr.Border)
        if border is None:
            parent = self
            border = Border(parent, fontattr.Border)
            self._Font__parent.set_run_attr(fontattr.Border, border)
        return border

    @property
    def color_internal(self) -> DrColor:
        return self.fetch_attr(fontattr.Color)

    @color_internal.setter
    def color_internal(self, value: DrColor) -> None:
        self._Font__parent.set_run_attr(fontattr.Color, value)

        # Remove theme color when customer applies basic color.
        if self._Font__parent.get_direct_run_attr(fontattr.ThemeColor) is not None:
            self._Font__parent.remove_run_attr(fontattr.ThemeColor)
        if self._Font__parent.get_direct_run_attr(fontattr.ThemeShade) is not None:
            self._Font__parent.remove_run_attr(fontattr.ThemeShade)
        if self._Font__parent.get_direct_run_attr(fontattr.ThemeTint) is not None:
            self._Font__parent.remove_run_attr(fontattr.ThemeTint)

    @property
    def fillable_back_theme_color(self) -> ThemeColor:
        return ThemeColor.None_

    @fillable_back_theme_color.setter
    def fillable_back_theme_color(self, value: ThemeColor) -> None:
        raise InvalidOperationException("Cannot set BackThemeColor to this Fill.")

    @property
    def fillable_fore_theme_color(self) -> ThemeColor:
        return self.theme_color

    @fillable_fore_theme_color.setter
    def fillable_fore_theme_color(self, value: ThemeColor) -> None:
        self.theme_color = value

    @property
    def fillable_fore_tint_and_shade(self) -> float:
        return self.tint_and_shade

    @fillable_fore_tint_and_shade.setter
    def fillable_fore_tint_and_shade(self, value: float) -> None:
        self.tint_and_shade = value

    def has_direct_attr(self, key: int) -> bool:
        value = self._Font__parent.get_direct_run_attr(key)
        return value is not None

    def has_dml_effect(self, dmlEffectType: TextDmlEffect) -> bool:
        if dmlEffectType == TextDmlEffect.Glow:
            return self.has_direct_attr(fontattr.EffectGlow)
        if dmlEffectType == TextDmlEffect.Fill:
            return self.has_direct_attr(fontattr.EffectFill)
        if dmlEffectType == TextDmlEffect.Shadow:
            return self.has_direct_attr(fontattr.EffectShadow)
        if dmlEffectType == TextDmlEffect.Outline:
            return self.has_direct_attr(fontattr.EffectOutline)
        if dmlEffectType == TextDmlEffect.Effect3D:
            return (
                self.has_direct_attr(fontattr.EffectProps3D)
                or self.has_direct_attr(fontattr.EffectScene3D)
            )
        if dmlEffectType == TextDmlEffect.Reflection:
            return self.has_direct_attr(fontattr.EffectReflection)
        raise InvalidOperationException("Unexpected TextDmlEffect.")

    @property
    def istd(self) -> int:
        istd = self._Font__parent.get_direct_run_attr(fontattr.Istd)
        # When getting the style of the run, don't try to retrieve the value from the parent
        # since the parent is the style and it will result in an endless loop.
        if istd is not None:
            return istd
        return RunPr.fetch_default_attr(fontattr.Istd)

    @istd.setter
    def istd(self, value: int) -> None:
        self._Font__parent.set_run_attr(fontattr.Istd, value)

    @property
    def shading(self) -> Shading:
        shading = self._Font__parent.get_direct_run_attr(fontattr.Shading)
        if shading is None:
            shading = Shading(self, fontattr.Shading)
            self._Font__parent.set_run_attr(fontattr.Shading, shading)
        return shading

    @property
    def style(self) -> Style:
        return self.styles.fetch_by_istd(self.istd, styleindex.DefaultParagraphFont)

    @style.setter
    def style(self, value: Style) -> None:
        if value is None:
            raise ArgumentNullException("value")

        if (self.styles is not None) and (value.document is not self.styles.document):
            raise ArgumentException("This style belongs to a different document.")

        if value.type_ != StyleType.Character:
            raise ArgumentException("This style is not a character style.")

        self.istd = value.istd

    @property
    def style_identifier(self) -> StyleIdentifier:
        return self.style.style_identifier

    @style_identifier.setter
    def style_identifier(self, value: StyleIdentifier) -> None:
        self.style = self.styles.fetch_by_sti(value)

    @property
    def style_name(self) -> str:
        return self.style.name

    @style_name.setter
    def style_name(self, value: str) -> None:
        self.style = self.styles.fetch_by_name(value)

    @property
    def theme_color(self) -> ThemeColor:
        return themecolorconverter.from_string(self.fetch_attr(fontattr.ThemeColor))

    @theme_color.setter
    def theme_color(self, value: ThemeColor) -> None:
        # Remove theme tint and shade to mimic Word VBA.
        self._Font__parent.remove_run_attr(fontattr.ThemeTint)
        self._Font__parent.remove_run_attr(fontattr.ThemeShade)

        if value == ThemeColor.None_:
            self._Font__parent.remove_run_attr(fontattr.ThemeColor)
        else:
            self._Font__parent.set_run_attr(
                fontattr.ThemeColor, themecolorconverter.to_string(value)
            )

            # Setting ThemeColor in Word VBA also sets a corresponding resolved RGB color,
            # but we decided just to remove non-theme color for a while.
            self._Font__parent.remove_run_attr(fontattr.Color)

    @property
    def tint_and_shade(self) -> float:
        # Note, Word stores inverted value (1 - tint) in the document.
        value = self.fetch_attr(fontattr.ThemeTint)
        if stringutil.has_chars(value):
            return 1.0 - (float(formatterpal.parse_hex(value)) / 255)

        # Note, Word stores inverted value (1 + shade) in the document.
        value = self.fetch_attr(fontattr.ThemeShade)
        if stringutil.has_chars(value):
            return -1.0 - (float(formatterpal.parse_hex(value)) / -255)

        return 0.0

    @tint_and_shade.setter
    def tint_and_shade(self, value: float) -> None:
        # Despite https://docs.microsoft.com/en-us/office/vba/api/excel.font.tintandshade
        # says that "This property works for both theme colors and non-theme colors.",
        # in fact it does not work in Word VBA for non-theme colors.
        if self.theme_color == ThemeColor.None_:
            raise InvalidOperationException("TintAndShade cannot be applied to a non-theme color.")

        argumentutil.check_range_inclusive(value, -1.0, 1.0, "TintAndShade")

        if mathutil.is_zero(value):
            self._Font__parent.remove_run_attr(fontattr.ThemeTint)
            self._Font__parent.remove_run_attr(fontattr.ThemeShade)
        else:
            if value > 0:
                # Note, Word stores inverted value (1 - tint) in the document.
                tint = formatterpal.int_to_str_x_2(_to_int32((1 - value) * 255))
                self._Font__parent.set_run_attr(fontattr.ThemeTint, tint)
                self._Font__parent.remove_run_attr(fontattr.ThemeShade)
            else:
                # Note, Word stores inverted value (1 + shade) in the document.
                shade = formatterpal.int_to_str_x_2(_to_int32((-1 - value) * -255))
                self._Font__parent.set_run_attr(fontattr.ThemeShade, shade)
                self._Font__parent.remove_run_attr(fontattr.ThemeTint)
        # Word also always updates a corresponding RGB color by resolving theme color with the new TintAndShade,
        # but we decided to remove the corresponding RGB color for a while, so nothing to update.


from inspect import getattr_static as _static

Font_partial_part_3.has_dml_effect = _api.keywords(_static(Font_partial_part_3, 'has_dml_effect'), False, [['dmlEffectType']])
