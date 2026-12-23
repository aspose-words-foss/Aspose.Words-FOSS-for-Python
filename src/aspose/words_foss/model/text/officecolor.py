from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.drawing.hslcolor import HSLColor
    from aspose.words_foss.model.themes.theme import Theme
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    HSLColor = _lazy_import(globals(), 'HSLColor', 'aspose.foundation.drawing.hslcolor', 'HSLColor')


def resolve(themeFont: object, tint: object, shade: object, theme: Theme) -> DrColor:
    # No theme nothing to resolve.
    if theme is None:
        return None

    # Both tint and shade passed is invalid case.
    if tint is not None and shade is not None:
        return None

    if themeFont is None or not stringutil.has_chars(themeFont):
        return None

    dr_theme_color = theme.color_scheme.get_color(themeFont).create_dr_color(theme, None)

    if tint is not None and stringutil.has_chars(tint):
        # Apply tint.
        dr_theme_color = _tint_fn(dr_theme_color, formatterpal.parse_hex(tint))
    elif shade is not None and stringutil.has_chars(shade):
        # Apply shade.
        dr_theme_color = _shade_fn(dr_theme_color, formatterpal.parse_hex(shade))

    return dr_theme_color


def shade(color: DrColor, shade: int) -> DrColor:
    normal_shade = shade / 255

    hsl_color = HSLColor(color)
    hsl_color.lum *= normal_shade

    return hsl_color.to_dr_color()


def tint(color: DrColor, tint: int) -> DrColor:
    normal_tint = tint / 255

    hsl_color = HSLColor(color)
    hsl_color.lum = hsl_color.lum * normal_tint + (1 - normal_tint)

    return hsl_color.to_dr_color()


# Aliases for the module functions, which resolve's parameters shadow by name.
_shade_fn = shade
_tint_fn = tint