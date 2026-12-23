from __future__ import annotations
from aspose.words_foss.model.drawing.core.fillutil_partial_part_1 import dml_rectangle_to_texture_alignment, get_pattern_name, hatch_style_to_pattern_type, texture_to_dml_rectangle_alignment
from aspose.words_foss.model.drawing.core.fillutil_partial_part_2 import get_fill_color, get_pattern_bytes, get_pattern_type, get_texture_by_hash, get_texture_bytes, get_texture_name, get_texture_title
import math
import threading

from aspose.words_foss.model.drawing.core.dml.colors.dmlschemecolor import DmlSchemeColor
from aspose.words_foss.model.themes.themecolor import ThemeColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.fillutil_partial_part_1 import get_hatch_style
    from aspose.words_foss.model.drawing.core.fillutil_partial_part_2 import load_resource
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.drawing.drcolor import DrColor
else:
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')

__default_theme: 'Theme' = None
__default_theme_sync_root: threading.RLock = threading.RLock()
__resource_bytes_cache: StringToObjDictionary[list[int]] = None
__resource_bytes_cache_sync_root: threading.RLock = threading.RLock()


def _cast_int32(value: float) -> int:
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


def default_theme() -> 'Theme':
    global __default_theme
    if __default_theme is None:
        with __default_theme_sync_root:
            from aspose.words_foss.rw.factories import readerfactory
            default_theme_provider = readerfactory.create_default_theme_provider()
            __default_theme = default_theme_provider.get_default_theme()
    return __default_theme


def native_to_theme_color(nativeColor: DrColor, theme: 'Theme') -> ThemeColor:
    theme_colors = [
        ThemeColor.Accent1, ThemeColor.Accent2, ThemeColor.Accent3, ThemeColor.Accent4, ThemeColor.Accent5,
        ThemeColor.Accent6, ThemeColor.Light1, ThemeColor.Light2, ThemeColor.Dark1, ThemeColor.Dark2,
        ThemeColor.Text1, ThemeColor.Text2, ThemeColor.Background1, ThemeColor.Background2,
        ThemeColor.FollowedHyperlink, ThemeColor.Hyperlink,
    ]

    if nativeColor is None:
        return ThemeColor.None_

    for theme_color in theme_colors:
        cur_color = theme_to_native_color(theme_color, theme)
        if cur_color.equals(nativeColor):
            return theme_color

    return ThemeColor.None_


def resource_bytes_cache() -> StringToObjDictionary[list[int]]:
    global __resource_bytes_cache
    if __resource_bytes_cache is None:
        with __resource_bytes_cache_sync_root:
            if __resource_bytes_cache is None:
                __resource_bytes_cache = StringToObjDictionary()
    return __resource_bytes_cache


def round_near(value: float) -> int:
    if math.isnan(value):
        return 0
    if math.isinf(value):
        return 2147483647 if value > 0 else -2147483648
    magnitude = abs(value)
    whole = math.floor(magnitude)
    if magnitude - whole >= 0.5:
        whole += 1
    if value < 0:
        whole = -whole
    return max(-2147483648, min(2147483647, whole))


def theme_to_native_color(themeColor: ThemeColor, theme: 'Theme') -> DrColor:
    # Word VBA resets wdNotThemeColor to Color.White.
    if themeColor == ThemeColor.None_:
        return DrColor.White

    scheme_color = DmlSchemeColor(themeColor)

    if theme is None:
        theme = default_theme()

    return scheme_color.create_dr_color(theme, None)


def vml_shade(color: DrColor, modifier: int) -> DrColor:
    shade_factor = 1.0 - (modifier / 255.0)

    return DrColor.from_argb(
        _cast_int32(color.r * (1 - shade_factor)),
        _cast_int32(color.g * (1 - shade_factor)),
        _cast_int32(color.b * (1 - shade_factor)))


def vml_tint(color: DrColor, modifier: int) -> DrColor:
    tint_factor = 1.0 - (modifier / 255.0)

    return DrColor.from_argb(
        round_near(color.r + (255 - color.r) * tint_factor),
        round_near(color.g + (255 - color.g) * tint_factor),
        round_near(color.b + (255 - color.b) * tint_factor))


def vml_tint_and_shade_modifier(value: float) -> int:
    return round_near(255 * (1 - abs(value)))