from __future__ import annotations
import typing

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.rw.docx.reader.chartinserter import ChartInserter
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.docx.reader.docxdefaultthemereader import DocxDefaultThemeReader
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.document.fileformatinfo import FileFormatInfo
    from aspose.words_foss.rw.html.reader.htmldocumentinserter import HtmlDocumentInserter
    from aspose.words_foss.model.document.htmlinsertoptions import HtmlInsertOptions
    from aspose.words_foss.model.document.ichartinserter import IChartInserter
    from aspose.words_foss.model.themes.idefaultthemeprovider import IDefaultThemeProvider
    from aspose.words_foss.model.document.idocumentreader import IDocumentReader
    from aspose.words_foss.rw.markdown.reader.markdownreader import MarkdownReader
    from aspose.words_foss.rw.docx.reader.openxmldocumentreader import OpenXmlDocumentReader
    from aspose.words_foss.rw.txt.reader.txtreader import TxtReader
    from aspose.words_foss.model.document.unsupportedfileformatexception import UnsupportedFileFormatException
else:
    ChartInserter = _lazy_import(globals(), 'ChartInserter', 'aspose.words_foss.rw.docx.reader.chartinserter', 'ChartInserter')
    DocxDefaultThemeReader = _lazy_import(globals(), 'DocxDefaultThemeReader', 'aspose.words_foss.rw.docx.reader.docxdefaultthemereader', 'DocxDefaultThemeReader')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    HtmlDocumentInserter = _lazy_import(globals(), 'HtmlDocumentInserter', 'aspose.words_foss.rw.html.reader.htmldocumentinserter', 'HtmlDocumentInserter')
    MarkdownReader = _lazy_import(globals(), 'MarkdownReader', 'aspose.words_foss.rw.markdown.reader.markdownreader', 'MarkdownReader')
    OpenXmlDocumentReader = _lazy_import(globals(), 'OpenXmlDocumentReader', 'aspose.words_foss.rw.docx.reader.openxmldocumentreader', 'OpenXmlDocumentReader')
    TxtReader = _lazy_import(globals(), 'TxtReader', 'aspose.words_foss.rw.txt.reader.txtreader', 'TxtReader')
    UnsupportedFileFormatException = _lazy_import(globals(), 'UnsupportedFileFormatException', 'aspose.words_foss.model.document.unsupportedfileformatexception', 'UnsupportedFileFormatException')


def create_chart_inserter() -> IChartInserter:
    return ChartInserter()


def create_default_theme_provider() -> IDefaultThemeProvider:
    return DocxDefaultThemeReader()


def create_html_document_inserter(html: str, insertionOptions: HtmlInsertOptions, documentBuilder: DocumentBuilder, bookmarkNames: HashSetGeneric[str]) -> IDocumentReader:
    return HtmlDocumentInserter(html, insertionOptions, documentBuilder, bookmarkNames)


def create_reader(stream: typing.IO[bytes], loadOptions: LoadOptions, loadFormat: LoadFormat, fileFormatInfo: FileFormatInfo, document: Document) -> IDocumentReader:
    if loadFormat in (LoadFormat.Doc, LoadFormat.Dot, LoadFormat.DocPreWord60):
        raise NotSupportedException(f"FOSS: {loadFormat.name.upper()} file format is not supported in the Aspose.Words FOSS version.")
    if loadFormat == LoadFormat.Html:
        raise NotSupportedException("FOSS: HTML file format is not supported in the Aspose.Words FOSS version.")
    if loadFormat in (LoadFormat.Mhtml, LoadFormat.Mobi, LoadFormat.Azw3, LoadFormat.Chm, LoadFormat.Epub, LoadFormat.Rtf, LoadFormat.WordML):
        raise NotSupportedException(f"FOSS: {loadFormat.name.upper()} file format is not supported in the Aspose.Words FOSS version.")
    if loadFormat in (LoadFormat.Docx, LoadFormat.Docm, LoadFormat.Dotx, LoadFormat.Dotm, LoadFormat.FlatOpc, LoadFormat.FlatOpcMacroEnabled, LoadFormat.FlatOpcTemplate, LoadFormat.FlatOpcTemplateMacroEnabled):
        return OpenXmlDocumentReader(stream, loadOptions, fileFormatInfo, document)
    if loadFormat in (LoadFormat.Odt, LoadFormat.Ott):
        raise NotSupportedException(f"FOSS: {loadFormat.name.upper()} file format is not supported in the Aspose.Words FOSS version.")
    if loadFormat == LoadFormat.Text:
        return TxtReader(stream, loadOptions, fileFormatInfo, document)
    if loadFormat == LoadFormat.Markdown:
        return MarkdownReader(stream, loadOptions, fileFormatInfo, document)
    if loadFormat in (LoadFormat.Pdf, LoadFormat.Xml, LoadFormat.MsWorks):
        raise NotSupportedException(f"FOSS: {loadFormat.name.upper()} file format is not supported in the Aspose.Words FOSS version.")
    raise UnsupportedFileFormatException("Unsupported file format: " + loadFormat.name)
