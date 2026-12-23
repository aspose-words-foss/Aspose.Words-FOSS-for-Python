from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from dotnet.globalization import NumberFormatting
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.model.drawing.core.dml import dmlextensionname
    from aspose.words_foss.rw.dml import dmlextensionsnamespace
    from aspose.words_foss.model.drawing.core.dml import dmlextensionuri
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.rw.dml.writer import dmlhlinkwriter
    from aspose.words_foss.rw.dml.writer import dmloutlinewriter
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    dmlextensionname = _lazy_import(globals(), 'dmlextensionname', 'aspose.words_foss.model.drawing.core.dml', 'dmlextensionname')
    dmlextensionsnamespace = _lazy_import(globals(), 'dmlextensionsnamespace', 'aspose.words_foss.rw.dml', 'dmlextensionsnamespace')
    dmlextensionuri = _lazy_import(globals(), 'dmlextensionuri', 'aspose.words_foss.model.drawing.core.dml', 'dmlextensionuri')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    dmlhlinkwriter = _lazy_import(globals(), 'dmlhlinkwriter', 'aspose.words_foss.rw.dml.writer', 'dmlhlinkwriter')
    dmloutlinewriter = _lazy_import(globals(), 'dmloutlinewriter', 'aspose.words_foss.rw.dml.writer', 'dmloutlinewriter')


def end_extension(writer: IDmlShapeWriterContext) -> None:
    prefix_with_ext = dmlextensionname.APrefix + dmlextensionname.Separator + dmlextensionname.Ext
    writer.builder.end_element(prefix_with_ext)


def start_extension(writer: IDmlShapeWriterContext, ext: DmlExtension) -> None:
    prefix_ext = dmlextensionname.APrefix + dmlextensionname.Separator + dmlextensionname.Ext
    xmlms_with_prefix = dmlextensionname.Xmlns + dmlextensionname.Separator + dmlextensionname.APrefix
    is_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    name_space = DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, is_strict)
    writer.builder.write_element_with_attributes_start(
        prefix_ext, dmlextensionname.Uri, ext.uri, xmlms_with_prefix, name_space)


@overload
def write(extensions: StringToObjDictionary[DmlExtension], writer: IDmlShapeWriterContext, /) -> None: ...
@overload
def write(prefix: str, extensions: StringToObjDictionary[DmlExtension], writer: IDmlShapeWriterContext, /) -> None: ...
@overload
def write(prefix: str, elementNamespace: str, extensions: StringToObjDictionary[DmlExtension], writer: IDmlShapeWriterContext, /) -> None: ...
def write(extensions: StringToObjDictionary[DmlExtension] | str, writer: IDmlShapeWriterContext | StringToObjDictionary[DmlExtension] | str, writer_3: IDmlShapeWriterContext | StringToObjDictionary[DmlExtension] = ..., writer_4: IDmlShapeWriterContext = ..., /) -> None:
    if writer_3 is ...:
        # write(extensions, writer): the prefix is "a", as in C#.
        prefix, element_namespace, exts, ctx = 'a', None, extensions, writer
    elif writer_4 is ...:
        # write(prefix, extensions, writer).
        prefix, element_namespace, exts, ctx = extensions, None, writer, writer_3
    else:
        # write(prefix, elementNamespace, extensions, writer).
        prefix, element_namespace, exts, ctx = extensions, writer, writer_3, writer_4
    if exts is None or exts.count == 0:
        return
    root_tag_name = prefix + dmlextensionname.Separator + dmlextensionname.ExtLst

    builder = ctx.builder
    builder.start_element(root_tag_name)

    if stringutil.has_chars(element_namespace):
        builder.write_attribute(
            dmlextensionname.Xmlns + dmlextensionname.Separator + prefix, element_namespace)

    for extension in exts.values:
        if extension is None:
            continue

        uri = extension.uri
        if uri == dmlextensionuri.NonVisualPr:
            write_nv_pr_ext(ctx, extension)
        elif uri == dmlextensionuri.HiddenFill:
            write_fill_ext(ctx, extension)
        elif uri == dmlextensionuri.UseLocalDpi:
            write_use_local_dpi_ext(ctx, extension)
        elif uri == dmlextensionuri.HiddenLine:
            write_hidden_line_ext(ctx, extension)
        elif uri == dmlextensionuri.DataLabels:
            write_datalabels_extension(extension, ctx, prefix)
        elif uri == dmlextensionuri.Filtering:
            write_filtering_extension(extension, ctx, prefix)
        elif uri == dmlextensionuri.UniqueId:
            write_unique_id_extension(extension, ctx, prefix)
        elif uri == dmlextensionuri.VideoPr:
            write_video_pr_extension(extension, ctx)
        elif uri == dmlextensionuri.DataModelExt:
            write_data_model_extension(extension, ctx)
        elif uri == dmlextensionuri.SvgBlip:
            write_svg_blip(extension, ctx, prefix)
        elif uri == dmlextensionuri.Decorative:
            write_decorative_extension(ctx, extension)
        elif uri == dmlextensionuri.InvertSolidFillFmt:
            write_invert_solid_fill_fmt_ext(ctx, extension, prefix)
        else:
            # If this extension is unknown type or not parsed, we should write it as raw data to preserve it.
            write_raw(extension, ctx)

    builder.end_element(root_tag_name)


