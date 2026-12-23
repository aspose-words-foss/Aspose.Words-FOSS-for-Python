from __future__ import annotations
from aspose.foundation.base.language import Language
from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import localeclassifier
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.drawing.core.dml.text.dmlcapitalization import DmlCapitalization
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.text.dmlfont import DmlFont
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesids import DmlRunPropertiesIds
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
    from aspose.words_foss.apsbuilder.dml.text.layout.dmltextfontrepository import get_type_face
    from aspose.words_foss.model.drawing.core.dml.common.dmltextpoints import DmlTextPoints
    from aspose.words_foss.model.drawing.core.dml.text.dmltextstrike import DmlTextStrike
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.math.mathstyle import MathStyle
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.text.runverticalalignment import RunVerticalAlignment
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
    from aspose.words_foss.model.themes.theme import Theme
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    localeclassifier = _lazy_import(globals(), 'localeclassifier', 'aspose.foundation.base', 'localeclassifier')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    DmlCapitalization = _lazy_import(globals(), 'DmlCapitalization', 'aspose.words_foss.model.drawing.core.dml.text.dmlcapitalization', 'DmlCapitalization')
    DmlColor = _lazy_import(globals(), 'DmlColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolor', 'DmlColor')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlFont = _lazy_import(globals(), 'DmlFont', 'aspose.words_foss.model.drawing.core.dml.text.dmlfont', 'DmlFont')
    DmlRunProperties = _lazy_import(globals(), 'DmlRunProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties', 'DmlRunProperties')
    DmlRunPropertiesIds = _lazy_import(globals(), 'DmlRunPropertiesIds', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesids', 'DmlRunPropertiesIds')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')
    get_type_face = _lazy_import(globals(), 'get_type_face', 'aspose.words_foss.apsbuilder.dml.text.layout.dmltextfontrepository', 'get_type_face')
    DmlTextPoints = _lazy_import(globals(), 'DmlTextPoints', 'aspose.words_foss.model.drawing.core.dml.common.dmltextpoints', 'DmlTextPoints')
    DmlTextStrike = _lazy_import(globals(), 'DmlTextStrike', 'aspose.words_foss.model.drawing.core.dml.text.dmltextstrike', 'DmlTextStrike')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    MathStyle = _lazy_import(globals(), 'MathStyle', 'aspose.words_foss.model.math.mathstyle', 'MathStyle')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    RunVerticalAlignment = _lazy_import(globals(), 'RunVerticalAlignment', 'aspose.words_foss.model.text.runverticalalignment', 'RunVerticalAlignment')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')

__converting_font_attributes: list[int] = [
    190, 220, 150, 230, 270, 235, 240, 60, 70, 140, 300, 80, 120, 110, 210, 160, 830, 20, 825, 810,
    815, 820, 340, 390, 380, 730,
]


def _double_to_int32(value: float) -> int:
    # C# (int) of a double: truncates toward zero, saturates, NaN gives 0.
    if value != value:
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


def clear_property(properties: DmlRunProperties, fontAttr: int) -> None:
    match fontAttr:
        case fontattr.Size | fontattr.SizeBi:
            property_id = DmlRunPropertiesIds.FontSize
        case fontattr.Kerning:
            property_id = DmlRunPropertiesIds.Kerning
        case fontattr.Spacing:
            property_id = DmlRunPropertiesIds.Spacing
        case fontattr.NameAscii:
            property_id = DmlRunPropertiesIds.LatinFont
        case fontattr.NameBi:
            property_id = DmlRunPropertiesIds.ComplexScriptFont
        case fontattr.NameFarEast:
            property_id = DmlRunPropertiesIds.EastAsianFont
        case fontattr.NameOther:
            property_id = DmlRunPropertiesIds.SymbolFont
        case fontattr.Bold | fontattr.BoldBi:
            property_id = DmlRunPropertiesIds.Bold
        case fontattr.Italic | fontattr.ItalicBi:
            property_id = DmlRunPropertiesIds.Italics
        case fontattr.Underline:
            property_id = DmlRunPropertiesIds.Underline
        case fontattr.DoubleStrikeThrough:
            if properties.strikethrough != DmlTextStrike.Double:
                return
            property_id = DmlRunPropertiesIds.Strikethrough
        case fontattr.StrikeThrough:
            if properties.strikethrough != DmlTextStrike.Single:
                return
            property_id = DmlRunPropertiesIds.Strikethrough
        case fontattr.AllCaps:
            if properties.capitalization != DmlCapitalization.All:
                return
            property_id = DmlRunPropertiesIds.Capitalization
        case fontattr.SmallCaps:
            if properties.capitalization != DmlCapitalization.Small:
                return
            property_id = DmlRunPropertiesIds.Capitalization
        case fontattr.Color:
            property_id = DmlRunPropertiesIds.Fill
        case fontattr.HighlightColor:
            property_id = DmlRunPropertiesIds.HighlightColor
        case fontattr.LocaleId | fontattr.LocaleIdBi | fontattr.LocaleIdFarEast:
            property_id = DmlRunPropertiesIds.Language
        case _:
            # Attributes that cannot be applied to chart title, or that
            # DmlRunProperties cannot set.
            return
    properties.remove(property_id)


