from __future__ import annotations
import uuid
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml import dmlextensionsnamespace
    from aspose.words_foss.rw.docx.writer import docxmathwriter
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphproperties import DmlParagraphProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphpropertiesids import DmlParagraphPropertiesIds
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphtextelementbase import DmlParagraphTextElementBase
    from aspose.words_foss.model.drawing.core.dml.text.dmlrun import DmlRun
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbreakline import DmlTextBreakLine
    from aspose.words_foss.model.drawing.core.dml.text.dmltextfield import DmlTextField
    from aspose.words_foss.model.drawing.core.dml.text.dmltextliststyles import DmlTextListStyles
    from aspose.words_foss.model.drawing.core.dml.text.dmltextmath import DmlTextMath
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlextensionsnamespace = _lazy_import(globals(), 'dmlextensionsnamespace', 'aspose.words_foss.rw.dml', 'dmlextensionsnamespace')
    docxmathwriter = _lazy_import(globals(), 'docxmathwriter', 'aspose.words_foss.rw.docx.writer', 'docxmathwriter')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DmlParagraphPropertiesIds = _lazy_import(globals(), 'DmlParagraphPropertiesIds', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraphpropertiesids', 'DmlParagraphPropertiesIds')
    DmlRun = _lazy_import(globals(), 'DmlRun', 'aspose.words_foss.model.drawing.core.dml.text.dmlrun', 'DmlRun')
    DmlTextBreakLine = _lazy_import(globals(), 'DmlTextBreakLine', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbreakline', 'DmlTextBreakLine')
    DmlTextField = _lazy_import(globals(), 'DmlTextField', 'aspose.words_foss.model.drawing.core.dml.text.dmltextfield', 'DmlTextField')
    DmlTextMath = _lazy_import(globals(), 'DmlTextMath', 'aspose.words_foss.model.drawing.core.dml.text.dmltextmath', 'DmlTextMath')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


def write_dml_paragraph_properties(elementName: str, props: DmlParagraphProperties, writer: IDmlShapeWriterContext) -> None:
    from aspose.words_foss.rw.dml.writer import dmltextshapewriter

    if props is None or props.is_empty:
        return

    builder = writer.builder
    builder.start_element(elementName)

    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.LeftMargin, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.RightMargin, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.Level, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.TextIdentation, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.Alignment, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.DefaultTabSize, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.RightToLeftFlowDirection, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.IsEastAsianLineBreakAllowed, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.FontAlignment, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.IsLatinLineBreakAllowed, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.IsHangingPunctuationAllowed, props, writer)

    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.LineSpacing, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.SpaceBefore, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.SpaceAfter, props, writer)

    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.BulletColor, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.BulletSize, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.BulletFont, props, writer)
    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.Bullet, props, writer)

    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.TabList, props, writer)

    if props.has_default_run_properties:
        dmltextshapewriter.write_dml_run_properties("a:defRPr", props.default_run_properties, writer)

    write_dml_paragraph_properties_if_not_null(DmlParagraphPropertiesIds.Extensions, props, writer)

    builder.end_element(elementName)


def write_dml_paragraph_properties_if_not_null(id: DmlParagraphPropertiesIds, props: DmlParagraphProperties, writer: IDmlShapeWriterContext) -> None:
    from aspose.words_foss.rw.dml.writer import dmltextshapewriter

    builder = writer.builder

    value = props.get_direct_property(id)
    if value is None:
        return

    if id == DmlParagraphPropertiesIds.Alignment:
        if dmlenum.is_not_supported_value(props.alignment):
            writer.warn(
                WarningType.MinorFormattingLoss,
                WarningSource.DrawingML,
                warningstrings.UnsupportedDmlTextAlignment.format(
                    props.alignment.name,
                    dmlenum.fix_unsupported_value(props.alignment).name))
        builder.write_attribute("algn", dmlenum.text_alignment_to_dml(props.alignment))
    elif id == DmlParagraphPropertiesIds.DefaultTabSize:
        builder.write_attribute("defTabSz", value)
    elif id == DmlParagraphPropertiesIds.IsEastAsianLineBreakAllowed:
        builder.write_attribute("eaLnBrk", value)
    elif id == DmlParagraphPropertiesIds.FontAlignment:
        builder.write_attribute("fontAlgn", dmlenum.font_alignment_to_dml(props.font_alignment))
    elif id == DmlParagraphPropertiesIds.IsHangingPunctuationAllowed:
        builder.write_attribute("hangingPunct", value)
    elif id == DmlParagraphPropertiesIds.TextIdentation:
        builder.write_attribute("indent", value)
    elif id == DmlParagraphPropertiesIds.IsLatinLineBreakAllowed:
        builder.write_attribute("latinLnBrk", value)
    elif id == DmlParagraphPropertiesIds.LeftMargin:
        builder.write_attribute("marL", value)
    elif id == DmlParagraphPropertiesIds.RightMargin:
        builder.write_attribute("marR", value)
    elif id == DmlParagraphPropertiesIds.RightToLeftFlowDirection:
        builder.write_attribute("rtl", value)
    elif id == DmlParagraphPropertiesIds.Level:
        builder.write_attribute("lvl", value)
    elif id == DmlParagraphPropertiesIds.LineSpacing:
        dmltextshapewriter.write_dml_text_spacing("a:lnSpc", value, writer)
    elif id == DmlParagraphPropertiesIds.SpaceAfter:
        dmltextshapewriter.write_dml_text_spacing("a:spcAft", value, writer)
    elif id == DmlParagraphPropertiesIds.SpaceBefore:
        dmltextshapewriter.write_dml_text_spacing("a:spcBef", value, writer)
    elif id == DmlParagraphPropertiesIds.BulletColor:
        dmltextshapewriter.write_bullet_color(value, writer)
    elif id == DmlParagraphPropertiesIds.BulletSize:
        dmltextshapewriter.write_bullet_size(value, writer)
    elif id == DmlParagraphPropertiesIds.BulletFont:
        dmltextshapewriter.write_bullet_font(value, builder)
    elif id == DmlParagraphPropertiesIds.Bullet:
        dmltextshapewriter.write_bullet(value, writer)
    elif id == DmlParagraphPropertiesIds.TabList:
        dmltextshapewriter.write_tab_list(value, writer)
    elif id == DmlParagraphPropertiesIds.Extensions:
        dmlextensionlistwriter.write(value, writer)


