from __future__ import annotations
from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_2 import get_text
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.borders.shading import Shading
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import concat_bool
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_alignment
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_bool
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_indent
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_line_spacing
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_number_style
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_numbering
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_para_border
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_paragraph
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_section
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_section_start
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_tab_alignment
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_tab_stop
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import twip_to_cm
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_2 import concat_bool_ex
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_2 import concat_property_name
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_2 import format_bool_ex
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_2 import format_font
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_2 import format_underline
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_2 import format_vertical_alignment
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_2 import get_culture_info_safe
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_2 import get_other_font_name
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import NumberFormatting
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.settings.measurementunits import MeasurementUnits
    from aspose.words_foss.model.borders.textureindex import TextureIndex
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    MeasurementUnits = _lazy_import(globals(), 'MeasurementUnits', 'aspose.words_foss.model.settings.measurementunits', 'MeasurementUnits')
    TextureIndex = _lazy_import(globals(), 'TextureIndex', 'aspose.words_foss.model.borders.textureindex', 'TextureIndex')

__known_colors: dict[DrColor, str] = {}


def _double_text(value: float) -> str:
    return NumberFormatting.double(value, "G", CultureInfo.current_culture)


def are_equal(border1: Border, border2: Border) -> bool:
    if border1 is None or border2 is None:
        return False

    return bool(
        (border1.line_style == border2.line_style)
        and mathutil.are_equal(border1.line_width, border2.line_width)
        and border1.color_internal.equals(border2.color_internal)
        and (border1.frame == border2.frame)
        and (border1.shadow == border2.shadow)
        and (border1.theme_color_internal == border2.theme_color_internal)
        and (border1.theme_shade == border2.theme_shade)
        and (border1.theme_tint == border2.theme_tint)
    )


def concat(sb: StringBuilder, text: str) -> None:
    if not stringutil.has_chars(text):
        return

    if sb.length > 0:
        sb.append(", ")

    sb.append(text)


def format_border(name: str, border: Border) -> str:
    if border is None:
        return ""

    name_text = "" if name is None else name
    shadow_text = "Shadowed " if border.shadow else ""
    line_style_text = format_line_style(border.line_style)
    color_text = format_color(border.color_internal, border.theme_color_internal)
    line_width_text = _double_text(border.line_width)
    return f"{name_text}: ({shadow_text}{line_style_text}, {color_text}, {line_width_text} pt Line width)"


def format_color(color: object, themeColor: object) -> str:
    if themeColor is None:
        drColor = color
        if drColor.is_empty:
            return "Auto"

        knownColorText = dictionaryextension.get_value_or_null(__known_colors, color)

        if knownColorText is not None and stringutil.has_chars(knownColorText):
            return knownColorText
        return f"Custom Color(RGB({drColor.r},{drColor.g},{drColor.b}))"

    # Color is theme color.
    if themeColor == "accent1":
        return "Accent 1"
    if themeColor == "accent2":
        return "Accent 2"
    if themeColor == "accent3":
        return "Accent 3"
    if themeColor == "accent4":
        return "Accent 4"
    if themeColor == "accent5":
        return "Accent 5"
    if themeColor == "accent6":
        return "Accent 6"
    if themeColor == "text1":
        return "Text 1"
    if themeColor == "text2":
        return "Text 2"
    if themeColor == "background1":
        return "Background 1"
    if themeColor == "background2":
        return "Background 2"

    return ""


def format_line_style(lineStyle: LineStyle) -> str:
    if lineStyle == LineStyle.Single:
        return "Single solid line"
    if lineStyle == LineStyle.DashLargeGap:
        return "Dashed (large gap)"
    if lineStyle == LineStyle.Dot:
        return "Dotted"
    if lineStyle == LineStyle.DashSmallGap:
        return "Dashed (small gap)"
    if lineStyle == LineStyle.Triple:
        return "Triple solid lines"
    if lineStyle == LineStyle.DashDotStroker:
        return "Dash dot (stroked)"
    if lineStyle == LineStyle.DotDotDash:
        return "Dash dot dot"
    if lineStyle == LineStyle.DoubleWave:
        return "Double wavy"

    return ""


