from __future__ import annotations
import typing

from aspose.words_foss.rw.factories.fileformatdetector_partial_part_1 import FileFormatDetector_partial_part_1
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_parts
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.rw.mhtml.reader import mhtmlformatdetector
    from aspose.foundation.base import encodingutil
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.common.customtextreader import CustomTextReader
    from aspose.foundation.images import imageutil
    from aspose.foundation.opcpackaging.opcflatpackage import OpcFlatPackage
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from dotnet.encoding import streams
    from aspose.words_foss.model.nrx.docxrelationshiptype import DocxRelationshipType
    from aspose.words_foss.model.nrx.docxrelationshiptypes import DocxRelationshipTypes
    from aspose.words_foss.model.document.fileformatinfo import FileFormatInfo
    from aspose.words_foss.rw.html.reader.htmlformatdetector import HtmlFormatDetector
    from aspose.words_foss.rw.txt.reader.txtformatdetector import TxtFormatDetector
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    mhtmlformatdetector = _lazy_import(globals(), 'mhtmlformatdetector', 'aspose.words_foss.rw.mhtml.reader', 'mhtmlformatdetector')
    encodingutil = _lazy_import(globals(), 'encodingutil', 'aspose.foundation.base', 'encodingutil')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    CustomTextReader = _lazy_import(globals(), 'CustomTextReader', 'aspose.foundation.common.customtextreader', 'CustomTextReader')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    OpcFlatPackage = _lazy_import(globals(), 'OpcFlatPackage', 'aspose.foundation.opcpackaging.opcflatpackage', 'OpcFlatPackage')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    DocxRelationshipType = _lazy_import(globals(), 'DocxRelationshipType', 'aspose.words_foss.model.nrx.docxrelationshiptype', 'DocxRelationshipType')
    DocxRelationshipTypes = _lazy_import(globals(), 'DocxRelationshipTypes', 'aspose.words_foss.model.nrx.docxrelationshiptypes', 'DocxRelationshipTypes')
    HtmlFormatDetector = _lazy_import(globals(), 'HtmlFormatDetector', 'aspose.words_foss.rw.html.reader.htmlformatdetector', 'HtmlFormatDetector')
    TxtFormatDetector = _lazy_import(globals(), 'TxtFormatDetector', 'aspose.words_foss.rw.txt.reader.txtformatdetector', 'TxtFormatDetector')