def convert_to_dml_run_properties(runPr: RunPr, theme: Theme) -> DmlRunProperties:
    dml_run_pr = DmlRunProperties()
    for font_attribute in __converting_font_attributes:
        value = runPr[font_attribute]
        if value is not None:
            set_property(dml_run_pr, font_attribute, value, theme)
    return dml_run_pr


def convert_to_run_pr(dmlRunPr: DmlRunProperties, theme: Theme) -> RunPr:
    run_pr = RunPr()
    for font_attribute in __converting_font_attributes:
        value = get_property(dmlRunPr, font_attribute, theme, False)
        if value is not None:
            run_pr.set_attr(font_attribute, value)
    return run_pr


def create_complex_font_name(font: DmlFont, defaultFont: ThemeFontCore, theme: Theme) -> ComplexFontName:
    typeface = get_type_face(font.text_typeface, theme) if font is not None else ""
    if stringutil.has_chars(typeface):
        return ComplexFontName.from_name(typeface)
    return ComplexFontName.from_theme(defaultFont)


def get_effect_glow(properties: DmlRunProperties) -> object:
    if properties.effects is None:
        return None
    glow_effect = properties.effects[DmlShapeEffectType.Glow]
    if glow_effect is None:
        return None
    return None  # FOSS


def get_effect_outline(properties: DmlRunProperties) -> object:
    raise NotSupportedException("FOSS")


def get_effect_reflection(properties: DmlRunProperties) -> DmlShapeEffect:
    if properties.effects is None:
        return None
    reflection_effect = properties.effects[DmlShapeEffectType.Reflection]
    return reflection_effect.clone() if reflection_effect is not None else None


def get_effect_shadow(properties: DmlRunProperties) -> object:
    if properties.effects is None:
        return None
    shadow_effect = properties.effects[DmlShapeEffectType.OuterShadow]
    if shadow_effect is None:
        return None
    return None  # FOSS


def get_font_attr_locale_id(language: Language) -> int:
    locale = int(language)
    if localeclassifier.is_arabic(locale):
        return fontattr.LocaleIdBi
    if localeclassifier.is_chinese_or_japanese(locale):
        return fontattr.LocaleIdFarEast
    return fontattr.LocaleId


def get_property(properties: DmlRunProperties, fontAttr: int, theme: Theme, isForApi: bool) -> object:
    match fontAttr:
        case fontattr.Size | fontattr.SizeBi:
            # Multiply by 2 because half-points units must be used.
            return _double_to_int32(properties.font_size.value_in_points * 2)
        case fontattr.Kerning:
            # Multiply by 2 because half-points units must be used.
            return _double_to_int32(properties.kerning.value_in_points * 2)
        case fontattr.Spacing:
            # Get spacing between characters in twips.
            return convertutilcore.point_to_twip(properties.spacing.value_in_points)
        case fontattr.NameAscii:
            return create_complex_font_name(properties.latin_font, ThemeFontCore.MinorHAnsi, theme)
        case fontattr.NameBi:
            return create_complex_font_name(properties.complex_script_font, ThemeFontCore.MinorBidi, theme)
        case fontattr.NameFarEast:
            return create_complex_font_name(properties.east_asian_font, ThemeFontCore.MinorEastAsia, theme)
        case fontattr.NameOther:
            # If Symbol font is omitted, use Latin font instead.
            symbol_font = properties.symbol_font if properties.symbol_font is not None else properties.latin_font
            return create_complex_font_name(symbol_font, ThemeFontCore.MinorHAnsi, theme)
        case fontattr.Bold | fontattr.BoldBi:
            return AttrBoolEx.from_bool(properties.bold)
        case fontattr.Italic | fontattr.ItalicBi:
            return AttrBoolEx.from_bool(properties.italics)
        case fontattr.Underline:
            return properties.underline
        case fontattr.DoubleStrikeThrough:
            return AttrBoolEx.from_bool(properties.strikethrough == DmlTextStrike.Double)
        case fontattr.StrikeThrough:
            return AttrBoolEx.from_bool(properties.strikethrough == DmlTextStrike.Single)
        case fontattr.AllCaps:
            return AttrBoolEx.from_bool(properties.capitalization == DmlCapitalization.All)
        case fontattr.SmallCaps:
            return AttrBoolEx.from_bool(properties.capitalization == DmlCapitalization.Small)
        case fontattr.VerticalAlignment:
            return get_vertical_alignment(properties)
        case fontattr.Color:
            return get_solid_fill_color(properties, theme)
        case fontattr.EffectFill:
            # Outline and Fill of text are set through effects.
            if properties.fill is not None:
                return properties.fill if isForApi else None  # FOSS: DmlTextEffectsHelper is gone
            return None
        case fontattr.HighlightColor:
            if properties.highlight_color is not None:
                return properties.highlight_color.create_dr_color(theme, None)
            return None
        case fontattr.EffectOutline:
            return get_effect_outline(properties)
        case fontattr.EffectGlow:
            return get_effect_glow(properties)
        case fontattr.EffectShadow:
            return get_effect_shadow(properties)
        case fontattr.EffectReflection:
            return get_effect_reflection(properties)
        case fontattr.LocaleId | fontattr.LocaleIdBi | fontattr.LocaleIdFarEast:
            if isForApi or get_font_attr_locale_id(properties.language) == fontAttr:
                return int(properties.language)
            return None
        case _:
            # Attributes that cannot be applied to chart title, or that
            # DmlRunProperties cannot set.
            return None