def format_measurement_value(measurementUnit: MeasurementUnits, value: int) -> str:
    converted_value = twip_to_measurement_units(measurementUnit, value)

    if measurementUnit == MeasurementUnits.Centimeters:
        return _double_text(round(converted_value, 2)) + " cm"
    if measurementUnit == MeasurementUnits.Inches:
        return _double_text(round(converted_value, 2)) + '"'
    if measurementUnit == MeasurementUnits.Millimeters:
        return _double_text(round(converted_value, 1)) + " mm"
    if measurementUnit == MeasurementUnits.Picas:
        return _double_text(round(converted_value, 1)) + " pi"
    if measurementUnit == MeasurementUnits.Points:
        return _double_text(round(converted_value, 0)) + " pt"

    return ""


def format_shading(shading: Shading) -> str:
    sb = StringBuilder()

    texture = shading.texture
    texture_text = format_texture_index(texture)

    if texture == TextureIndex.TextureSolid:
        color_text = format_color(shading.foreground_pattern_color_internal, shading.theme_color)
        concat(sb, f"Pattern: {texture_text} ({color_text})")
    elif texture == TextureIndex.TextureNone:
        color_text = format_color(shading.background_pattern_color_internal, shading.theme_fill)
        concat(sb, f"Pattern: {texture_text} ({color_text})")
    else:
        foreground_text = format_color(shading.foreground_pattern_color_internal, shading.theme_color)
        background_text = format_color(shading.background_pattern_color_internal, shading.theme_fill)
        concat(sb, f"Pattern: {texture_text} ({foreground_text} Foreground, {background_text} Background)")

    return sb.to_string()


def format_texture_index(textureIndex: TextureIndex) -> str:
    if textureIndex == TextureIndex.TextureSolid:
        return "Solid (100%)"
    if textureIndex == TextureIndex.TextureNone:
        return "Clear"
    if textureIndex == TextureIndex.Texture20Percent:
        return "20%"
    if textureIndex == TextureIndex.Texture62Pt5Percent:
        return "62.5%"
    if textureIndex == TextureIndex.Texture12Pt5Percent:
        return "12.5%"
    if textureIndex == TextureIndex.TextureDarkCross:
        return "Dk Grid"
    if textureIndex == TextureIndex.TextureCross:
        return "Lt Grid"
    if textureIndex == TextureIndex.TextureDarkHorizontal:
        return "Dk Horizontal"
    if textureIndex == TextureIndex.TextureDiagonalCross:
        return "Lt Trellis"

    return ""


def twip_to_measurement_units(measurementUnit: MeasurementUnits, value: int) -> float:
    if measurementUnit == MeasurementUnits.Centimeters:
        return convertutilcore.twip_to_cm(value)
    if measurementUnit == MeasurementUnits.Inches:
        return convertutilcore.twip_to_inch(value)
    if measurementUnit == MeasurementUnits.Millimeters:
        return convertutilcore.twip_to_mm(value)
    if measurementUnit == MeasurementUnits.Picas:
        return convertutilcore.twip_to_picas(value)
    if measurementUnit == MeasurementUnits.Points:
        return convertutilcore.twip_to_point(value)

    return float("nan")


def _static_init() -> None:
    __known_colors[DrColor.from_argb(0xC0, 0x00, 0x00)] = "Dark Red"
    __known_colors[DrColor.from_argb(0xFF, 0xFF, 0x00)] = "Yellow"
    __known_colors[DrColor.from_argb(0xFF, 0x00, 0x00)] = "Red"
    __known_colors[DrColor.from_argb(0x00, 0xB0, 0x50)] = "Green"
    __known_colors[DrColor.from_argb(0x92, 0xD0, 0x50)] = "Light Green"
    __known_colors[DrColor.from_argb(0x70, 0x30, 0xA0)] = "Purple"
    __known_colors[DrColor.from_argb(0x00, 0x20, 0x60)] = "Dark Blue"
    __known_colors[DrColor.from_argb(0x00, 0x70, 0xC0)] = "Blue"
    __known_colors[DrColor.from_argb(0xFF, 0xC0, 0x00)] = "Orange"
    __known_colors[DrColor.from_argb(0x00, 0x00, 0x00)] = "Black"


_static_init()