from __future__ import annotations
import typing

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_parts
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.tempfiler import TempFiler
    from aspose.foundation.opcpackaging import opcrelationshiptype
    from aspose.foundation.opcpackaging.opcflatpackage import OpcFlatPackage
    from aspose.foundation.opcpackaging.opcpackage import OpcPackage
    from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
    from aspose.foundation.warnings.iwarningcallbackcore import IWarningCallbackCore
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from dotnet.encoding import streams
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.docx.reader.docxdocumentreader import DocxDocumentReader
    from aspose.words_foss.model.nrx.docxrelationshiptype import DocxRelationshipType
    from aspose.words_foss.model.nrx.docxrelationshiptypes import DocxRelationshipTypes
    from aspose.words_foss.rw.docx.reader.docxtaskpaneaddinsreader import DocxTaskPaneAddinsReader
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from aspose.words_foss.rw.officecrypto.opcreferenceresolver import OpcReferenceResolver
    from aspose.words_foss.model.document.warningcallbackcoreadapter import WarningCallbackCoreAdapter
    from aspose.words_foss.rw.officecrypto.xmldsigreader import XmlDsigReader
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.rw.docx.reader import docxcustompartreader
    from aspose.words_foss.rw.docx.reader import docxreaderfactory
    from aspose.words_foss.model.properties import propertyname
else:
    TempFiler = _lazy_import(globals(), 'TempFiler', 'aspose.foundation.io.tempfiler', 'TempFiler')
    opcrelationshiptype = _lazy_import(globals(), 'opcrelationshiptype', 'aspose.foundation.opcpackaging', 'opcrelationshiptype')
    OpcFlatPackage = _lazy_import(globals(), 'OpcFlatPackage', 'aspose.foundation.opcpackaging.opcflatpackage', 'OpcFlatPackage')
    OpcPackage = _lazy_import(globals(), 'OpcPackage', 'aspose.foundation.opcpackaging.opcpackage', 'OpcPackage')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    DocxRelationshipType = _lazy_import(globals(), 'DocxRelationshipType', 'aspose.words_foss.model.nrx.docxrelationshiptype', 'DocxRelationshipType')
    DocxRelationshipTypes = _lazy_import(globals(), 'DocxRelationshipTypes', 'aspose.words_foss.model.nrx.docxrelationshiptypes', 'DocxRelationshipTypes')
    DocxTaskPaneAddinsReader = _lazy_import(globals(), 'DocxTaskPaneAddinsReader', 'aspose.words_foss.rw.docx.reader.docxtaskpaneaddinsreader', 'DocxTaskPaneAddinsReader')
    DocxXmlReader = _lazy_import(globals(), 'DocxXmlReader', 'aspose.words_foss.rw.docx.reader.docxxmlreader', 'DocxXmlReader')
    OpcReferenceResolver = _lazy_import(globals(), 'OpcReferenceResolver', 'aspose.words_foss.rw.officecrypto.opcreferenceresolver', 'OpcReferenceResolver')
    WarningCallbackCoreAdapter = _lazy_import(globals(), 'WarningCallbackCoreAdapter', 'aspose.words_foss.model.document.warningcallbackcoreadapter', 'WarningCallbackCoreAdapter')
    XmlDsigReader = _lazy_import(globals(), 'XmlDsigReader', 'aspose.words_foss.rw.officecrypto.xmldsigreader', 'XmlDsigReader')
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    docxcustompartreader = _lazy_import(globals(), 'docxcustompartreader', 'aspose.words_foss.rw.docx.reader', 'docxcustompartreader')
    docxreaderfactory = _lazy_import(globals(), 'docxreaderfactory', 'aspose.words_foss.rw.docx.reader', 'docxreaderfactory')
    propertyname = _lazy_import(globals(), 'propertyname', 'aspose.words_foss.model.properties', 'propertyname')