def get_solid_fill_color(properties: DmlRunProperties, theme: Theme) -> object:
    if properties.fill is None or properties.fill.dml_fill_type != DmlFillType.SolidFill:
        return None
    # If fill is solid set text color, required for proper color rendering in Math,
    # because DmlEffects in math is not yet supported.
    solid_fill = properties.fill
    color = solid_fill.color.create_dr_color(theme, None)
    if color.a == 0 and solid_fill.color.alpha is None:
        color = DrColor(0xff, color)
    return color


def get_vertical_alignment(properties: DmlRunProperties) -> object:
    if mathutil.are_equal(properties.baseline, 0):
        return RunVerticalAlignment.Baseline
    # WORDSNET-16973 The text with the specified baseline should be rendered as "subscript" or
    # "superscript".
    return RunVerticalAlignment.Subscript if properties.baseline < 0 else RunVerticalAlignment.Superscript


def is_property_specified(properties: DmlRunProperties, fontAttr: int) -> bool:
    match fontAttr:
        case fontattr.Size | fontattr.SizeBi:
            return properties.is_property_specified(DmlRunPropertiesIds.FontSize)
        case fontattr.Kerning:
            return properties.is_property_specified(DmlRunPropertiesIds.Kerning)
        case fontattr.Spacing:
            return properties.is_property_specified(DmlRunPropertiesIds.Spacing)
        case fontattr.NameAscii:
            return properties.is_property_specified(DmlRunPropertiesIds.LatinFont)
        case fontattr.NameBi:
            return properties.is_property_specified(DmlRunPropertiesIds.ComplexScriptFont)
        case fontattr.NameFarEast:
            return properties.is_property_specified(DmlRunPropertiesIds.EastAsianFont)
        case fontattr.NameOther:
            return properties.is_property_specified(DmlRunPropertiesIds.SymbolFont)
        case fontattr.Bold | fontattr.BoldBi:
            return properties.is_property_specified(DmlRunPropertiesIds.Bold)
        case fontattr.Italic | fontattr.ItalicBi:
            return properties.is_property_specified(DmlRunPropertiesIds.Italics)
        case fontattr.Underline:
            return properties.is_property_specified(DmlRunPropertiesIds.Underline)
        case fontattr.DoubleStrikeThrough | fontattr.StrikeThrough:
            return properties.is_property_specified(DmlRunPropertiesIds.Strikethrough)
        case fontattr.AllCaps | fontattr.SmallCaps:
            return properties.is_property_specified(DmlRunPropertiesIds.Capitalization)
        case fontattr.VerticalAlignment:
            return properties.is_property_specified(DmlRunPropertiesIds.Baseline)
        case fontattr.Color | fontattr.EffectFill:
            return properties.is_property_specified(DmlRunPropertiesIds.Fill)
        case fontattr.HighlightColor:
            return properties.is_property_specified(DmlRunPropertiesIds.HighlightColor)
        case fontattr.EffectOutline:
            return properties.is_property_specified(DmlRunPropertiesIds.Outline)
        case fontattr.EffectGlow:
            return properties.effects is not None and properties.effects[DmlShapeEffectType.Glow] is not None
        case fontattr.EffectShadow:
            return properties.effects is not None and properties.effects[DmlShapeEffectType.OuterShadow] is not None
        case fontattr.EffectReflection:
            return properties.effects is not None and properties.effects[DmlShapeEffectType.Reflection] is not None
        case fontattr.LocaleId | fontattr.LocaleIdBi | fontattr.LocaleIdFarEast:
            return properties.is_property_specified(DmlRunPropertiesIds.Language)
        case _:
            return False