def write_bool_extension(writer: IDmlShapeWriterContext, ext: DmlExtension, prefix: str, extName: str, extValue: bool, nameSpace: str) -> None:

    builder = writer.builder
    start_extension(writer, ext)
    prefix_with_ext_name = prefix + dmlextensionname.Separator + extName
    xmlms_with_prefix = dmlextensionname.Xmlns + dmlextensionname.Separator + prefix
    builder.write_element_with_attributes_start(prefix_with_ext_name, xmlms_with_prefix, nameSpace)
    builder.write_attribute(dmlextensionname.Val, extValue)
    builder.end_element(prefix_with_ext_name)
    end_extension(writer)


def write_data_model_extension(ext: DmlExtension, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder

    prefix = 'a'
    prefix_dsp = 'dsp'
    ext_name = dmlextensionname.DataModelExt
    prefix_dsp_with_ext_name = prefix_dsp + dmlextensionname.Separator + ext_name
    xmlms_with_prefix = dmlextensionname.Xmlns + dmlextensionname.Separator + prefix
    prefix_ext = prefix + dmlextensionname.Separator + dmlextensionname.Ext
    xmlms_with_prefix_dsp = dmlextensionname.Xmlns + dmlextensionname.Separator + prefix_dsp

    builder.write_element_with_attributes_start(prefix_ext, dmlextensionname.Uri, ext.uri)

    # MSW always writes not strict namespaces for this extension.
    builder.write_attribute(xmlms_with_prefix, DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, False))
    builder.start_element(prefix_dsp_with_ext_name)
    builder.write_attribute_string('minVer', DocxNamespaces.get_namespace(DocxNamespace.DrawingMLDiagram, False))
    builder.write_attribute_string('relId', ext.drawing_rel_id)
    builder.write_attribute(xmlms_with_prefix_dsp, DocxNamespaces.get_namespace(DocxNamespace.DrawingMLDiagram2008, False))
    builder.end_element(prefix_dsp_with_ext_name)
    builder.end_element(prefix_ext)


def write_datalabels_extension(ext: DmlExtension, writer: IDmlShapeWriterContext, prefix: str) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    builder = writer.builder
    prefix_with_ext = prefix + dmlextensionname.Separator + dmlextensionname.Ext
    prefix_c15 = 'c15'
    xmlns_with_prefix_c15 = dmlextensionname.Xmlns + dmlextensionname.Separator + prefix_c15
    builder.write_element_with_attributes_start(prefix_with_ext, dmlextensionname.Uri, ext.uri)
    builder.write_attribute(xmlns_with_prefix_c15, dmlextensionsnamespace.Chart)
    dmlchartcommonwriter.write_data_label_extension_properties(prefix_c15, ext.data_label_pr, writer)
    builder.end_element(prefix_with_ext)


def write_decorative_extension(writer: IDmlShapeWriterContext, ext: DmlExtension) -> None:
    write_bool_extension(writer, ext, 'adec', dmlextensionname.Decorative, ext.decorative,
                         dmlextensionsnamespace.Decorative)


def write_fill_ext(writer: IDmlShapeWriterContext, ext: DmlExtension) -> None:

    if ext.fill_pr is None:
        return

    prefix = 'a14'
    pref_with_ext_name = prefix + dmlextensionname.Separator + dmlextensionname.HiddenFill
    xmlns_with_prefix = dmlextensionname.Xmlns + dmlextensionname.Separator + prefix

    fill = ext.fill_pr
    builder = writer.builder
    start_extension(writer, ext)
    builder.write_element_with_attributes_start(pref_with_ext_name, xmlns_with_prefix,
                                                dmlextensionsnamespace.DrawingMain)
    dmlfillwriter.write(fill, writer, False)
    builder.end_element(pref_with_ext_name)
    end_extension(writer)


