from __future__ import annotations
from aspose.words_foss.model.drawing.joinstyle import JoinStyle
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml import dmlextensionsnamespace
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.words_foss.model.drawing.core.dml.outlines.dmlcustomdash import DmlCustomDash
    from aspose.words_foss.model.drawing.core.dml.outlines.dmldashtype import DmlDashType
    from aspose.words_foss.model.drawing.core.dml.outlines.dmllineendstyle import DmlLineEndStyle
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutlinepropertiesids import DmlOutlinePropertiesIds
    from aspose.words_foss.model.drawing.core.dml.outlines.dmlpresetdash import DmlPresetDash
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlextensionsnamespace = _lazy_import(globals(), 'dmlextensionsnamespace', 'aspose.words_foss.rw.dml', 'dmlextensionsnamespace')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')
    DmlDashType = _lazy_import(globals(), 'DmlDashType', 'aspose.words_foss.model.drawing.core.dml.outlines.dmldashtype', 'DmlDashType')
    DmlOutlinePropertiesIds = _lazy_import(globals(), 'DmlOutlinePropertiesIds', 'aspose.words_foss.model.drawing.core.dml.outlines.dmloutlinepropertiesids', 'DmlOutlinePropertiesIds')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


def write(tagName: str, outline: DmlOutline, writer: IDmlShapeWriterContext) -> None:
    if outline is not None and outline.direct_properties_count > 0:
        write_outline_core(tagName, outline, writer)

    # If outline DirectPropertiesCount equals zero, this means outline is taken from style and nothing should be written in XML.


def write_dml_custom_dash(dmlCustomDash: DmlCustomDash, builder: NrxXmlBuilder, isTextEffect: bool, compliance: OoxmlComplianceCore) -> None:
    is_iso_strict = compliance == OoxmlComplianceCore.IsoStrict
    root_tag_name = "w14:custDash" if isTextEffect else "a:custDash"
    builder.start_element(root_tag_name)

    for dash_stop in dmlCustomDash.dash_stops:
        builder.write_element_with_attributes(
            "w14:ds" if isTextEffect else "a:ds",
            "w14:d" if isTextEffect else "d",
            dmlpercentageutil.to_percent_or_dml_percent(dash_stop.dash_length, is_iso_strict),
            "w14:sp" if isTextEffect else "sp",
            dmlpercentageutil.to_percent_or_dml_percent(dash_stop.space_length, is_iso_strict),
        )

    builder.end_element(root_tag_name)


def write_dml_dash(outline: DmlOutline, builder: NrxXmlBuilder, isTextEffect: bool, compliance: OoxmlComplianceCore) -> None:
    dml_dash_obj = outline.get_direct_property(DmlOutlinePropertiesIds.Dash)
    if dml_dash_obj is not None:
        dml_dash = dml_dash_obj
        dash_type = dml_dash.dash_type
        if dash_type == DmlDashType.PresetDash:
            write_dml_preset_dash(dml_dash, builder, isTextEffect)
        elif dash_type == DmlDashType.CustomDash:
            write_dml_custom_dash(dml_dash, builder, isTextEffect, compliance)
        else:
            raise ArgumentException("Unexpected Dml dash type.")


def write_dml_line_end(lineEndStyle: DmlLineEndStyle, builder: NrxXmlBuilder, isHead: bool, isTextEffect: bool) -> None:
    if lineEndStyle is None:
        return

    prefix = "w14" if isTextEffect else "a"
    tag_name = f"{prefix}:headEnd" if isHead else f"{prefix}:tailEnd"
    builder.start_element(tag_name)
    builder.write_attribute_if_not_default(
        "w14:type" if isTextEffect else "type",
        dmlenum.arrow_type_to_dml(lineEndStyle.type_),
        "none",
    )
    builder.write_attribute_if_not_default(
        "w14:w" if isTextEffect else "w",
        dmlenum.arrow_width_to_dml(lineEndStyle.width),
        "med",
    )
    builder.write_attribute_if_not_default(
        "w14:len" if isTextEffect else "len",
        dmlenum.arrow_length_to_dml(lineEndStyle.length),
        "med",
    )
    builder.end_element(tag_name)