def is_property_supported(fontAttr: int) -> bool:
    return fontAttr in (
        fontattr.Size, fontattr.SizeBi, fontattr.Kerning, fontattr.Spacing,
        fontattr.NameAscii, fontattr.NameBi, fontattr.NameFarEast, fontattr.NameOther,
        fontattr.Bold, fontattr.BoldBi, fontattr.Italic, fontattr.ItalicBi,
        fontattr.Underline, fontattr.DoubleStrikeThrough, fontattr.StrikeThrough,
        fontattr.AllCaps, fontattr.SmallCaps, fontattr.VerticalAlignment,
        fontattr.Color, fontattr.EffectFill, fontattr.HighlightColor,
        fontattr.EffectOutline, fontattr.EffectGlow, fontattr.EffectShadow,
        fontattr.EffectReflection, fontattr.LocaleId, fontattr.LocaleIdBi,
        fontattr.LocaleIdFarEast,
    )


def set_property(properties: DmlRunProperties, fontAttr: int, value: object, theme: Theme) -> None:
    match fontAttr:
        case fontattr.Size | fontattr.SizeBi:
            v = int(value)
            half = abs(v) // 2 if v >= 0 else -(abs(v) // 2)
            properties.font_size = DmlTextPoints(half * 100)
        case fontattr.Kerning:
            v = int(value)
            half = abs(v) // 2 if v >= 0 else -(abs(v) // 2)
            properties.kerning = DmlTextPoints(half * 100)
        case fontattr.Spacing:
            properties.spacing = DmlTextPoints(
                _double_to_int32(convertutilcore.twip_to_point(int(value)) * 100))
        case fontattr.NameAscii:
            properties.latin_font = DmlFont()
            properties.latin_font.text_typeface = ComplexFontName.resolve(value, theme)
        case fontattr.NameBi:
            properties.complex_script_font = DmlFont()
            properties.complex_script_font.text_typeface = ComplexFontName.resolve(value, theme)
        case fontattr.NameFarEast:
            properties.east_asian_font = DmlFont()
            properties.east_asian_font.text_typeface = ComplexFontName.resolve(value, theme)
        case fontattr.NameOther:
            properties.symbol_font = DmlFont()
            properties.symbol_font.text_typeface = ComplexFontName.resolve(value, theme)
        case fontattr.Bold | fontattr.BoldBi:
            properties.bold = value.to_bool()
        case fontattr.Italic | fontattr.ItalicBi:
            properties.italics = value.to_bool()
        case fontattr.Underline:
            properties.underline = Underline(value)
        case fontattr.MathStyle:
            style = MathStyle(value)
            if style == MathStyle.Plain:
                properties.bold = False
                properties.italics = False
            elif style == MathStyle.Bold:
                properties.bold = True
                properties.italics = False
            elif style == MathStyle.Italic:
                properties.bold = False
                properties.italics = True
            elif style == MathStyle.BoldItalic:
                properties.bold = True
                properties.italics = True
        case fontattr.DoubleStrikeThrough:
            is_on = value.to_bool()
            if is_on != (properties.strikethrough == DmlTextStrike.Double):
                properties.strikethrough = DmlTextStrike.Double if is_on else DmlTextStrike.No
        case fontattr.StrikeThrough:
            is_on = value.to_bool()
            if is_on != (properties.strikethrough == DmlTextStrike.Single):
                properties.strikethrough = DmlTextStrike.Single if is_on else DmlTextStrike.No
        case fontattr.AllCaps:
            is_on = value.to_bool()
            if is_on != (properties.capitalization == DmlCapitalization.All):
                properties.capitalization = DmlCapitalization.All if is_on else DmlCapitalization.None_
        case fontattr.SmallCaps:
            is_on = value.to_bool()
            if is_on != (properties.capitalization == DmlCapitalization.Small):
                properties.capitalization = DmlCapitalization.Small if is_on else DmlCapitalization.None_
        case fontattr.Color:
            properties.fill = DmlSolidFill(DmlHexRgbColor.from_dr_color(value))
        case fontattr.LocaleId | fontattr.LocaleIdBi | fontattr.LocaleIdFarEast:
            properties.language = Language(value)
        case fontattr.VerticalAlignment:
            # MS Word uses these defaults in its Font dialog.
            superscript_offset = 0.3
            subscript_offset = -0.25
            alignment = RunVerticalAlignment(value)
            if alignment == RunVerticalAlignment.Superscript:
                properties.baseline = superscript_offset
            elif alignment == RunVerticalAlignment.Subscript:
                properties.baseline = subscript_offset
            else:
                properties.baseline = 0.0
        case fontattr.HighlightColor:
            properties.highlight_color = DmlColor.create_from_dr_color(value)
        case fontattr.EffectFill:
            properties.fill = value
        case _:
            # Attributes that cannot be applied to chart title, or that
            # DmlRunProperties cannot set: nothing to do.
            pass