from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.themes import themecolorconverter
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.themes.effectstyle import EffectStyle
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.themes.themecolor import ThemeColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dml3dpropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.rw.dml.writer import dmloutlinewriter
    from aspose.words_foss.rw.dml.writer import dmlshapeeffectswriter
    from aspose.words_foss.rw.dml.writer import dmlshapepropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlshapestylewriter
    from aspose.words_foss.rw.dml.writer import dmltextshapewriter
    from aspose.foundation.base import stringutil
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.themes.defaultshapedefinition import DefaultShapeDefinition
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.dmlisostrictxmlupdater import DmlIsoStrictXmlUpdater
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.themes.formatscheme import FormatScheme
    from aspose.words_foss.model.themes.theme import Theme
    from aspose.words_foss.model.themes.themecolors import ThemeColors
    from aspose.words_foss.model.themes.themefonts import ThemeFonts
    from aspose.words_foss.model.themes.themeobjectdefaults import ThemeObjectDefaults
else:
    dml3dpropertieswriter = _lazy_import(globals(), 'dml3dpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dml3dpropertieswriter')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    dmloutlinewriter = _lazy_import(globals(), 'dmloutlinewriter', 'aspose.words_foss.rw.dml.writer', 'dmloutlinewriter')
    dmlshapeeffectswriter = _lazy_import(globals(), 'dmlshapeeffectswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapeeffectswriter')
    dmlshapepropertieswriter = _lazy_import(globals(), 'dmlshapepropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapepropertieswriter')
    dmlshapestylewriter = _lazy_import(globals(), 'dmlshapestylewriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapestylewriter')
    dmltextshapewriter = _lazy_import(globals(), 'dmltextshapewriter', 'aspose.words_foss.rw.dml.writer', 'dmltextshapewriter')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')
    DmlIsoStrictXmlUpdater = _lazy_import(globals(), 'DmlIsoStrictXmlUpdater', 'aspose.words_foss.model.drawing.core.dml.dmlisostrictxmlupdater', 'DmlIsoStrictXmlUpdater')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ThemeColors = _lazy_import(globals(), 'ThemeColors', 'aspose.words_foss.model.themes.themecolors', 'ThemeColors')


def write(writer: DocxDocumentWriterBase, theme: Theme, isThemeOverride: bool) -> None:
    builder = writer.current_builder
    tag_name = "a:themeOverride" if isThemeOverride else "a:theme"

    builder.start_document(True)
    builder.start_element(tag_name)
    builder.write_attribute_string(
        "xmlns:a",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain,
                                     writer.compliance == OoxmlComplianceCore.IsoStrict))

    if not isThemeOverride:
        builder.write_attribute_string("name", theme.name)

        builder.start_element("a:themeElements")  # no element in theme override

    # Write color scheme
    write_color_scheme(builder, theme.color_scheme)

    # Write font scheme
    builder.start_element("a:fontScheme")
    builder.write_attribute_string("name", theme.font_scheme_name)

    builder.start_element("a:majorFont")
    write_theme_fonts(builder, theme.major_fonts)
    builder.end_element("a:majorFont")

    builder.start_element("a:minorFont")
    write_theme_fonts(builder, theme.minor_fonts)
    builder.end_element("a:minorFont")

    builder.end_element("a:fontScheme")

    # Write format scheme
    write_fmt_scheme(writer, theme.format_scheme)

    if not isThemeOverride:
        builder.end_element("a:themeElements")

        write_object_defaults(writer, theme.object_defaults)

        write_unparsed_elements(writer, theme)

        dmlextensionlistwriter.write(theme.extensions, writer)

    builder.end_element(tag_name)
    builder.end_document()
    builder.flush()


def write_color_scheme(builder: AnyXmlBuilder, colorScheme: ThemeColors) -> None:
    builder.start_element("a:clrScheme")
    builder.write_attribute_string("name", colorScheme.name)

    for theme_color in ThemeColors.AllThemeColors:
        if (theme_color == ThemeColor.Background1 or theme_color == ThemeColor.Background2
                or theme_color == ThemeColor.Text1 or theme_color == ThemeColor.Text2):
            continue

        dml_color = colorScheme.get_color(theme_color)

        if dml_color is None:
            continue

        element_name = "a:" + themecolorconverter.to_string(theme_color)
        builder.start_element(element_name)
        color_type = dml_color.color_type
        if color_type == DmlColorType.HexRgbColor:
            dml_hex_rgb_color = dml_color
            builder.start_element("a:srgbClr")
            builder.write_attribute_string("val", dml_hex_rgb_color.value)
            builder.end_element()
        elif color_type == DmlColorType.SystemColor:
            dml_system_color = dml_color
            builder.start_element("a:sysClr")
            builder.write_attribute_string("val", dml_system_color.value)
            builder.write_attribute_string("lastClr", dml_system_color.last_color)
            builder.end_element("a:sysClr")
        else:
            raise InvalidOperationException("Unexpected color type.")
        builder.end_element(element_name)

    builder.end_element("a:clrScheme")


