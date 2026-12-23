from __future__ import annotations

import typing
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.idocumentreader import IDocumentReader
from aspose.words_foss.model.lists.list import List
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss.model.sections.sectionstart import SectionStart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from dotnet.encoding import Encoding
    from dotnet.encoding import StreamReader
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.loading.documentdirection import DocumentDirection
    from aspose.words_foss.rw.factories.fileformatdetector import FileFormatDetector
    from aspose.words_foss.model.document.fileformatinfo import FileFormatInfo
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.lists.listtype import ListType
    from aspose.words_foss.model.progress.loadingprogressprocessor import LoadingProgressProcessor
    from aspose.words_foss.rw.txt.reader.txtfontsetter import TxtFontSetter
    from aspose.words_foss.model.loading.txtloadoptions import TxtLoadOptions
    from aspose.words_foss.rw.txt.reader.paragraphreader.txtnumbering import TxtNumbering
    from aspose.words_foss.rw.txt.reader.paragraphreader.txtparagraph import TxtParagraph
    from aspose.words_foss.rw.txt.reader.paragraphreader.txtparagraphreader import TxtParagraphReader
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    DocumentDirection = _lazy_import(globals(), 'DocumentDirection', 'aspose.words_foss.model.loading.documentdirection', 'DocumentDirection')
    FileFormatDetector = _lazy_import(globals(), 'FileFormatDetector', 'aspose.words_foss.rw.factories.fileformatdetector', 'FileFormatDetector')
    ListType = _lazy_import(globals(), 'ListType', 'aspose.words_foss.model.lists.listtype', 'ListType')
    LoadingProgressProcessor = _lazy_import(globals(), 'LoadingProgressProcessor', 'aspose.words_foss.model.progress.loadingprogressprocessor', 'LoadingProgressProcessor')
    TxtFontSetter = _lazy_import(globals(), 'TxtFontSetter', 'aspose.words_foss.rw.txt.reader.txtfontsetter', 'TxtFontSetter')
    TxtLoadOptions = _lazy_import(globals(), 'TxtLoadOptions', 'aspose.words_foss.model.loading.txtloadoptions', 'TxtLoadOptions')
    TxtParagraphReader = _lazy_import(globals(), 'TxtParagraphReader', 'aspose.words_foss.rw.txt.reader.paragraphreader.txtparagraphreader', 'TxtParagraphReader')


