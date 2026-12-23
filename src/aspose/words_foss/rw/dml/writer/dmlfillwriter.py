from __future__ import annotations
from typing import overload




from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientstop import DmlGradientStop
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.rw.dml.writer import dmlcolorwriter
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.words_foss.rw.dml.writer import dmlwriterutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblip import DmlBlip
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfilltile import DmlBlipFillTile
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlcompressionstate import DmlCompressionState
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill import DmlGradientFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill import DmlPatternFill
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    dmlcolorwriter = _lazy_import(globals(), 'dmlcolorwriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolorwriter')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')
    dmlwriterutil = _lazy_import(globals(), 'dmlwriterutil', 'aspose.words_foss.rw.dml.writer', 'dmlwriterutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlBlipFillTile = _lazy_import(globals(), 'DmlBlipFillTile', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfilltile', 'DmlBlipFillTile')
    DmlColor = _lazy_import(globals(), 'DmlColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolor', 'DmlColor')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')
    DmlCompressionState = _lazy_import(globals(), 'DmlCompressionState', 'aspose.words_foss.model.drawing.core.dml.fills.dmlcompressionstate', 'DmlCompressionState')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')


@overload
def write(fill: DmlFill, writer: IDmlShapeWriterContext, isTextEffect: bool, /) -> None: ...
@overload
def write(fill: DmlFill, writer: IDmlShapeWriterContext, isTextEffect: bool, writePlaceholderColor: bool, /) -> None: ...
def write(fill: DmlFill, writer: IDmlShapeWriterContext, isTextEffect: bool, writePlaceholderColor: bool = ..., /) -> None:
    if writePlaceholderColor is ...:
        writePlaceholderColor = False
    if fill is None:
        return

    fill_type = fill.dml_fill_type
    if fill_type == DmlFillType.BlipFill:
        write_dml_blip_fill("a", fill, writer)
    elif fill_type == DmlFillType.GradientFill:
        write_dml_gradient_fill(fill, writer, isTextEffect)
    elif fill_type == DmlFillType.GroupFill:
        write_group_fill(writer)
    elif fill_type == DmlFillType.NoFill:
        write_dml_no_fill(writer, isTextEffect)
    elif fill_type == DmlFillType.PatternFill:
        write_dml_pattern_fill(fill, writer, writePlaceholderColor)
    elif fill_type == DmlFillType.SolidFill:
        write_dml_solid_fill(fill, writer, isTextEffect)
    elif fill_type == DmlFillType.StyleFill:
        # If fill isn't specified then use the fill provided by the shape's style.
        # So we have nothing to write here.
        pass
    else:
        raise ArgumentException("Unexpected Dml fill type.")


def write_blip(blip: DmlBlip, writer: IDmlShapeWriterContext, name: str) -> None:
    from aspose.words_foss.rw.dml.writer import dmleffectswriter
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter

    builder = writer.builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_element(name)

    write_blip_image(blip, writer)

    if blip.compression_state != DmlCompressionState.Email:
        builder.write_attribute("cstate", dmlenum.compression_state_to_dml(blip.compression_state))

    builder.write_attribute("xmlns:r", DocxNamespaces.get_namespace(DocxNamespace.Relationships, is_iso_strict))

    dmleffectswriter.write(blip.effects, writer)
    dmlextensionlistwriter.write(blip.extensions, writer)

    builder.end_element(name)