def write_effect_style(writer: DocxDocumentWriterBase, effectStyle: EffectStyle) -> None:
    builder = writer.current_builder

    builder.start_element("a:effectStyle")

    dmlshapeeffectswriter.write(effectStyle.effects, writer, True)

    if effectStyle.scene_3_d_properties is not None:
        dml3dpropertieswriter.write_scene_3_d("a", effectStyle.scene_3_d_properties, writer, True)

    if effectStyle.shape_3_d_properties is not None:
        dml3dpropertieswriter.write_shape_3_d("a", effectStyle.shape_3_d_properties, writer, True)

    builder.end_element("a:effectStyle")


def write_fmt_scheme(writer: DocxDocumentWriterBase, formatScheme: FormatScheme) -> None:
    builder = writer.current_builder

    builder.start_element("a:fmtScheme")
    if stringutil.has_chars(formatScheme.name):
        builder.write_attribute_string("name", formatScheme.name)

    builder.start_element("a:fillStyleLst")
    for i in range(formatScheme.fill_style_count):
        dmlfillwriter.write(formatScheme.get_fill_style(i), writer, False)
    builder.end_element("a:fillStyleLst")

    builder.start_element("a:lnStyleLst")
    for i in range(formatScheme.line_style_count):
        dmloutlinewriter.write("a:ln", formatScheme.get_line_style(i), writer)
    builder.end_element("a:lnStyleLst")

    builder.start_element("a:effectStyleLst")
    for i in range(formatScheme.effect_style_count):
        write_effect_style(writer, formatScheme.get_effect_style(i))
    builder.end_element("a:effectStyleLst")

    builder.start_element("a:bgFillStyleLst")
    for i in range(formatScheme.background_fill_style_count):
        dmlfillwriter.write(formatScheme.get_background_fill_style(i), writer, False)
    builder.end_element("a:bgFillStyleLst")

    builder.end_element("a:fmtScheme")


def write_object_defaults(writer: DocxDocumentWriterBase, objectDefaults: ThemeObjectDefaults) -> None:
    builder = writer.current_builder

    builder.start_element("a:objectDefaults")

    if objectDefaults is not None:
        write_shape_defaults(writer, objectDefaults.shape_defaults, "a:spDef")
        write_shape_defaults(writer, objectDefaults.line_defaults, "a:lnDef")
        write_shape_defaults(writer, objectDefaults.text_defaults, "a:txDef")

    builder.end_element("a:objectDefaults")


def write_shape_defaults(writer: DocxDocumentWriterBase, shapeDefault: DefaultShapeDefinition,
                         tagName: str) -> None:
    if shapeDefault is None:
        return

    builder = writer.current_builder

    builder.start_element(tagName)

    if shapeDefault.shape_pr is not None:
        dmlshapepropertieswriter.write("a", shapeDefault.shape_pr, writer)
    if shapeDefault.text_body_pr is not None:
        dmltextshapewriter.write_dml_text_shape_body_pr("a:bodyPr", shapeDefault.text_body_pr, writer)
    if shapeDefault.list_styles is not None:
        dmltextshapewriter.write_dml_text_list_styles(shapeDefault.list_styles, writer)
    if shapeDefault.style is not None:
        dmlshapestylewriter.write("a", shapeDefault.style, writer)

    builder.end_element(tagName)


def write_theme_fonts(builder: AnyXmlBuilder, themeFonts: ThemeFonts) -> None:
    builder.start_element("a:latin")
    builder.write_attribute_string("typeface", themeFonts.latin)
    builder.end_element("a:latin")
    builder.start_element("a:ea")
    builder.write_attribute_string("typeface", themeFonts.east_asian)
    builder.end_element("a:ea")
    builder.start_element("a:cs")
    builder.write_attribute_string("typeface", themeFonts.complex_script)
    builder.end_element("a:cs")

    # Write supplemental fonts.
    for script, supplemental_font in themeFonts.supplemental_fonts.items():
        typeface = supplemental_font.typeface

        builder.start_element("a:font")
        builder.write_attribute_string("script", script)
        builder.write_attribute_string("typeface", typeface)
        builder.end_element("a:font")


def write_unparsed_elements(writer: DocxDocumentWriterBase, theme: Theme) -> None:
    builder = writer.current_builder

    theme.theme_part.stream.seek(0)
    xml_reader = AnyXmlReader(theme.theme_part.stream)

    # We may need to change ISO Transitional namespaces to ISO Strict or backward.
    is_source_iso_strict = (xml_reader.namespace_uri
                            == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, True))
    is_destination_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    xml_updater = (DmlIsoStrictXmlUpdater(is_destination_iso_strict)
                   if is_source_iso_strict != is_destination_iso_strict else None)

    root_tag = xml_reader.local_name

    xml_reader.read_child(root_tag)
    while not xml_reader.is_end_element(root_tag):
        tag_name = xml_reader.local_name
        element_raw = xml_reader.read_outer_xml(xml_updater, None)

        if tag_name != "themeElements" and tag_name != "objectDefaults" and tag_name != "extLst":
            builder.write_raw(element_raw, True)