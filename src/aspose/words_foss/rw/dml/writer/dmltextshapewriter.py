from __future__ import annotations
from aspose.words_foss.rw.dml.writer.dmltextshapewriter_partial_part_1 import write_dml_text_list_styles, write_paragraph, write_text
from aspose.words_foss.rw.dml.writer.dmltextshapewriter_partial_part_2 import write, write_dml_shape_text_body, write_dml_text_shape_body_pr
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer.dmltextshapewriter_partial_part_1 import write_dml_paragraph_properties
    from aspose.words_foss.rw.dml.writer.dmltextshapewriter_partial_part_1 import write_dml_paragraph_properties_if_not_null
    from aspose.words_foss.rw.dml.writer.dmltextshapewriter_partial_part_1 import write_dml_paragraph_text_elements
    from aspose.words_foss.rw.dml.writer.dmltextshapewriter_partial_part_2 import write_body_pr_attribute_if_not_null
    from aspose.words_foss.rw.dml.writer import dmlcolorwriter
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.rw.dml.writer import dmlhlinkwriter
    from aspose.words_foss.rw.dml.writer import dmloutlinewriter
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.words_foss.rw.dml.writer import dmlshapeeffectswriter
    from aspose.foundation.base import localeconverter
    from aspose.words_foss.model.drawing.core.dml.text.dmlfont import DmlFont
    from aspose.words_foss.model.drawing.core.dml.text.dmlpercentagetextspacing import DmlPercentageTextSpacing
    from aspose.words_foss.model.drawing.core.dml.text.dmlpointstextspacing import DmlPointsTextSpacing
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesids import DmlRunPropertiesIds
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullet import DmlTextBullet
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletcolor import DmlTextBulletColor
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletfont import DmlTextBulletFont
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletsize import DmlTextBulletSize
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletsizetype import DmlTextBulletSizeType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextspacing import DmlTextSpacing
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
else:
    dmlcolorwriter = _lazy_import(globals(), 'dmlcolorwriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolorwriter')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    dmlhlinkwriter = _lazy_import(globals(), 'dmlhlinkwriter', 'aspose.words_foss.rw.dml.writer', 'dmlhlinkwriter')
    dmloutlinewriter = _lazy_import(globals(), 'dmloutlinewriter', 'aspose.words_foss.rw.dml.writer', 'dmloutlinewriter')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')
    dmlshapeeffectswriter = _lazy_import(globals(), 'dmlshapeeffectswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapeeffectswriter')
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    DmlPercentageTextSpacing = _lazy_import(globals(), 'DmlPercentageTextSpacing', 'aspose.words_foss.model.drawing.core.dml.text.dmlpercentagetextspacing', 'DmlPercentageTextSpacing')
    DmlPointsTextSpacing = _lazy_import(globals(), 'DmlPointsTextSpacing', 'aspose.words_foss.model.drawing.core.dml.text.dmlpointstextspacing', 'DmlPointsTextSpacing')
    DmlRunPropertiesIds = _lazy_import(globals(), 'DmlRunPropertiesIds', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesids', 'DmlRunPropertiesIds')
    DmlTextBulletSizeType = _lazy_import(globals(), 'DmlTextBulletSizeType', 'aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletsizetype', 'DmlTextBulletSizeType')


def write_bullet(value: DmlTextBullet, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder

    if not value.has_bullet:
        builder.write_empty_element("a:buNone")
    elif value.is_char_bullet:
        builder.write_element_with_attributes("a:buChar", "char", value.bullet_char)
    elif value.is_auto_num_bullet:
        builder.write_element_with_attributes_start(
            "a:buAutoNum", "type", dmlenum.text_bullet_type_to_dml(value.bullet_type))
        if value.start_at != 1:
            builder.write_attribute("startAt", value.start_at)

        builder.end_element("a:buAutoNum")
    elif value.is_picture_bullet:
        builder.start_element("a:buBlip")
        dmlfillwriter.write_blip(value.picture_bullet, writer, "a:blip")
        builder.end_element("a:buBlip")


def write_bullet_color(value: DmlTextBulletColor, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    if value.follow_text:
        builder.write_empty_element("a:buClrTx")
    else:
        builder.start_element("a:buClr")
        dmlcolorwriter.write(value.color, writer)
        builder.end_element("a:buClr")


def write_bullet_font(value: DmlTextBulletFont, builder: NrxXmlBuilder) -> None:
    if value.follow_text:
        builder.write_empty_element("a:buFontTx")
    else:
        write_dml_font("a:buFont", value.font, builder)


def write_bullet_size(value: DmlTextBulletSize, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    is_iso_strict = (writer.compliance == OoxmlComplianceCore.IsoStrict)

    if value.size_type == DmlTextBulletSizeType.FolowText:
        builder.write_empty_element("a:buSzTx")
    elif value.size_type == DmlTextBulletSizeType.Percentage:
        as_fraction = dmlpercentageutil.from_dml_percent(value.value)
        builder.write_element_with_attributes(
            "a:buSzPct", "val",
            dmlpercentageutil.to_percent_or_dml_percent(as_fraction, is_iso_strict))
    elif value.size_type == DmlTextBulletSizeType.Points:
        builder.write_element_with_attributes("a:buSzPts", "val", value.value)
    else:
        pass


def write_dml_font(elementName: str, font: DmlFont, builder: NrxXmlBuilder) -> None:
    if font is None:
        return

    builder.start_element(elementName)
    builder.write_attribute_string("typeface", font.text_typeface)
    builder.write_attribute("panose", font.panose_setting)
    builder.write_attribute_if_not_zero("pitchFamily", font.similar_font_family)
    if font.similar_character_set != 1:
        builder.write_attribute("charset", font.similar_character_set)
    builder.end_element(elementName)


def write_dml_run_properties(elementName: str, props: DmlRunProperties, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_element(elementName)

    # Order of attributes is the same as in scheme.
    builder.write_attribute("kumimoji", props.get_direct_property(DmlRunPropertiesIds.Kumimoji))

    write_language_attribute_if_not_null("lang", DmlRunPropertiesIds.Language, props, builder)
    write_language_attribute_if_not_null("altLang", DmlRunPropertiesIds.AlternativeLanguage, props, builder)

    if props.is_property_specified(DmlRunPropertiesIds.FontSize):
        builder.write_attribute("sz", props.font_size.value)
    builder.write_attribute("b", props.get_direct_property(DmlRunPropertiesIds.Bold))
    builder.write_attribute("i", props.get_direct_property(DmlRunPropertiesIds.Italics))
    if props.is_property_specified(DmlRunPropertiesIds.Underline):
        builder.write_attribute("u", dmlenum.text_underline_type_to_dml(props.underline))
    if props.is_property_specified(DmlRunPropertiesIds.Strikethrough):
        builder.write_attribute("strike", dmlenum.text_strike_to_dml(props.strikethrough))
    if props.is_property_specified(DmlRunPropertiesIds.Kerning):
        builder.write_attribute("kern", props.kerning.value)
    if props.is_property_specified(DmlRunPropertiesIds.Capitalization):
        builder.write_attribute("cap", dmlenum.capitalization_to_dml(props.capitalization))
    if props.is_property_specified(DmlRunPropertiesIds.Spacing):
        builder.write_attribute("spc", props.spacing.value)
    builder.write_attribute("normalizeH", props.get_direct_property(DmlRunPropertiesIds.NormalizeHeights))
    if props.is_property_specified(DmlRunPropertiesIds.Baseline):
        builder.write_attribute(
            "baseline",
            dmlpercentageutil.to_percent_or_dml_percent(props.baseline, is_iso_strict))
    builder.write_attribute("noProof", props.get_direct_property(DmlRunPropertiesIds.NoProofing))
    builder.write_attribute("dirty", props.get_direct_property(DmlRunPropertiesIds.IsDirty))
    builder.write_attribute("err", props.get_direct_property(DmlRunPropertiesIds.HasSpellingError))
    builder.write_attribute("smtClean", props.get_direct_property(DmlRunPropertiesIds.SmartTagsClean))
    builder.write_attribute_u_int("smtId", props.get_direct_property(DmlRunPropertiesIds.SmartTagID))
    builder.write_attribute("bmk", props.get_direct_property(DmlRunPropertiesIds.BookmarkLinkTarget))

    # The following objects are written as child elements.
    dmloutlinewriter.write("a:ln", props.get_direct_property(DmlRunPropertiesIds.Outline), writer)
    dmlfillwriter.write(props.get_direct_property(DmlRunPropertiesIds.Fill), writer, False)
    dmlshapeeffectswriter.write(props.effects, writer, False)
    write_highlight_color(props, writer)

    if props.is_property_specified(DmlRunPropertiesIds.UnderlineStrokeTx):
        builder.write_empty_element("a:uLnTx")
    else:
        dmloutlinewriter.write(
            "a:uLn", props.get_direct_property(DmlRunPropertiesIds.UnderlineStroke), writer)

    write_underline_fill_tx(props, writer)
    write_dml_font("a:latin", props.get_direct_property(DmlRunPropertiesIds.LatinFont), builder)
    write_dml_font("a:ea", props.get_direct_property(DmlRunPropertiesIds.EastAsianFont), builder)
    write_dml_font("a:cs", props.get_direct_property(DmlRunPropertiesIds.ComplexScriptFont), builder)
    write_dml_font("a:sym", props.get_direct_property(DmlRunPropertiesIds.SymbolFont), builder)

    hlink_click = props.get_direct_property(DmlRunPropertiesIds.HlinkClick)
    if hlink_click is not None:
        dmlhlinkwriter.write_hlink(
            "a:hlinkClick", hlink_click.id, hlink_click.target_frame, hlink_click.tooltip,
            hlink_click.extensions, writer)

    hlink_hover = props.get_direct_property(DmlRunPropertiesIds.HlinkHover)
    if hlink_hover is not None:
        dmlhlinkwriter.write_hlink(
            "a:hlinkHover", hlink_hover.id, hlink_hover.target_frame, hlink_hover.tooltip,
            hlink_hover.extensions, writer)

    if props.is_property_specified(DmlRunPropertiesIds.RightToLeftFlowDirection):
        builder.write_empty_element("a:rtl")

    ext_lst = props.get_direct_property(DmlRunPropertiesIds.Extensions)
    if ext_lst is not None:
        dmlextensionlistwriter.write(ext_lst, writer)

    # Currently do not read these elements.
    # effectDag (Effect Container) §20.1.8.25

    builder.end_element(elementName)


def write_dml_text_spacing(elementName: str, spacing: DmlTextSpacing, writer: IDmlShapeWriterContext) -> None:
    if spacing is None:
        return

    builder = writer.builder
    is_iso_strict = (writer.compliance == OoxmlComplianceCore.IsoStrict)

    builder.start_element(elementName)

    percentage_spacing = spacing if isinstance(spacing, DmlPercentageTextSpacing) else None
    if percentage_spacing is not None:
        builder.write_element_with_attributes(
            "a:spcPct", "val",
            dmlpercentageutil.to_percent_or_dml_percent(percentage_spacing.value, is_iso_strict))

    point_spacing = spacing if isinstance(spacing, DmlPointsTextSpacing) else None
    if point_spacing is not None:
        builder.write_element_with_attributes("a:spcPts", "val", point_spacing.value.value)

    builder.end_element(elementName)


def write_highlight_color(props: DmlRunProperties, writer: IDmlShapeWriterContext) -> None:
    if not props.is_property_specified(DmlRunPropertiesIds.HighlightColor):
        return

    highlight_element_name = "a:highlight"
    builder = writer.builder
    builder.start_element(highlight_element_name)
    dmlcolorwriter.write(props.get_direct_property(DmlRunPropertiesIds.HighlightColor), writer)
    builder.end_element(highlight_element_name)


def write_language_attribute_if_not_null(attr: str, id: DmlRunPropertiesIds, props: DmlRunProperties, builder: NrxXmlBuilder) -> None:
    value = props.get_direct_property(id)
    if value is not None:
        builder.write_attribute(attr, localeconverter.locale_to_docx_tag(int(value)))


def write_tab_list(tabs: TabStopCollection, writer: IDmlShapeWriterContext) -> None:
    if tabs is None or tabs.count == 0:
        return

    builder = writer.builder
    builder.start_element("a:tabLst")

    for i in range(tabs.count):
        tab_stop = tabs[i]
        alignment = dmlenum.tab_alignment_to_dml(tab_stop.alignment)
        builder.write_element_with_attributes("a:tab", "pos", tab_stop.position_twips, "algn", alignment)

    builder.end_element()  # a:tabLst


def write_underline_fill_tx(props: DmlRunProperties, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    if props.is_property_specified(DmlRunPropertiesIds.UnderlineFillTx):
        builder.write_empty_element("a:uFillTx")
    else:
        underline_fill = props.get_direct_property(DmlRunPropertiesIds.UnderlineFill)
        if underline_fill is not None:
            builder.start_element("a:uFill")
            dmlfillwriter.write(underline_fill, writer, False)
            builder.end_element("a:uFill")