class TxtReader(IDocumentReader):
    @overload
    def __init__(self, stream: typing.IO[bytes], loadOptions: LoadOptions, fileFormatInfo: FileFormatInfo, document: Document, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], document: Document, fileFormatInfo: FileFormatInfo, /) -> None: ...
    def __init__(self, stream: typing.IO[bytes], loadOptions: LoadOptions | Document, fileFormatInfo: FileFormatInfo, document: Document = ..., /) -> None:
        self.__document_builder = None
        self.__prev_paragraph = None
        self.__paragraph_lists = None
        self.__space_width = -1.0
        self.__stream = None
        self.__document = None
        self.__encoding = None
        self.__has_rtl_script = False
        self.__load_options = None

        if document is ...:
            document = loadOptions
            loadOptions = None

        self.__stream = stream
        self.__document = document

        if isinstance(loadOptions, TxtLoadOptions):
            self.__load_options = loadOptions
        else:
            self.__load_options = TxtLoadOptions(loadOptions)

        if fileFormatInfo is not None:
            info = fileFormatInfo
        else:
            detector = FileFormatDetector()
            info = detector.detect(self.__stream)

        self.__encoding = TxtReader.get_encoding(self.__load_options, info)
        self.__has_rtl_script = info.has_rtl_script
        self.__space_width = -1.0

    def decrypt(self) -> typing.IO[bytes]:
        return None

    @staticmethod
    def get_encoding(loadOptions: LoadOptions, fileFormatInfo: FileFormatInfo) -> Encoding:
        if loadOptions is not None and loadOptions.encoding is not None:
            return loadOptions.encoding

        if fileFormatInfo is not None and fileFormatInfo.encoding is not None:
            return fileFormatInfo.encoding

        return Encoding.UTF8

    def get_indent_in_points(self, indentInChars: int) -> float:
        if self.__space_width < 0:
            self.__space_width = self.get_text_width("w")
        return self.__space_width * indentInChars

    def get_text_width(self, text: str) -> float:
        if self.__document_builder is None:
            doc_builder = DocumentBuilder()
            TxtReader.set_font_properties(doc_builder)
        else:
            doc_builder = self.__document_builder

        font = doc_builder.font
        drawing_font = doc_builder.document.font_provider.fetch_dr_font(
            font.name, float(font.size), font.font_style)
        return drawing_font.get_text_width_points(text)

    @property
    def is_encrypted(self) -> bool:
        return False

    def read(self) -> None:
        # For safety reasons. Obtaining a non-empty document is unlikely.
        was_empty_document = self.__document.first_section is None
        self.__document_builder = DocumentBuilder(self.__document)

        # WORDSNET-19067 Paragraph BiDi attribute follows the DocumentDirection load option.
        if (self.__load_options.document_direction == DocumentDirection.RightToLeft or
                (self.__load_options.document_direction == DocumentDirection.Auto and self.__has_rtl_script)):
            self.__document_builder.paragraph_format.bidi = True

        TxtReader.set_font_properties(self.__document_builder)
        paragraph_reader = TxtParagraphReader(StreamReader(self.__stream, self.__encoding), self.__load_options)
        self.__paragraph_lists = {}
        self.__space_width = -1.0

        # WORDSNET-22891 TXT loading progress notification.
        progress_processor = LoadingProgressProcessor(self.__document, self.__load_options)
        paragraphs = paragraph_reader.read(progress_processor)
        for paragraph in paragraphs:
            self.write(paragraph)
        self.remove_numbers_in_need()

        if was_empty_document and not self.__document.first_section.body.last_paragraph.has_child_nodes:
            self.__document.first_section.body.last_paragraph.remove()

        # Fonts are set to the runs depending on text language, as MS Word does.
        self.__document_builder.document.accept(TxtFontSetter())

        # WORDSNET-17877 Set locale-dependent default page size.
        self.__document.first_section.sect_pr.set_default_page_size()

    def remove_numbers_in_need(self) -> None:
        if self.__prev_paragraph is not None and self.__prev_paragraph.numbering is not None:
            self.__document_builder.list_format.remove_numbers()

    @overload
    @staticmethod
    def set_font_properties(documentBuilder: DocumentBuilder, /) -> None: ...
    @overload
    @staticmethod
    def set_font_properties(font: Font, /) -> None: ...
    @staticmethod
    def set_font_properties(documentBuilder: DocumentBuilder | Font, /) -> None:
        if isinstance(documentBuilder, DocumentBuilder):
            TxtReader.set_font_properties(documentBuilder.font)
            return

        font = documentBuilder
        font.name = TxtFontSetter.DefaultFont
        font.size = 10.5
        font.size_bi = 10.5

    def set_list_formating(self, numbering: TxtNumbering) -> None:
        self.__document_builder.list_format.list_level_number = numbering.list_level_number
        self.__document_builder.list_format.list_level.number_style = numbering.numbering_style.number_style

        # WORDSNET-9968 Font properties are set for a ListLevel, in case the document starts from a list paragraph.
        TxtReader.set_font_properties(self.__document_builder.list_format.list_level.font)

        self.__document_builder.list_format.list_level.number_format = (
            numbering.numbering_style.get_number_format(numbering.list_level_number))

    def set_list_to_document(self, paragraph: TxtParagraph) -> None:

        if paragraph.numbering.prev_numbering_paragraph is not None:
            list_ = dictionaryextension.get_value_or_null(
                self.__paragraph_lists, paragraph.numbering.prev_numbering_paragraph)
        elif paragraph.numbering.parent_numbering_paragraph is not None:
            list_ = dictionaryextension.get_value_or_null(
                self.__paragraph_lists, paragraph.numbering.parent_numbering_paragraph)
        else:
            list_ = self.__document_builder.document.lists.add_empty(
                ListType.MultiLevel if paragraph.numbering.numbering_style.is_levels_supported
                else ListType.SingleLevel)

        self.__paragraph_lists[paragraph] = list_
        self.__document_builder.list_format.list = list_

    def write(self, paragraph: TxtParagraph) -> None:
        if paragraph.numbering is not None:
            self.write_list(paragraph)
        else:
            self.remove_numbers_in_need()
            self.write_paragraph(paragraph)

        self.__prev_paragraph = paragraph

    def write_list(self, paragraph: TxtParagraph) -> None:
        self.set_list_to_document(paragraph)
        self.set_list_formating(paragraph.numbering)

        number_pos = self.get_indent_in_points(paragraph.numbering.number_position)
        number_text = paragraph.numbering.text
        if number_text is None:
            number_text = ''
        number_width = self.get_text_width(number_text + "  ")
        self.__document_builder.paragraph_format.left_indent = number_pos + number_width
        self.__document_builder.paragraph_format.first_line_indent = -number_width

        paragraph.write(self.__document_builder, self.__load_options)

        # WORDSNET-10612 A list paragraph may end with a page break symbol (0x12).
        if paragraph.is_new_section_requested:
            self.__document_builder.insert_section(SectionStart.NewPage)

    def write_paragraph(self, paragraph: TxtParagraph) -> None:
        self.__document_builder.paragraph_format.left_indent = self.get_indent_in_points(paragraph.left_indent)
        self.__document_builder.paragraph_format.first_line_indent = self.get_indent_in_points(
            paragraph.first_line_indent)

        paragraph.write(self.__document_builder, self.__load_options)

        if paragraph.is_new_section_requested:
            self.__document_builder.insert_section(SectionStart.NewPage)