def write_blip_image(blip: DmlBlip, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    # WORDSNET-17960 If the length of the embedded image is zero, then there is nothing to write.
    if blip.has_embed_image:
        image_id = writer.write_image_bin_data(blip.embed_image)
        builder.write_attribute("r:embed", image_id)
    if stringutil.has_chars(blip.image_link):
        image_link_id = writer.write_image_link(blip.image_link)
        builder.write_attribute("r:link", image_link_id)


def write_dml_blip_fill(prefix: str, blipFill: DmlBlipFill, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    tag_name = f"{prefix}:blipFill"

    builder.start_element(tag_name)

    # If not present or zero, the DPI in the blip is used.
    if blipFill.dots_per_inch > 0:
        builder.write_attribute_u_int("dpi", blipFill.dots_per_inch)

    rot_attr_name = "rotWithShape"

    # WORDSNET-14807 Mimic MSW and write "rotWithShape" explicitly, when
    # shape has a tile fill. MSW uses "1" as a default value for this attribute.
    if isinstance(blipFill.blip_fill_mode, DmlBlipFillTile) or not blipFill.rotate_with_shape:
        builder.write_attribute(rot_attr_name, blipFill.rotate_with_shape)

    write_blip(blipFill.blip, writer, "a:blip")
    # For converted VML shapes currently skip writing empty "srcRect".
    # Although mimic MSW behavior does it.
    dmlwriterutil.write_percentage_offset_rectangle(
        blipFill.source_rectangle, "a", "srcRect", False, builder, is_iso_strict)
    blipFill.blip_fill_mode.write(writer)

    builder.end_element(tag_name)


def write_dml_gradient_fill(gradientFill: DmlGradientFill, writer: IDmlShapeWriterContext, isTextEffect: bool) -> None:
    builder = writer.builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    prefix = "w14" if isTextEffect else "a"
    tag_name = f"{prefix}:gradFill"
    builder.start_element(tag_name)

    builder.write_attribute_if_not_default(
        "flip", dmlenum.tile_flip_mode_to_dml(gradientFill.tile_flip_mode), "none")
    builder.write_attribute("rotWithShape", gradientFill.rotate_with_shape)

    write_dml_gradient_stops(gradientFill, writer, isTextEffect)
    gradientFill.gradient.write(writer, isTextEffect)
    dmlwriterutil.write_percentage_offset_rectangle(
        gradientFill.tile_rectangle, prefix, "tileRect", False, builder, is_iso_strict)

    builder.end_element(tag_name)


def write_dml_gradient_stop(stop: DmlGradientStop, writer: IDmlShapeWriterContext, isTextEffect: bool) -> None:
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    builder = writer.builder
    prefix = "w14" if isTextEffect else "a"
    tag_name = f"{prefix}:gs"
    builder.start_element(tag_name)

    if is_iso_strict:
        stop.position = dmlpercentageutil.to_dml_percent_precision(stop.position)

    builder.write_attribute(
        "w14:pos" if isTextEffect else "pos",
        dmlpercentageutil.to_percent_or_dml_percent(stop.position, is_iso_strict))

    dmlcolorwriter.write(prefix, stop.color, writer)
    builder.end_element(tag_name)


def write_dml_gradient_stops(gradientFill: DmlGradientFill, writer: IDmlShapeWriterContext, isTextEffect: bool) -> None:
    builder = writer.builder

    tag_name = "w14:gsLst" if isTextEffect else "a:gsLst"
    builder.start_element(tag_name)
    for stop in gradientFill.gradient_stops:
        write_dml_gradient_stop(stop, writer, isTextEffect)
    builder.end_element(tag_name)


def write_dml_no_fill(writer: IDmlShapeWriterContext, isTextEffect: bool) -> None:
    builder = writer.builder
    builder.write_empty_element("w14:noFill" if isTextEffect else "a:noFill")


def write_dml_pattern_fill(patternFill: DmlPatternFill, writer: IDmlShapeWriterContext, writePlaceholderColor: bool) -> None:
    builder = writer.builder

    builder.start_element("a:pattFill")
    builder.write_attribute("prst", dmlenum.pattern_type_to_dml(patternFill.fill_preset_pattern))

    # The document becomes corrupted if the color is not specified (except chart style part).
    fore_color = patternFill.foreground_color
    if not fore_color.is_empty or (writePlaceholderColor and fore_color.color_type == DmlColorType.PlaceholderColor):
        builder.start_element("a:fgClr")
        dmlcolorwriter.write(patternFill.foreground_color, writer)
        builder.end_element("a:fgClr")

    # The document becomes corrupted if the color is not specified (except chart style part).
    back_color = patternFill.background_color
    if not back_color.is_empty or (writePlaceholderColor and back_color.color_type == DmlColorType.PlaceholderColor):
        builder.start_element("a:bgClr")
        dmlcolorwriter.write(patternFill.background_color, writer)
        builder.end_element("a:bgClr")

    builder.end_element("a:pattFill")


def write_dml_solid_fill(solidFill: DmlSolidFill, writer: IDmlShapeWriterContext, isTextEffect: bool) -> None:
    builder = writer.builder

    prefix = "w14" if isTextEffect else "a"
    tag_name = f"{prefix}:solidFill"

    # WORDSNET-12980 If color was not initialized yet, we should initialize it.
    # Otherwise we will write empty string for the color and
    # this causes MS Word to crash.
    # WORDSNET-13497 Except placeholder color.
    if solidFill.is_color_empty and solidFill.color.color_type != DmlColorType.PlaceholderColor:
        color = DmlColor.create_from_dr_color(DrColor.Empty)
        color.color_modifiers = solidFill.color.color_modifiers
    else:
        color = solidFill.color

    builder.start_element(tag_name)
    dmlcolorwriter.write(prefix, color, writer)
    builder.end_element(tag_name)


def write_group_fill(writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    builder.write_empty_element("a:grpFill")