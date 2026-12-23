from __future__ import annotations
import typing
from typing import overload

from aspose.foundation.common.zipexception import ZipException
from aspose.words_foss.model.document.loadformat import LoadFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.doc.reader import legacydocumentreader
    from aspose.words_foss.rw.odt.reader import odtreader
    from aspose.words_foss.model.document.applicationtype import ApplicationType
    from aspose.foundation.base import stringutil
    from aspose.foundation.common.customtextreader import CustomTextReader
    from aspose.foundation.common.zipreaderpal import ZipReaderPal
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.digitalsignatures.digitalsignaturetype import DigitalSignatureType
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
    from aspose.words_foss.model.document.filecorruptedexception import FileCorruptedException
    from aspose.words_foss.rw.doc.fib import Fib
    from aspose.words_foss.model.document.fileformatinfo import FileFormatInfo
else:
    legacydocumentreader = _lazy_import(globals(), 'legacydocumentreader', 'aspose.words_foss.rw.doc.reader', 'legacydocumentreader')
    odtreader = _lazy_import(globals(), 'odtreader', 'aspose.words_foss.rw.odt.reader', 'odtreader')
    ApplicationType = _lazy_import(globals(), 'ApplicationType', 'aspose.words_foss.model.document.applicationtype', 'ApplicationType')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CustomTextReader = _lazy_import(globals(), 'CustomTextReader', 'aspose.foundation.common.customtextreader', 'CustomTextReader')
    ZipReaderPal = _lazy_import(globals(), 'ZipReaderPal', 'aspose.foundation.common.zipreaderpal', 'ZipReaderPal')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    DigitalSignatureType = _lazy_import(globals(), 'DigitalSignatureType', 'aspose.words_foss.model.digitalsignatures.digitalsignaturetype', 'DigitalSignatureType')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    FileCorruptedException = _lazy_import(globals(), 'FileCorruptedException', 'aspose.words_foss.model.document.filecorruptedexception', 'FileCorruptedException')
    Fib = _lazy_import(globals(), 'Fib', 'aspose.words_foss.rw.doc.fib', 'Fib')
    FileFormatInfo = _lazy_import(globals(), 'FileFormatInfo', 'aspose.words_foss.model.document.fileformatinfo', 'FileFormatInfo')