class FileFormatDetector(FileFormatDetector_partial_part_1):
    __pdf_header: list[int] = [0x25, 0x50, 0x44, 0x46, 0x2D]  # %PDF-
    __pdf_trailer: list[int] = [0x25, 0x25, 0x45, 0x4F, 0x46]  # %%EOF
    __pdf_trailer_offset: int = 1024
    __text_reader: CustomTextReader = None
    __file_format_info: FileFormatInfo = None

    @classmethod
    def _static_init(cls) -> None:
        # Register encodings supported in the desktop .NET Framework but not in .NET Standard.
        encodingutil.register_encodings()

    def detect_markdown(self) -> FileFormatInfo:
        from aspose.words_foss.rw.markdown.formatdetector.markdownformatdetector import MarkdownFormatDetector
        self.__text_reader.step_first()
        return MarkdownFormatDetector.detect(self.__text_reader)

    def detect_plain_text(self) -> FileFormatInfo:
        self.__text_reader.step_first()
        return TxtFormatDetector.detect(self.__text_reader)

    @staticmethod
    def get_name_of_application(relsStream: typing.IO[bytes]) -> str:
        if _fast_paths.ENABLED:
            result = _fast_parts.get_name_of_application(relsStream)
            if result is not _fast_paths.DECLINED:
                return result
        return FileFormatDetector._get_name_of_application_port(relsStream)

    @staticmethod
    def _get_name_of_application_port(relsStream: typing.IO[bytes]) -> str:
        if streams.length(relsStream) > 0:
            reader = AnyXmlReader(relsStream)
            while reader.read_child("Properties"):
                if reader.local_name == "Application":
                    return reader.read_string()
                reader.ignore_element()
        return ""

    @staticmethod
    def has_pdf_trailer(stream: typing.IO[bytes]) -> bool:
        initial_stream_position = stream.tell()
        # Acrobat viewers require only that the %%EOF marker appear somewhere within the last 1024 bytes of the file.
        # Adobe Portable Document Format, implementation note 18 in Appendix H.
        length = streams.length(stream)
        trailer = FileFormatDetector.__pdf_trailer
        header = FileFormatDetector.__pdf_header
        if length > FileFormatDetector.__pdf_trailer_offset:
            start_position = length - FileFormatDetector.__pdf_trailer_offset
        else:
            start_position = length - len(header)
        stream.seek(start_position)
        buffer = [0] * (length - start_position)
        read_count = streams.read(stream, buffer, 0, len(buffer))
        bytes_index = 0
        buffer_index = read_count - len(trailer)
        while buffer_index >= 0:
            bytes_index = 0
            while bytes_index < len(trailer) and buffer[buffer_index + bytes_index] == trailer[bytes_index]:
                bytes_index += 1
            if bytes_index == len(trailer):
                break
            buffer_index -= 1
        stream.seek(initial_stream_position)
        return bytes_index == len(trailer)

    @staticmethod
    def is_pdf(stream: typing.IO[bytes]) -> bool:
        text_reader = CustomTextReader(stream)
        try:
            return FileFormatDetector.try_pdf(text_reader, None)
        finally:
            text_reader.rewind_stream()

    def try_encoding_aware_formats(self) -> bool:
        if FileFormatDetector.try_pdf(self.__text_reader, self.__file_format_info):
            return True

        # BOM is found on CustomTextReader creation and will be ignored during detection MHTML.
        # Although MHTML must be in ASCII we ignore erroneous BOM at the beginning if any.

        if self.try_mhtml():
            return True

        self.__text_reader.set_encoding_by_bom()

        if self.try_encoding_aware_formats_one_encoding():
            return True

        file_format_info = self.detect_markdown()
        if file_format_info is not None:
            self.__file_format_info = file_format_info
            return True

        # WORDSNET-23492 Check known image formats explicitly to filter out.
        file_format = imageutil.get_image_type(self.__text_reader.stream)
        if file_format != FileFormat.Unknown:
            return False

        # If all format detection attempts, except plain text, are failed, use plain text detection result
        file_format_info = self.detect_plain_text()
        if file_format_info is not None:
            self.__file_format_info = file_format_info
            return True

        return False

    def try_encoding_aware_formats_one_encoding(self) -> bool:
        return self.try_wml() or self.try_flat_opc() or self.try_html()

    def try_flat_opc(self) -> bool:
        # AN: The first condition detects if it is Flat Opc package.
        # The second detects if it is Word document. This is needed because any office documents can be saved as Flat Opc.
        # I think it is enough to detect Word 2007 XML documents.
        # AM. FlatOpc alt chunk does not contain mso-application element.
        is_detected = self.__text_reader.contains("<pkg:package")

        if is_detected:
            self.__text_reader.reset_state()
            package = OpcFlatPackage(self.__text_reader.stream)

            # MS Word does not allow saving Word XML as strict, that is why try to get the part only by transitional namespace (isStrict=false).
            document_part = package.get_part_by_relationship_type(
                None, DocxRelationshipTypes.get_type(DocxRelationshipType.OfficeDocument, False))
            if document_part is None:
                # Try to get a workbookPart by the strict DocxRelationshipType.
                document_part = package.get_part_by_relationship_type(
                    None, DocxRelationshipTypes.get_type(DocxRelationshipType.OfficeDocument, True))

            content_type = document_part.content_type
            if content_type == docxcontenttype.Document:
                self.__file_format_info.set_load_format(LoadFormat.FlatOpc)
            elif content_type == docxcontenttype.DocumentMacroEnabled:
                self.__file_format_info.set_load_format(LoadFormat.FlatOpcMacroEnabled)
            elif content_type == docxcontenttype.Template:
                self.__file_format_info.set_load_format(LoadFormat.FlatOpcTemplate)
            elif content_type == docxcontenttype.TemplateMacroEnabled:
                self.__file_format_info.set_load_format(LoadFormat.FlatOpcTemplateMacroEnabled)
            else:
                # Unknown content type.
                is_detected = False

        return is_detected

    def try_html(self) -> bool:
        self.__text_reader.set_encoding_by_bom()

        file_format_info = HtmlFormatDetector.detect(self.__text_reader)

        if file_format_info.load_format == LoadFormat.Html:
            self.__file_format_info = file_format_info
            return True

        return False

    def try_mhtml(self) -> bool:
        file_format_info = mhtmlformatdetector.detect(self.__text_reader)

        if file_format_info is not None:
            self.__file_format_info = file_format_info
            return True

        return False

    @staticmethod
    def try_pdf(textReader: CustomTextReader, fileFormatInfo: FileFormatInfo) -> bool:
        if streams.length(textReader.stream) < len(FileFormatDetector.__pdf_header) + len(FileFormatDetector.__pdf_trailer):
            return False

        # WORDSNET-19937 Experiments shows that Acrobat Reader handles files where %PDF-1.x header lies within the first 1024 bytes of the file.
        # CustomTextReader.Contains checks whether prefix of the stream contains given value.
        # Uses a part of the stream which is already read to internal buffer of the reader but
        # not more than 512 characters (it is enough for now but can be extended to 1024 if such document will be find out)
        # WORDSNET-25454 Check also PDF trailers.
        if textReader.contains_binary(FileFormatDetector.__pdf_header) and FileFormatDetector.has_pdf_trailer(textReader.stream):
            if fileFormatInfo is not None:
                fileFormatInfo.set_load_format(LoadFormat.Pdf)

            return True

        return False

    def try_wml(self) -> bool:
        is_detected = self.__text_reader.contains("<w:wordDocument")

        if is_detected:
            self.__file_format_info.set_load_format(LoadFormat.WordML)

        return is_detected


FileFormatDetector._static_init()