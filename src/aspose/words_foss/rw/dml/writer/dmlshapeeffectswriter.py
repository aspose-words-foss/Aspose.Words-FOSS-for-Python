from __future__ import annotations
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlcolorwriter
    from aspose.words_foss.rw.dml.writer import dmleffectswriter
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml.writer import dmlnamespaceutil
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeblureffect import DmlShapeBlurEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapefilloverlayeffect import DmlShapeFillOverlayEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapegloweffect import DmlShapeGlowEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeinnershadoweffect import DmlShapeInnerShadowEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeoutershadoweffect import DmlShapeOuterShadowEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapepresetshadoweffect import DmlShapePresetShadowEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapereflectioneffect import DmlShapeReflectionEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapesoftedgeeffect import DmlShapeSoftEdgeEffect
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    dmlcolorwriter = _lazy_import(globals(), 'dmlcolorwriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolorwriter')
    dmleffectswriter = _lazy_import(globals(), 'dmleffectswriter', 'aspose.words_foss.rw.dml.writer', 'dmleffectswriter')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlnamespaceutil = _lazy_import(globals(), 'dmlnamespaceutil', 'aspose.words_foss.rw.dml.writer', 'dmlnamespaceutil')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')


def write(shapeEffectsCollection: DmlShapeEffectsCollection, writer: IDmlShapeWriterContext, isThemeWriting: bool) -> None:
    if not isThemeWriting:
        # For theme effectLst is required element.
        if shapeEffectsCollection is None:
            return

        # Do not write effects that are inherited from theme for shapes.
        if shapeEffectsCollection.is_theme:
            return

    builder = writer.builder

    tagName = "a:effectLst"
    if shapeEffectsCollection is not None and shapeEffectsCollection.is_effect_dag:
        tagName = "a:effectDag"

    builder.start_element(tagName)

    if shapeEffectsCollection is not None and shapeEffectsCollection.is_effect_dag:
        builder.write_attribute("name", shapeEffectsCollection.dag_name)
        builder.write_attribute_if_not_default(
            "type", dmlenum.effect_dag_type_to_dml(shapeEffectsCollection.dag_type), "sib")

    if shapeEffectsCollection is not None:
        for dmlShapeEffect in shapeEffectsCollection:
            write_effect(dmlShapeEffect, writer)

    builder.end_element(tagName)


def write_blur(shapeBlur: DmlShapeBlurEffect, writer: IDmlShapeWriterContext) -> None:
    dmleffectswriter.write_blur(shapeBlur.blur, writer)


def write_effect(dmlShapeEffect: DmlShapeEffect, writer: IDmlShapeWriterContext) -> None:
    effectType = dmlShapeEffect.effect_type
    if effectType == DmlShapeEffectType.Blur:
        write_blur(dmlShapeEffect, writer)
    elif effectType == DmlShapeEffectType.FillOverlay:
        write_fill_overlay(dmlShapeEffect, writer)
    elif effectType == DmlShapeEffectType.Glow:
        write_glow(dmlShapeEffect, writer, False)
    elif effectType == DmlShapeEffectType.InnerShadow:
        write_inner_shadow(dmlShapeEffect, writer)
    elif effectType == DmlShapeEffectType.OuterShadow:
        write_outer_shadow(dmlShapeEffect, writer, False)
    elif effectType == DmlShapeEffectType.PresetShadow:
        write_preset_shadow(dmlShapeEffect, writer)
    elif effectType == DmlShapeEffectType.Reflection:
        write_reflection(dmlShapeEffect, writer, False)
    elif effectType == DmlShapeEffectType.SoftEdges:
        write_soft_edges(dmlShapeEffect, writer)
    else:
        raise ArgumentException("Unexpected Dml shape effect type.")


def write_fill_overlay(shapeFillOverlay: DmlShapeFillOverlayEffect, writer: IDmlShapeWriterContext) -> None:
    dmleffectswriter.write_fill_overlay(shapeFillOverlay.fill_overlay, writer)


def write_glow(shapeGlow: DmlShapeGlowEffect, writer: IDmlShapeWriterContext, isTextEffect: bool) -> None:
    prefix = "w14" if isTextEffect else "a"
    tagName = prefix + ":glow"

    builder = writer.builder
    builder.start_element(tagName)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "rad"), shapeGlow.radius)
    dmlcolorwriter.write(prefix, shapeGlow.color, writer)
    builder.end_element(tagName)


