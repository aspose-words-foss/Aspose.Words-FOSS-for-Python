from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.rw.docx.writer.docxwriter import DocxWriter
    from aspose.words_foss.model.saving.markdownofficemathexportmode import MarkdownOfficeMathExportMode
    from aspose.words_foss.rw.markdown.writer.markdownwriter import MarkdownWriter
    from aspose.words_foss.model.validation.nullofficemathtoshapeconverter import NullOfficeMathToShapeConverter
    from aspose.words_foss.model.validation.officemathtoshapeconverter import OfficeMathToShapeConverter
    from aspose.words_foss.rw.txt.writer.txtwriter import TxtWriter
    from aspose.words_foss.rw.vml.vmlshapetypereader import VmlShapeTypeReader
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    DocxWriter = _lazy_import(globals(), 'DocxWriter', 'aspose.words_foss.rw.docx.writer.docxwriter', 'DocxWriter')
    MarkdownOfficeMathExportMode = _lazy_import(globals(), 'MarkdownOfficeMathExportMode', 'aspose.words_foss.model.saving.markdownofficemathexportmode', 'MarkdownOfficeMathExportMode')
    MarkdownWriter = _lazy_import(globals(), 'MarkdownWriter', 'aspose.words_foss.rw.markdown.writer.markdownwriter', 'MarkdownWriter')
    NullOfficeMathToShapeConverter = _lazy_import(globals(), 'NullOfficeMathToShapeConverter', 'aspose.words_foss.model.validation.nullofficemathtoshapeconverter', 'NullOfficeMathToShapeConverter')
    OfficeMathToShapeConverter = _lazy_import(globals(), 'OfficeMathToShapeConverter', 'aspose.words_foss.model.validation.officemathtoshapeconverter', 'OfficeMathToShapeConverter')
    TxtWriter = _lazy_import(globals(), 'TxtWriter', 'aspose.words_foss.rw.txt.writer.txtwriter', 'TxtWriter')
    VmlShapeTypeReader = _lazy_import(globals(), 'VmlShapeTypeReader', 'aspose.words_foss.rw.vml.vmlshapetypereader', 'VmlShapeTypeReader')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.document.idocumentwriter import IDocumentWriter
    from aspose.words_foss.model.drawing.ivmlshapetypereader import IVmlShapeTypeReader
    from aspose.words_foss.model.saving.saveoptions import SaveOptions


def create_office_math_to_shape_converter(doc: Document, saveOptions: SaveOptions) -> OfficeMathToShapeConverter:
    save_format = saveOptions.save_format
    if save_format in (
        SaveFormat.Html,
        SaveFormat.Mhtml,
        SaveFormat.Epub,
        SaveFormat.Azw3,
        SaveFormat.Mobi,
    ):
        html_save_options = saveOptions
        if html_save_options.is_convert_office_math_to_shape:
            return OfficeMathToShapeConverter(doc, saveOptions.save_format)
        return NullOfficeMathToShapeConverter(doc)

    if save_format in (SaveFormat.Doc, SaveFormat.WordML, SaveFormat.Rtf):
        raise NotSupportedException(f"FOSS: saving to the {save_format.name.upper()} file format is not supported in the Aspose.Words FOSS version.")

    if save_format in (
        SaveFormat.Bmp,
        SaveFormat.Docm,
        SaveFormat.Docx,
        SaveFormat.Dot,
        SaveFormat.Dotm,
        SaveFormat.Dotx,
        SaveFormat.Emf,
        SaveFormat.Eps,
        SaveFormat.FlatOpc,
        SaveFormat.FlatOpcMacroEnabled,
        SaveFormat.FlatOpcTemplate,
        SaveFormat.FlatOpcTemplateMacroEnabled,
        SaveFormat.Gif,
        SaveFormat.HtmlFixed,
        SaveFormat.Jpeg,
        SaveFormat.Odt,
        SaveFormat.OpenXps,
        SaveFormat.Ott,
        SaveFormat.Pdf,
        SaveFormat.Png,
        SaveFormat.Ps,
        SaveFormat.Pcl,
        SaveFormat.Svg,
        SaveFormat.Text,
        SaveFormat.Tiff,
        SaveFormat.XamlFixed,
        SaveFormat.XamlFlow,
        SaveFormat.XamlFlowPack,
        SaveFormat.Xps,
        SaveFormat.Xlsx,
        SaveFormat.Docling,
        SaveFormat.WebP,
    ):
        return NullOfficeMathToShapeConverter(doc)

    if save_format == SaveFormat.Markdown:
        markdown_save_options = saveOptions
        if markdown_save_options.office_math_export_mode == MarkdownOfficeMathExportMode.Image:
            return OfficeMathToShapeConverter(doc, saveOptions.save_format)
        return NullOfficeMathToShapeConverter(doc)

    return None


def create_vml_shape_type_reader() -> IVmlShapeTypeReader:
    return VmlShapeTypeReader()


def create_writer(fileFormat: SaveFormat) -> IDocumentWriter:
    if fileFormat in (
        SaveFormat.Doc,
        SaveFormat.Dot,
        SaveFormat.Rtf,
        SaveFormat.WordML,
        SaveFormat.Pdf,
        SaveFormat.Ps,
        SaveFormat.Pcl,
        SaveFormat.Xps,
        SaveFormat.OpenXps,
        SaveFormat.XamlFixed,
        SaveFormat.Svg,
        SaveFormat.HtmlFixed,
        SaveFormat.Html,
        SaveFormat.Mhtml,
        SaveFormat.Odt,
        SaveFormat.Ott,
        SaveFormat.Epub,
        SaveFormat.Azw3,
        SaveFormat.Mobi,
        SaveFormat.XamlFlow,
        SaveFormat.XamlFlowPack,
        SaveFormat.Emf,
        SaveFormat.Tiff,
        SaveFormat.Png,
        SaveFormat.Bmp,
        SaveFormat.Jpeg,
        SaveFormat.Gif,
        SaveFormat.Eps,
        SaveFormat.WebP,
        SaveFormat.Xlsx,
        SaveFormat.Docling,
    ):
        raise NotSupportedException(f"FOSS: saving to the {fileFormat.name.upper()} file format is not supported in the Aspose.Words FOSS version.")

    if fileFormat in (
        SaveFormat.Docx,
        SaveFormat.Docm,
        SaveFormat.Dotx,
        SaveFormat.Dotm,
        SaveFormat.FlatOpc,
        SaveFormat.FlatOpcMacroEnabled,
        SaveFormat.FlatOpcTemplate,
        SaveFormat.FlatOpcTemplateMacroEnabled,
    ):
        return DocxWriter()

    if fileFormat == SaveFormat.Text:
        return TxtWriter()

    if fileFormat == SaveFormat.Markdown:
        return MarkdownWriter()

    raise ArgumentException("Invalid file format requested.")