class FileFormatDetector_partial_part_1:
    @overload
    def detect(self, stream: typing.IO[bytes], /) -> FileFormatInfo: ...
    @overload
    def detect(self, stream: typing.IO[bytes], encoding: Encoding, /) -> FileFormatInfo: ...
    def detect(self, stream: typing.IO[bytes], encoding: Encoding = ..., /) -> FileFormatInfo:
        if encoding is ...:
            encoding = None
        init_pos = stream.tell()
        self._FileFormatDetector__text_reader = CustomTextReader(stream, Encoding.UTF8 if encoding is None else encoding)
        self._FileFormatDetector__file_format_info = FileFormatInfo()

        try:
            # Don't change the order unless you are sure this will work.

            # Each Try* method can return false to try other format
            # or throw an exception to show that a format has been detected but the stream is invalid.
            if not (self.try_doc() or self.try_ooxml_and_open_document() or self.try_rtf()):
                if encoding is None:
                    pos = stream.tell()
                    stream.seek(init_pos)
                    self._FileFormatDetector__text_reader = CustomTextReader(stream)
                    self._FileFormatDetector__text_reader.reset_state()
                    stream.seek(pos)
                self.try_encoding_aware_formats()
        finally:
            self._FileFormatDetector__text_reader.rewind_stream()

        return self._FileFormatDetector__file_format_info

    @property
    def encoding(self) -> Encoding:
        return self._FileFormatDetector__text_reader.encoding

    @staticmethod
    def get_application_type(applicationAttr: str) -> ApplicationType:
        # We cannot check equivalence to "Microsoft Office Word" because Word 2003 with CompatibilityPack2007
        # sets NameOfApplication as "Microsoft Office Outlook".
        if applicationAttr.startswith("Microsoft Office"):
            return ApplicationType.MsWord
        if applicationAttr.startswith("OpenOffice"):
            return ApplicationType.OpenOfficeWriter
        if applicationAttr.startswith("WPS"):
            return ApplicationType.WpsOffice

        return ApplicationType.Unknown

    def get_file_system_from_stream(self) -> FileSystem:
        self._FileFormatDetector__text_reader.reset_state()
        if self._FileFormatDetector__text_reader.has_binary_prefix(FileSystem.structured_storage_signature()):
            return FileSystem(self._FileFormatDetector__text_reader.stream)
        return None

    @staticmethod
    def get_pal_zip_reader(textReader: CustomTextReader) -> ZipReaderPal:
        textReader.reset_state()
        if textReader.has_binary_prefix(ZipReaderPal.file_header_signature()):
            return ZipReaderPal(textReader.stream)
        return None

    @staticmethod
    def has_wps_custom_data_scheme(relsStream: typing.IO[bytes]) -> bool:
        reader = AnyXmlReader(relsStream)
        if reader.local_name != "settings":
            return False
        value = reader.read_attribute("wpsCustomData", "")

        return value == "http://www.wps.cn/officeDocument/2013/wpsCustomData"

    def try_doc(self) -> bool:
        from aspose.words_foss.rw.factories.fileformatdetector import FileFormatDetector

        file_system = self.get_file_system_from_stream()

        if file_system is None:
            # Detect Word20/WordForMac50 document.
            self._FileFormatDetector__text_reader.rewind_stream()
            if (self._FileFormatDetector__text_reader.has_binary_prefix(legacydocumentreader.FilePrefixWord20)
                    or self._FileFormatDetector__text_reader.has_binary_prefix(
                        legacydocumentreader.FilePrefixWordForMac50)):
                self._FileFormatDetector__file_format_info.set_load_format(LoadFormat.Doc)
                self._FileFormatDetector__file_format_info.set_is_encrypted(False)
                return True

            return False

        # WORDSNET-4800 XLS or PPT files are recognized as DOC. We have to read a bit into the structured
        # storage to understand whether this is a Word document.
        if (file_system.contains_in_root_storage("\u0006DataSpaces")
                or (file_system.contains_in_root_storage("EncryptedPackage")
                    and file_system.contains_in_root_storage("EncryptionInfo"))):
            # When an OOXML document is encrypted, it is not possible to ascertained whether it is
            # an Excel, Word or PowerPoint document without decrypting it first so we just return DOCX.
            self._FileFormatDetector__file_format_info.set_load_format(LoadFormat.Docx)
            self._FileFormatDetector__file_format_info.set_is_encrypted(True)
        elif file_system.contains_in_root_storage("WordDocument"):
            # SPEED Read just a few bytes from one stream into memory.
            # No warning is needed at this moment.
            fib = Fib(BinaryReader(file_system.read_one_sector_from_stream_in_root_storage("WordDocument")), None, 0)

            # WORDSNET-26415 Try to detect document embedded into WordDocument stream.
            if not fib.is_valid:
                word_document = file_system.root["WordDocument"]
                inner_detector = FileFormatDetector()

                fi = inner_detector.detect(word_document)

                if fi.load_format != LoadFormat.Unknown:
                    self._FileFormatDetector__file_format_info.EmbeddedInWordDocument = True
                    self._FileFormatDetector__file_format_info.set_load_format(fi.load_format)
                    self._FileFormatDetector__file_format_info.set_encoding(fi.encoding)
                    return True

            if fib.is_pre_word_60:
                self._FileFormatDetector__file_format_info.set_load_format(LoadFormat.DocPreWord60)
            else:
                self._FileFormatDetector__file_format_info.set_load_format(
                    LoadFormat.Dot if fib.fDot else LoadFormat.Doc)

            self._FileFormatDetector__file_format_info.set_is_encrypted(fib.fEncrypted)

            # WORDSNET-17672 Check if document is digitally signed.
            # As far as I understood presence of those streams indicates that document is signed.
            is_xml_dsig = file_system.contains_in_root_storage("_xmlsignatures")
            is_crypto_api = file_system.contains_in_root_storage("_signatures")

            self._FileFormatDetector__file_format_info.set_is_digital_signature_present(
                is_xml_dsig or is_crypto_api)

            if is_xml_dsig:
                self._FileFormatDetector__file_format_info.digital_signature_type = DigitalSignatureType.XmlDsig
            elif is_crypto_api:
                self._FileFormatDetector__file_format_info.digital_signature_type = DigitalSignatureType.CryptoApi
            else:
                self._FileFormatDetector__file_format_info.digital_signature_type = DigitalSignatureType.Unknown

            self._FileFormatDetector__file_format_info.has_macros = (
                file_system.root.get_storage_safe("Macros") is not None)

            # Default value for DOC format.
            self._FileFormatDetector__file_format_info.application = ApplicationType.MsWord
        elif file_system.contains_in_root_storage("CONTENTS"):
            reader = BinaryReader(file_system.root["CONTENTS"])
            signature = Encoding.ASCII.get_string(reader.read_bytes(8))

        if file_system.contains_in_root_storage("WpsCustomData"):
            self._FileFormatDetector__file_format_info.application = ApplicationType.WpsOffice

        result = self._FileFormatDetector__file_format_info.load_format != LoadFormat.Unknown

        self._FileFormatDetector__file_format_info.file_system = file_system if result else None
        return self._FileFormatDetector__file_format_info.load_format != LoadFormat.Unknown

    def try_ooxml_and_open_document(self) -> bool:
        from aspose.words_foss.rw.docx.reader.docxreader import DocxReader
        from aspose.words_foss.rw.factories.fileformatdetector import FileFormatDetector

        zip_reader = None

        try:
            # Safe try to get zip reader.
            zip_reader = self.get_pal_zip_reader(self._FileFormatDetector__text_reader)
        # WORDSNET-16557 Word generates "file corrupted error" if source file is zip but it has corrupted content.
        except ZipException as ex:
            raise FileCorruptedException(ex)
        except Exception:
            # Do nothing.
            pass

        if zip_reader is None:
            return False

        try:
            while zip_reader.move_to_next_entry():
                # This code loops through all zip entries, it can be improved if really needed, but leave till later.

                # WORDSNET-8722 Compare ignoring case because seen "mimetype" in upper case when ODT document created by Windows 7 WordPad.
                entry_name = zip_reader.entry_file_name

                # OOXML
                if stringutil.equals_ignore_case(entry_name, "[Content_Types].xml"):
                    self._FileFormatDetector__file_format_info.set_load_format(
                        DocxReader.detect_load_format(zip_reader.load_entry_to_memory()))
                elif stringutil.equals_ignore_case(entry_name, "_rels/.rels"):
                    self._FileFormatDetector__file_format_info.set_is_digital_signature_present(
                        DocxReader.is_digital_signature_present(zip_reader.load_entry_to_memory()))
                elif stringutil.equals_ignore_case(entry_name, "word/_rels/document.xml.rels"):
                    self._FileFormatDetector__file_format_info.has_macros = (
                        DocxReader.is_vba_project_present(zip_reader.load_entry_to_memory()))
                # ODT
                elif stringutil.equals_ignore_case(entry_name, "mimetype"):
                    self._FileFormatDetector__file_format_info.set_load_format(
                        odtreader.detect_load_format(zip_reader.load_entry_to_memory()))
                elif stringutil.equals_ignore_case(entry_name, "META-INF/manifest.xml"):
                    manifest_stream = zip_reader.load_entry_to_memory()

                    is_encrypted = odtreader.is_encrypted(manifest_stream)
                    self._FileFormatDetector__file_format_info.set_is_encrypted(is_encrypted)

                    if not is_encrypted:
                        self._FileFormatDetector__file_format_info.set_load_format(
                            odtreader.detect_load_format_by_manifest(manifest_stream))
                elif stringutil.equals_ignore_case(entry_name, "META-INF/documentsignatures.xml"):
                    self._FileFormatDetector__file_format_info.set_is_digital_signature_present(
                        odtreader.is_digital_signature_present(zip_reader.load_entry_to_memory()))
                elif stringutil.equals_ignore_case(entry_name, "word/settings.xml"):
                    if self.has_wps_custom_data_scheme(zip_reader.load_entry_to_memory()):
                        self._FileFormatDetector__file_format_info.application = ApplicationType.WpsOffice
                elif stringutil.equals_ignore_case(entry_name, "docProps/app.xml"):
                    if self._FileFormatDetector__file_format_info.application == ApplicationType.Unknown:
                        self._FileFormatDetector__file_format_info.application = self.get_application_type(
                            FileFormatDetector.get_name_of_application(zip_reader.load_entry_to_memory()))
        finally:
            zip_reader.dispose()

        return self._FileFormatDetector__file_format_info.load_format != LoadFormat.Unknown

    def try_rtf(self) -> bool:
        result = self._FileFormatDetector__text_reader.has_binary_prefix("{\\rtf")

        if result:
            self._FileFormatDetector__file_format_info.set_load_format(LoadFormat.Rtf)

        return result