def write_inner_shadow(shapeInnerShadow: DmlShapeInnerShadowEffect, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.start_element("a:innerShdw")
    builder.write_attribute("blurRad", shapeInnerShadow.blur_radius)
    builder.write_attribute("dist", shapeInnerShadow.distance)
    builder.write_attribute("dir", shapeInnerShadow.direction.value)
    dmlcolorwriter.write(shapeInnerShadow.color, writer)
    builder.end_element("a:innerShdw")


def write_outer_shadow(shapeOuterShadow: DmlShapeOuterShadowEffect, writer: IDmlShapeWriterContext, isTextEffect: bool) -> None:
    prefix = "w14" if isTextEffect else "a"
    tagName = "w14:shadow" if isTextEffect else "a:outerShdw"
    isIsoStrict = writer.compliance == OoxmlComplianceCore.IsoStrict

    # Note: optional attributes are written because
    # MS Word does not process text effects with omitted default attributes properly.
    builder = writer.builder
    builder.start_element(tagName)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "blurRad"),
                            shapeOuterShadow.blur_radius)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "dist"),
                            shapeOuterShadow.distance)

    # Direction value have to be written as integer.
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "dir"),
                            round(shapeOuterShadow.direction.value, 0))
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "sx"),
                            dmlpercentageutil.to_percent_or_dml_percent(shapeOuterShadow.horizontal_scale, isIsoStrict))
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "sy"),
                            dmlpercentageutil.to_percent_or_dml_percent(shapeOuterShadow.vertical_scale, isIsoStrict))
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "kx"),
                            round(shapeOuterShadow.horizontal_skew.value, 0))
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "ky"),
                            round(shapeOuterShadow.vertical_skew.value, 0))
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "algn"),
                            dmlenum.rectangle_alignment_to_dml(shapeOuterShadow.alignment))
    if not shapeOuterShadow.rotate_with_shape:
        builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "rotWithShape"),
                                shapeOuterShadow.rotate_with_shape)

    dmlcolorwriter.write(prefix, shapeOuterShadow.color, writer)
    builder.end_element(tagName)


def write_preset_shadow(shapePresetShadow: DmlShapePresetShadowEffect, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.start_element("a:prstShdw")
    builder.write_attribute("prst", dmlenum.preset_shadow_to_dml(shapePresetShadow.preset_shadow))
    builder.write_attribute("dist", shapePresetShadow.distance)
    builder.write_attribute("dir", round(shapePresetShadow.direction.value, 0))
    dmlcolorwriter.write(shapePresetShadow.color, writer)
    builder.end_element("a:prstShdw")


def write_reflection(shapeReflection: DmlShapeReflectionEffect, writer: IDmlShapeWriterContext, isTextEffect: bool) -> None:
    prefix = "w14" if isTextEffect else "a"
    tagName = prefix + ":reflection"
    isIsoStrict = writer.compliance == OoxmlComplianceCore.IsoStrict

    # Note: optional attributes are written because
    # MS Word does not process text effects with omitted default attributes properly.
    builder = writer.builder
    builder.start_element(tagName)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "blurRad"),
                            shapeReflection.blur_radius)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "stA"),
                            dmlpercentageutil.to_percent_or_dml_percent(shapeReflection.start_alpha, isIsoStrict))
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "stPos"),
                            dmlpercentageutil.to_percent_or_dml_percent(shapeReflection.start_position, isIsoStrict))
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "endA"),
                            dmlpercentageutil.to_percent_or_dml_percent(shapeReflection.end_alpha, isIsoStrict))
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "endPos"),
                            dmlpercentageutil.to_percent_or_dml_percent(shapeReflection.end_position, isIsoStrict))
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "dist"),
                            shapeReflection.distance)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "dir"),
                            shapeReflection.direction.value)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "fadeDir"),
                            shapeReflection.fade_direction.value)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "sx"),
                            dmlpercentageutil.to_percent_or_dml_percent(shapeReflection.horizontal_scale, isIsoStrict))
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "sy"),
                            dmlpercentageutil.to_percent_or_dml_percent(shapeReflection.vertical_scale, isIsoStrict))
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "kx"),
                            shapeReflection.horizontal_skew.value)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "ky"),
                            shapeReflection.vertical_skew.value)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "algn"),
                            dmlenum.rectangle_alignment_to_dml(shapeReflection.alignment))
    if not shapeReflection.rotate_with_shape:
        builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "rotWithShape"),
                                shapeReflection.rotate_with_shape)
    builder.end_element(tagName)


def write_soft_edges(shapeSoftEdge: DmlShapeSoftEdgeEffect, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.write_element_with_attributes("a:softEdge", "rad", shapeSoftEdge.radius)