def write_filtering_extension(ext: DmlExtension, writer: IDmlShapeWriterContext, prefix: str) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    builder = writer.builder

    value_ref = ext.data_labels_range_data.value_ref
    if value_ref is None:
        if ext.xml_doc:
            write_raw(ext, writer)
        return

    prefix_c15 = 'c15'
    ext_name = 'datalabelsRange'
    f_element = 'f'
    dlbl_range_cache = 'dlblRangeCache'
    prefix_c15_with_ext_name = prefix_c15 + dmlextensionname.Separator + ext_name
    xmlms_with_prefix_c15 = dmlextensionname.Xmlns + dmlextensionname.Separator + prefix_c15
    prefix_ext = prefix + dmlextensionname.Separator + dmlextensionname.Ext
    prefix_c15_f = prefix_c15 + dmlextensionname.Separator + f_element
    prefix_dlbl_range_cache = prefix_c15 + dmlextensionname.Separator + dlbl_range_cache

    builder.write_element_with_attributes_start(prefix_ext, dmlextensionname.Uri, ext.uri)
    builder.write_attribute(xmlms_with_prefix_c15, dmlextensionsnamespace.Chart)
    builder.start_element(prefix_c15_with_ext_name)
    builder.write_element(prefix_c15_f, value_ref.formula.value)
    dmlchartcommonwriter.write_value_collection(prefix_dlbl_range_cache, value_ref.values, writer, False)

    builder.end_element(prefix_c15_with_ext_name)
    builder.end_element(prefix_ext)


def write_hidden_line_ext(writer: IDmlShapeWriterContext, ext: DmlExtension) -> None:
    prefix = 'a14'
    prefix_with_ext_name = prefix + dmlextensionname.Separator + dmlextensionname.HiddenLine
    start_extension(writer, ext)
    dmloutlinewriter.write(prefix_with_ext_name, ext.outline_pr, writer)
    end_extension(writer)


def write_invert_solid_fill_fmt_ext(writer: IDmlShapeWriterContext, ext: DmlExtension, prefix: str) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter


    # The name spaces <a:> and <c:> are declared when the chart space are created.
    prefix_c14 = 'c14'
    name_space_c14 = DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChart2007, False)
    xmlns_with_pref_c14 = dmlextensionname.Xmlns + dmlextensionname.Separator + prefix_c14
    prefix_c14_with_ext_name = prefix_c14 + dmlextensionname.Separator + dmlextensionname.InvertSolidFillFmt
    prefix_ext = prefix + dmlextensionname.Separator + dmlextensionname.Ext

    builder = writer.builder
    builder.write_element_with_attributes_start(prefix_ext, dmlextensionname.Uri, ext.uri)
    builder.write_attribute(xmlns_with_pref_c14, name_space_c14)
    builder.start_element(prefix_c14_with_ext_name)
    dmlchartcommonwriter.write_shape_properties(ext.dml_chart_sp_pr, writer, False, prefix_c14)
    builder.end_element(prefix_c14_with_ext_name)
    builder.end_element(prefix_ext)


def write_nv_pr_ext(writer: IDmlShapeWriterContext, ext: DmlExtension) -> None:

    if ext.nv_pr is None:
        return

    prefix = 'dgm14'
    pref_with_ext_name = prefix + dmlextensionname.Separator + dmlextensionname.CNvPr
    xmlns_with_prefix = dmlextensionname.Xmlns + dmlextensionname.Separator + prefix
    nv_pr = ext.nv_pr
    start_extension(writer, ext)

    builder = writer.builder
    builder.write_element_with_attributes_start(pref_with_ext_name, xmlns_with_prefix,
                                                dmlextensionsnamespace.Diagram2010)
    builder.write_attribute_string('id', NumberFormatting.int32(nv_pr.id))
    builder.write_attribute_string('name', nv_pr.name)

    hlink_click = nv_pr.hlink_click
    if hlink_click is not None:
        dmlhlinkwriter.write_hlink('a:hlinkClick', hlink_click.id, hlink_click.target_frame,
                                       hlink_click.tooltip, hlink_click.extensions, writer)

    hlink_hover = nv_pr.hlink_hover
    if hlink_hover is not None:
        dmlhlinkwriter.write_hlink('a:hlinkHover', hlink_hover.id, hlink_hover.target_frame,
                                       hlink_hover.tooltip, hlink_hover.extensions, writer)

    builder.end_element(pref_with_ext_name)
    end_extension(writer)