def write_dml_paragraph_text_elements(prefix: str, textElements: list[DmlParagraphTextElementBase], writer: IDmlShapeWriterContext) -> None:
    from aspose.words_foss.rw.dml.writer import dmltextshapewriter

    builder = writer.builder

    for text_element in textElements:
        if isinstance(text_element, DmlTextBreakLine):
            builder.start_element("a:br")
            dmltextshapewriter.write_dml_run_properties("a:rPr", text_element.run_properties, writer)
            builder.end_element("a:br")

        if isinstance(text_element, DmlTextField):
            builder.start_element("a:fld")
            builder.write_attribute("id", "{" + str(uuid.UUID(text_element.id)) + "}")
            if stringutil.has_chars(text_element.type_):
                builder.write_attribute("type", text_element.type_)
            # rPr must come before pPr to take precedence over it.
            dmltextshapewriter.write_dml_run_properties("a:rPr", text_element.run_properties, writer)
            write_dml_paragraph_properties("a:pPr", text_element.paragraph_properties, writer)
            write_text("a", text_element.text, builder)
            builder.end_element("a:fld")

        if isinstance(text_element, DmlRun):
            tag_name = f"{prefix}:r"
            builder.start_element(tag_name)
            dmltextshapewriter.write_dml_run_properties("a:rPr", text_element.run_properties, writer)
            write_text(prefix, text_element.text, builder)
            builder.end_element(tag_name)

        if isinstance(text_element, DmlTextMath):
            if text_element.is_root_element:
                builder.start_element("a14:m")
                builder.write_attribute("xmlns:a14", dmlextensionsnamespace.DrawingMain)
                namespaces = DocxNamespaces(writer.compliance == OoxmlComplianceCore.IsoStrict)
                builder.write_attribute("xmlns:m", namespaces.math)

            docxmathwriter.write_start(text_element.math_object, text_element.run_properties, writer)

            write_dml_paragraph_text_elements("m", text_element.elements, writer)

            docxmathwriter.write_end(builder)

            if text_element.is_root_element:
                builder.end_element("a14:m")


def write_dml_text_list_styles(textListStyles: DmlTextListStyles, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder

    builder.start_element("a:lstStyle")

    write_dml_paragraph_properties("a:defPPr", textListStyles.default_paragraph_properties, writer)
    write_dml_paragraph_properties("a:lvl1pPr", textListStyles.list_level_1_style, writer)
    write_dml_paragraph_properties("a:lvl2pPr", textListStyles.list_level_2_style, writer)
    write_dml_paragraph_properties("a:lvl3pPr", textListStyles.list_level_3_style, writer)
    write_dml_paragraph_properties("a:lvl4pPr", textListStyles.list_level_4_style, writer)
    write_dml_paragraph_properties("a:lvl5pPr", textListStyles.list_level_5_style, writer)
    write_dml_paragraph_properties("a:lvl6pPr", textListStyles.list_level_6_style, writer)
    write_dml_paragraph_properties("a:lvl7pPr", textListStyles.list_level_7_style, writer)
    write_dml_paragraph_properties("a:lvl8pPr", textListStyles.list_level_8_style, writer)
    write_dml_paragraph_properties("a:lvl9pPr", textListStyles.list_level_9_style, writer)

    builder.end_element("a:lstStyle")


def write_paragraph(paragraph: DmlParagraph, writer: IDmlShapeWriterContext) -> None:
    from aspose.words_foss.rw.dml.writer import dmltextshapewriter

    builder = writer.builder

    builder.start_element("a:p")

    write_dml_paragraph_properties("a:pPr", paragraph.properties, writer)
    write_dml_paragraph_text_elements("a", paragraph.elements, writer)
    if not paragraph.end_paragraph_run_properties.is_empty:
        dmltextshapewriter.write_dml_run_properties("a:endParaRPr", paragraph.end_paragraph_run_properties, writer)

    builder.end_element("a:p")


def write_text(prefix: str, text: str, builder: NrxXmlBuilder) -> None:
    tag_name = f"{prefix}:t"
    builder.start_element(tag_name)
    builder.write_string(text)
    builder.end_element(tag_name)