def write_dml_line_join_style(outline: DmlOutline, builder: NrxXmlBuilder, isTextEffect: bool, compliance: OoxmlComplianceCore) -> None:
    is_iso_strict = compliance == OoxmlComplianceCore.IsoStrict
    dml_line_join_style_obj = outline.get_direct_property(DmlOutlinePropertiesIds.LineJoinStyle)
    if dml_line_join_style_obj is not None:
        join_style = dml_line_join_style_obj
        if join_style == JoinStyle.Bevel:
            builder.write_empty_element("w14:bevel" if isTextEffect else "a:bevel")
        elif join_style == JoinStyle.Round:
            builder.write_empty_element("w14:round" if isTextEffect else "a:round")
        elif join_style == JoinStyle.Miter:
            # WORDSNET-13705 3. MS Word 2013 raises document corruption error if the lim attribute of
            # the w14:miter element has percent sign.
            if isTextEffect:
                builder.write_element_with_attributes(
                    "w14:miter",
                    "w14:lim",
                    dmlpercentageutil.to_dml_percent(outline.line_miter_limit),
                )
            else:
                builder.write_element_with_attributes(
                    "a:miter",
                    "lim",
                    dmlpercentageutil.to_percent_or_dml_percent(outline.line_miter_limit, is_iso_strict),
                )
        else:
            # Unexpected JoinStyle - do nothing.
            pass


def write_dml_preset_dash(dmlPresetDash: DmlPresetDash, builder: NrxXmlBuilder, isTextEffect: bool) -> None:
    tag_name = "w14:prstDash" if isTextEffect else "a:prstDash"
    attr_name = "w14:val" if isTextEffect else "val"
    builder.write_element_with_attributes(
        tag_name,
        attr_name,
        dmlenum.preset_dash_type_to_dml(dmlPresetDash.preset),
    )


def write_outline_core(tagName: str, outline: DmlOutline, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    is_text_effect = (tagName == "w14:textOutline")

    builder.start_element(tagName)

    if tagName == "a14:hiddenLine":
        builder.write_attribute("xmlns:a14", dmlextensionsnamespace.DrawingMain)

    width_obj = outline.get_direct_property(DmlOutlinePropertiesIds.WidthInEmus)
    if width_obj is not None:
        builder.write_attribute("w14:w" if is_text_effect else "w", float(width_obj))

    line_ending_cap_type_obj = outline.get_direct_property(DmlOutlinePropertiesIds.LineEndingCapType)
    if line_ending_cap_type_obj is not None:
        builder.write_attribute_if_not_default(
            "w14:cap" if is_text_effect else "cap",
            dmlenum.line_ending_cap_type_to_dml(line_ending_cap_type_obj),
            "flat",
        )

    compound_line_type_obj = outline.get_direct_property(DmlOutlinePropertiesIds.CompoundLineType)
    if compound_line_type_obj is not None:
        builder.write_attribute_if_not_default(
            "w14:cmpd" if is_text_effect else "cmpd",
            dmlenum.compound_line_type_to_dml(compound_line_type_obj),
            "sng",
        )

    stroke_alignment_obj = outline.get_direct_property(DmlOutlinePropertiesIds.StrokeAlignment)
    if stroke_alignment_obj is not None:
        builder.write_attribute_if_not_default(
            "w14:algn" if is_text_effect else "algn",
            "in" if stroke_alignment_obj else "ctr",
            "ctr",
        )

    fill_obj = outline.get_direct_property(DmlOutlinePropertiesIds.Fill)
    if fill_obj is not None:
        dmlfillwriter.write(fill_obj, writer, is_text_effect)

    write_dml_dash(outline, builder, is_text_effect, writer.compliance)
    write_dml_line_join_style(outline, builder, is_text_effect, writer.compliance)

    head_line_end_style_obj = outline.get_direct_property(DmlOutlinePropertiesIds.HeadLineEndStyle)
    if head_line_end_style_obj is not None:
        write_dml_line_end(head_line_end_style_obj, builder, True, is_text_effect)

    tail_line_end_style = outline.get_direct_property(DmlOutlinePropertiesIds.TailLineEndStyle)
    if tail_line_end_style is not None:
        write_dml_line_end(tail_line_end_style, builder, False, is_text_effect)

    # Write extLst(Extension List) §5.1.2.1.15
    ext_lst = outline.get_direct_property(DmlOutlinePropertiesIds.Extensions)
    if ext_lst is not None:
        from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
        dmlextensionlistwriter.write(ext_lst, writer)

    builder.end_element(tagName)