def write_raw(ext: DmlExtension, writer: IDmlShapeWriterContext) -> None:
    text = ext.get_xml_to_write(writer.compliance)

    for key, value in ext.embedded_images:
        old_rel_id = f' r:embed="{key}"'
        if value is None:
            # The case of the non-valid image data. Remove this relation.
            new_rel_id = ''
        else:
            # Write the corresponding image, and replace the old Id with the correct one.
            new_rel_id = f' r:embed="{writer.write_image_bin_data(value)}"'

        text = text.replace(old_rel_id, new_rel_id)

    writer.builder.write_raw(text)


def write_svg_blip(ext: DmlExtension, writer: IDmlShapeWriterContext, prefix: str) -> None:
    builder = writer.builder
    prefix_asvg = 'asvg'
    prefix_asvg_with_ext_name = prefix_asvg + dmlextensionname.Separator + dmlextensionname.SvgBlip
    xmlms_with_prefix_asvg = dmlextensionname.Xmlns + dmlextensionname.Separator + prefix_asvg
    prefix_ext = prefix + dmlextensionname.Separator + dmlextensionname.Ext

    builder.write_element_with_attributes_start(prefix_ext, dmlextensionname.Uri, ext.uri)
    builder.start_element(prefix_asvg_with_ext_name)
    builder.write_attribute(xmlms_with_prefix_asvg, dmlextensionsnamespace.Svg)
    dmlfillwriter.write_blip_image(ext.svg_blip, writer)
    builder.end_element(prefix_asvg_with_ext_name)
    builder.end_element(prefix_ext)


def write_unique_id_extension(ext: DmlExtension, writer: IDmlShapeWriterContext, prefix: str) -> None:
    builder = writer.builder

    # The id is a Guid in C#; here it is held as its text, and Guid.Empty is the all-zero text.
    data_label_id = ext.data_label_id
    if data_label_id is None or str(data_label_id) in ('', '00000000-0000-0000-0000-000000000000'):
        if ext.xml_doc:
            write_raw(ext, writer)
        return

    prefix_c16 = 'c16'
    prefix_c16_with_ext_name = prefix_c16 + dmlextensionname.Separator + dmlextensionname.UniqueId
    xmlms_with_prefix_c16 = dmlextensionname.Xmlns + dmlextensionname.Separator + prefix_c16
    prefix_ext = prefix + dmlextensionname.Separator + dmlextensionname.Ext

    builder.write_element_with_attributes_start(prefix_ext, dmlextensionname.Uri, ext.uri)
    builder.write_attribute(xmlms_with_prefix_c16, dmlextensionsnamespace.Chart2014)
    # ToString("B").ToUpperInvariant(): braces around the upper-case text.
    label_id = '{' + str(data_label_id).upper() + '}'
    builder.write_element_with_attributes(prefix_c16_with_ext_name, dmlextensionname.Val, label_id)
    builder.end_element(prefix_ext)


def write_use_local_dpi_ext(writer: IDmlShapeWriterContext, ext: DmlExtension) -> None:
    write_bool_extension(writer, ext, 'a14', dmlextensionname.UseLocalDpi, ext.use_local_dpi,
                         dmlextensionsnamespace.DrawingMain)


def write_video_pr_extension(ext: DmlExtension, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder

    if ext.web_video_pr is not None:
        prefix = 'a'
        prefix_wp15 = 'wp15'
        prefix_wp15_with_ext_name = prefix_wp15 + dmlextensionname.Separator + dmlextensionname.WebVideoPr
        xmlms_with_prefix_wp15 = dmlextensionname.Xmlns + dmlextensionname.Separator + prefix_wp15
        prefix_ext = prefix + dmlextensionname.Separator + dmlextensionname.Ext

        builder.write_element_with_attributes_start(prefix_ext, dmlextensionname.Uri, ext.uri)

        # Write webVideoPr element that specifies the properties for displaying an online video to the user.
        builder.write_element_with_attributes_start(prefix_wp15_with_ext_name, xmlms_with_prefix_wp15,
                                                    dmlextensionsnamespace.WordprocessingDrawing2012)

        web_video_pr = ext.web_video_pr

        builder.write_attribute_string(dmlextensionname.EmbeddedHtml, web_video_pr.embed_html)
        builder.write_attribute_string('h', formatterpal.double_to_str(web_video_pr.frame_height))
        builder.write_attribute_string('w', formatterpal.double_to_str(web_video_pr.frame_width))

        builder.end_element(prefix_wp15_with_ext_name)
        builder.end_element(prefix_ext)
    else:
        write_raw(ext, writer)