class DocxReader:
    """Reads a DOCX package into a Document."""

    def __init__(self, stream: typing.IO[bytes], doc: Document, loadOptions: LoadOptions) -> None:
        self.__temp_filer: TempFiler = TempFiler(loadOptions.temp_folder)
        self.__rel_types: DocxRelationshipTypes | None = None
        self.__package: OpcPackageBase
        if doc.original_load_format in (
            LoadFormat.FlatOpc,
            LoadFormat.FlatOpcTemplate,
            LoadFormat.FlatOpcMacroEnabled,
            LoadFormat.FlatOpcTemplateMacroEnabled,
        ):
            self.__package = OpcFlatPackage(stream)
        elif doc.original_load_format in (
            LoadFormat.Docx,
            LoadFormat.Docm,
            LoadFormat.Dotx,
            LoadFormat.Dotm,
        ):
            callback: IWarningCallbackCore | None = None
            if doc.warning_callback is not None:
                callback = WarningCallbackCoreAdapter(doc.warning_callback)
            self.__package = OpcPackage(stream, loadOptions.skip_formatting, callback, self.__temp_filer)
        else:
            raise InvalidOperationException(f"Unexpected LoadFormat value {doc.original_load_format.name}.")

        self.__doc: Document = doc
        self.__load_options: LoadOptions = loadOptions

        # WORDSNET-17739 Mimic Word and use original document size, when retrieving "Bytes" property from the model.
        # Max size of file MSW can open 512 Mb.
        length = streams.length(stream)
        self.__doc.built_in_document_properties[propertyname.Bytes].default_value_internal = (
            ((length + 2**31) & 0xFFFFFFFF) - 2**31
        )

        self.read_signatures()

    def check_iso_strict(self) -> None:
        if self.__package.exists(self.rel_types.office_document):
            # Get document.xml part by transition namespace.
            self.__package.fetch_part_by_relationship_type(None, self.rel_types.office_document)
        else:
            self.__rel_types = None

            # Actually we can stop here, and just call MarkAsIsoStrict(), but according to specification
            # ISO29500-1 p17.2.3 document has attribute w:conformance,
            # which we can also check to make sure it is strict.
            # Suppose we read strict OOXML.
            self.__doc.compliance_info.mark_as_iso_strict()

            # Try to get document.xml part by strict namespace.
            document_part = self.__package.fetch_part_by_relationship_type(None, self.rel_types.office_document)
            if document_part is not None:
                document_reader = docxreaderfactory.create_document_reader(
                    self.__package, document_part, self.__doc, self.__load_options, self.__doc.compliance_info
                )

                # If we successfully read OOXML document as strict, set the appropriate ComplianceInfo.
                # According to specification ISO29500-1, if this attribute is omitted, its default value is transitional.
                if document_reader.xml_reader.read_attribute("conformance", "") != "strict":
                    self.__doc.compliance_info.compliance = OoxmlComplianceCore.IsoTransitional

    @staticmethod
    def contains_relationship_of_type(relsStream: typing.IO[bytes], relType: str) -> bool:
        if _fast_paths.ENABLED:
            result = _fast_parts.contains_relationship_of_type(relsStream, relType)
            if result is not _fast_paths.DECLINED:
                return result
        return DocxReader._contains_relationship_of_type_port(relsStream, relType)

    @staticmethod
    def _contains_relationship_of_type_port(relsStream: typing.IO[bytes], relType: str) -> bool:
        reader = AnyXmlReader(relsStream)
        while reader.read_child("Relationships"):
            local_name = reader.local_name
            if local_name == "Relationship":
                if reader.read_attribute("Type", "") == relType:
                    return True
            else:
                reader.ignore_element()
        return False

    def create_package_child_part_reader(self, relType: str) -> DocxXmlReader:
        part = self.__package.get_part_by_relationship_type(None, relType)
        return DocxXmlReader(part, self.document.compliance_info) if part is not None else None

    @staticmethod
    def detect_load_format(contentTypesStream: typing.IO[bytes]) -> LoadFormat:
        if _fast_paths.ENABLED:
            result = _fast_parts.detect_load_format(contentTypesStream)
            if result is not _fast_paths.DECLINED:
                return result
        return DocxReader._detect_load_format_port(contentTypesStream)

    @staticmethod
    def _detect_load_format_port(contentTypesStream: typing.IO[bytes]) -> LoadFormat:
        reader = AnyXmlReader(contentTypesStream)
        while reader.read_child("Types"):
            local_name = reader.local_name
            if local_name in ("Default", "Override"):
                content_type = reader.read_attribute("ContentType", "")
                if content_type == docxcontenttype.Document:
                    return LoadFormat.Docx
                if content_type == docxcontenttype.DocumentMacroEnabled:
                    return LoadFormat.Docm
                if content_type == docxcontenttype.Template:
                    return LoadFormat.Dotx
                if content_type == docxcontenttype.TemplateMacroEnabled:
                    return LoadFormat.Dotm
            else:
                reader.ignore_element()
        return LoadFormat.Unknown

    @property
    def document(self) -> Document:
        return self.__doc

    @staticmethod
    def is_digital_signature_present(relsStream: typing.IO[bytes]) -> bool:
        return DocxReader.contains_relationship_of_type(
            relsStream, opcrelationshiptype.DigitalSignatureOrigin
        )

    @staticmethod
    def is_vba_project_present(relsStream: typing.IO[bytes]) -> bool:
        return DocxReader.contains_relationship_of_type(
            relsStream, DocxRelationshipTypes.get_type(DocxRelationshipType.Vba, False)
        )

    def read(self) -> None:
        from aspose.words_foss.rw.docx.reader import docxcorepropertiesreader
        from aspose.words_foss.rw.docx.reader import docxcustompropertiesreader
        from aspose.words_foss.rw.docx.reader import docxextentedpropertiesreader

        try:
            # We have to check if this Docx document is ISO/IEC 29500 Strict.
            self.check_iso_strict()
            docxcorepropertiesreader.read(self)
            docxextentedpropertiesreader.read(self)
            docxcustompropertiesreader.read(self)

            document_reader = self.read_document()
            DocxTaskPaneAddinsReader.read(document_reader)
            docxcustompartreader.read(
                self.__package.rels, self.__package, self.__doc.package_custom_parts
            )
        finally:
            if self.__temp_filer is not None:
                self.__temp_filer.cleanup()

    def read_document(self) -> DocxDocumentReader:
        document_part = self.__package.fetch_part_by_relationship_type(None, self.rel_types.office_document)
        document_reader = docxreaderfactory.create_document_reader(
            self.__package, document_part, self.__doc, self.__load_options, self.__doc.compliance_info
        )
        document_reader.read()

        return document_reader

    def read_signatures(self) -> None:
        origin_part = self.__package.get_part_by_relationship_type(
            None, opcrelationshiptype.DigitalSignatureOrigin
        )

        # there is no signature data.
        if origin_part is None:
            return

        for rel in origin_part.rels:
            signature_part_name = origin_part.get_related_part_name(rel)

            signature_part = self.__package.fetch_part_by_name(signature_part_name)
            XmlDsigReader.read(
                signature_part.stream,
                OpcReferenceResolver(self.__package),
                self.__doc.digital_signatures,
                self.__load_options.warning_callback,
            )

    @property
    def rel_types(self) -> DocxRelationshipTypes:
        if self.__rel_types is None:
            self.__rel_types = DocxRelationshipTypes(self.__doc.compliance_info.is_iso_strict)
        return self.__rel_types