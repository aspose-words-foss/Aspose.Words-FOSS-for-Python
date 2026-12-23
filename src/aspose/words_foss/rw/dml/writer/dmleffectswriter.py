from __future__ import annotations
import math

from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlcolorwriter
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphabileveleffect import DmlAlphaBiLevelEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphainverseeffect import DmlAlphaInverseEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphamodulateeffect import DmlAlphaModulateEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphamodulatefixedeffect import DmlAlphaModulateFixedEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphareplaceeffect import DmlAlphaReplaceEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlbileveleffect import DmlBiLevelEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlblureffect import DmlBlurEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlcolorchangeeffect import DmlColorChangeEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlcolorreplaceeffect import DmlColorReplaceEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffect import DmlEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype import DmlEffectType
    from aspose.words_foss.model.drawing.core.dml.effects.dmlduotoneeffect import DmlDuotoneEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlfilloverlayeffect import DmlFillOverlayEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlhuesaturationluminanceeffect import DmlHueSaturationLuminanceEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlluminanceeffect import DmlLuminanceEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmltinteffect import DmlTintEffect
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    dmlcolorwriter = _lazy_import(globals(), 'dmlcolorwriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolorwriter')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlEffectType = _lazy_import(globals(), 'DmlEffectType', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype', 'DmlEffectType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


def write(effects: list[DmlEffect], writer: IDmlShapeWriterContext) -> None:
    for effect in effects:
        effect_type = effect.type_
        if effect_type == DmlEffectType.AlphaBiLevel:
            write_alpha_bi_level(effect, writer)
        elif effect_type == DmlEffectType.AlphaCeiling:
            write_alpha_ceiling(writer)
        elif effect_type == DmlEffectType.AlphaFloor:
            write_alpha_floor(writer)
        elif effect_type == DmlEffectType.AlphaInverse:
            write_alpha_inverse(effect, writer)
        elif effect_type == DmlEffectType.AlphaModulate:
            write_alpha_modulate(effect, writer)
        elif effect_type == DmlEffectType.AlphaModulateFixed:
            write_alpha_modulate_fixed(effect, writer)
        elif effect_type == DmlEffectType.AlphaReplace:
            write_alpha_replace(effect, writer)
        elif effect_type == DmlEffectType.BiLevel:
            write_bi_level(effect, writer)
        elif effect_type == DmlEffectType.Blur:
            write_blur(effect, writer)
        elif effect_type == DmlEffectType.ColorChange:
            write_color_change(effect, writer)
        elif effect_type == DmlEffectType.ColorReplace:
            write_color_replace(effect, writer)
        elif effect_type == DmlEffectType.Duotone:
            write_duotone(effect, writer)
        elif effect_type == DmlEffectType.FillOverlay:
            write_fill_overlay(effect, writer)
        elif effect_type == DmlEffectType.GrayScale:
            write_gray_scale(writer)
        elif effect_type == DmlEffectType.HueSaturationLuminance:
            write_hue_saturation_luminance(effect, writer)
        elif effect_type == DmlEffectType.Luminance:
            write_luminance(effect, writer)
        elif effect_type == DmlEffectType.Tint:
            write_tint(effect, writer)
        else:
            raise ArgumentException("Unexpected Dml effect type.")


def write_alpha_bi_level(effect: DmlAlphaBiLevelEffect, writer: IDmlShapeWriterContext) -> None:
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    builder = writer.builder
    builder.start_element("a:alphaBiLevel")
    builder.write_attribute(
        "thresh",
        dmlpercentageutil.to_percent_or_dml_percent(effect.threshold, is_iso_strict),
    )
    builder.end_element("a:alphaBiLevel")


def write_alpha_ceiling(writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.write_empty_element("a:alphaCeiling")


def write_alpha_floor(writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.write_empty_element("a:alphaFloor")


def write_alpha_inverse(effect: DmlAlphaInverseEffect, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.start_element("a:alphaInv")
    dmlcolorwriter.write(effect.color, writer)
    builder.end_element("a:alphaInv")


def write_alpha_modulate(effect: DmlAlphaModulateEffect, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.start_element("a:alphaMod")
    builder.start_element("a:cont")
    write(effect.effects_container, writer)
    builder.end_element("a:cont")
    builder.end_element("a:alphaMod")


def write_alpha_modulate_fixed(effect: DmlAlphaModulateFixedEffect, writer: IDmlShapeWriterContext) -> None:
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    amount = effect.amount

    if is_iso_strict:
        # According to spec the type of the alpha value is "ST_PositivePercentage", and
        # value have to be matched for mask "[0-9]+(\.[0-9]+)?%". Mimic MSW behavior
        # and take only integer part of the value.
        # Math.Round(amount, 2, MidpointRounding.AwayFromZero), as .NET 10 computes it.
        if abs(amount) < 1e16:
            scaled = amount * 100.0
            rounded = scaled + math.copysign(0.49999999999999994, scaled)
            amount = math.copysign(float(math.trunc(rounded)), rounded) / 100.0

    builder = writer.builder
    builder.start_element("a:alphaModFix")
    builder.write_attribute(
        "amt",
        dmlpercentageutil.to_percent_or_dml_percent(amount, is_iso_strict),
    )
    builder.end_element("a:alphaModFix")


def write_alpha_replace(effect: DmlAlphaReplaceEffect, writer: IDmlShapeWriterContext) -> None:
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    builder = writer.builder
    builder.start_element("a:alphaRepl")
    builder.write_attribute(
        "a",
        dmlpercentageutil.to_percent_or_dml_percent(effect.alpha, is_iso_strict),
    )
    builder.end_element("a:alphaRepl")


def write_bi_level(effect: DmlBiLevelEffect, writer: IDmlShapeWriterContext) -> None:
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    builder = writer.builder
    builder.start_element("a:biLevel")
    builder.write_attribute(
        "thresh",
        dmlpercentageutil.to_percent_or_dml_percent(effect.threshold, is_iso_strict),
    )
    builder.end_element("a:biLevel")


def write_blur(effect: DmlBlurEffect, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.start_element("a:blur")
    builder.write_attribute("rad", effect.radius)
    builder.write_attribute("grow", effect.grow)
    builder.end_element("a:blur")


def write_color_change(effect: DmlColorChangeEffect, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.start_element("a:clrChange")

    if not effect.consider_alpha_values:
        builder.write_attribute("useA", effect.consider_alpha_values)

    builder.start_element("a:clrFrom")
    dmlcolorwriter.write(effect.source_color, writer)
    builder.end_element("a:clrFrom")

    builder.start_element("a:clrTo")
    dmlcolorwriter.write(effect.destination_color, writer)
    builder.end_element("a:clrTo")

    builder.end_element("a:clrChange")


def write_color_replace(effect: DmlColorReplaceEffect, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.start_element("a:clrRepl")
    dmlcolorwriter.write(effect.color, writer)
    builder.end_element("a:clrRepl")


def write_duotone(effect: DmlDuotoneEffect, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.start_element("a:duotone")
    dmlcolorwriter.write(effect.color_1, writer)
    dmlcolorwriter.write(effect.color_2, writer)
    builder.end_element("a:duotone")


def write_fill_overlay(effect: DmlFillOverlayEffect, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.start_element("a:fillOverlay")
    builder.write_attribute("blend", dmlenum.effect_blend_mode_to_dml(effect.blend))
    dmlfillwriter.write(effect.fill, writer, False)
    builder.end_element("a:fillOverlay")


def write_gray_scale(writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.write_empty_element("a:grayscl")


def write_hue_saturation_luminance(effect: DmlHueSaturationLuminanceEffect, writer: IDmlShapeWriterContext) -> None:
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder = writer.builder
    builder.start_element("a:hsl")
    builder.write_attribute("hue", effect.hue.value)
    builder.write_attribute(
        "lum",
        dmlpercentageutil.to_percent_or_dml_percent(effect.luminance, is_iso_strict),
    )
    builder.write_attribute(
        "sat",
        dmlpercentageutil.to_percent_or_dml_percent(effect.saturation, is_iso_strict),
    )
    builder.end_element("a:hsl")


def write_luminance(effect: DmlLuminanceEffect, writer: IDmlShapeWriterContext) -> None:
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    builder = writer.builder
    builder.start_element("a:lum")

    # Change contrast/bright ranges from (0, 1) to (-1, 1).
    brightness = (effect.brightness * 2) - 1
    if mathutil.double_to_int(dmlpercentageutil.to_dml_percent(brightness)) != 0:
        builder.write_attribute(
            "bright",
            dmlpercentageutil.to_percent_or_dml_percent(brightness, is_iso_strict),
        )
    contrast = (effect.contrast * 2) - 1
    if mathutil.double_to_int(dmlpercentageutil.to_dml_percent(contrast)) != 0:
        builder.write_attribute(
            "contrast",
            dmlpercentageutil.to_percent_or_dml_percent(contrast, is_iso_strict),
        )

    builder.end_element("a:lum")


def write_tint(effect: DmlTintEffect, writer: IDmlShapeWriterContext) -> None:
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    builder = writer.builder
    builder.start_element("a:tint")
    builder.write_attribute(
        "amt",
        dmlpercentageutil.to_percent_or_dml_percent(effect.amount, is_iso_strict),
    )
    builder.write_attribute(
        "hue",
        dmlpercentageutil.to_percent_or_dml_percent(effect.hue, is_iso_strict),
    )
    builder.end_element("a:tint")