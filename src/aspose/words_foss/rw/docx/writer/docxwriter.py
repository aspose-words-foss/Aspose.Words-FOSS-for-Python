from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation.base import debug
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.idocumentwriter import IDocumentWriter
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.properties import propertyname
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.byteshashtoobjdictionary import BytesHashToObjDictionary
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.foundation.common.zip64option import Zip64Option
    from aspose.foundation.common.zipcompressionlevel import ZipCompressionLevel
    from aspose.foundation.crypto import hashutil
    from aspose.foundation.io.tempfiler import TempFiler
    from aspose.foundation.opcpackaging import opccontenttypeswriter
    from aspose.foundation.opcpackaging import opccorepropertieswriter
    from aspose.foundation.opcpackaging import opcrelswriter
    from aspose.foundation.opcpackaging.opcflatpackage import OpcFlatPackage
    from aspose.foundation.opcpackaging.opcpackage import OpcPackage
    from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.model.saving.compressionlevel import CompressionLevel
    from aspose.words_foss.model.markup.custompart import CustomPart
    from aspose.words_foss.rw.officecrypto.dataspaces import DataSpaces
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.model.nrx.docxrelationshiptypes import DocxRelationshipTypes
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
    from aspose.words_foss.rw.docx.writer.opcpartscomparer import OpcPartsComparer
    from aspose.words_foss.rw.officecrypto.opcsignaturewriterdocx import OpcSignatureWriterDocx
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.saving.saveoutputparameters import SaveOutputParameters
    from aspose.words_foss.model.saving.zip64mode import Zip64Mode
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    propertyname = _lazy_import(globals(), 'propertyname', 'aspose.words_foss.model.properties', 'propertyname')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BytesHashToObjDictionary = _lazy_import(globals(), 'BytesHashToObjDictionary', 'aspose.foundation.collections.auto.byteshashtoobjdictionary', 'BytesHashToObjDictionary')
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    Zip64Option = _lazy_import(globals(), 'Zip64Option', 'aspose.foundation.common.zip64option', 'Zip64Option')
    ZipCompressionLevel = _lazy_import(globals(), 'ZipCompressionLevel', 'aspose.foundation.common.zipcompressionlevel', 'ZipCompressionLevel')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    TempFiler = _lazy_import(globals(), 'TempFiler', 'aspose.foundation.io.tempfiler', 'TempFiler')
    opccontenttypeswriter = _lazy_import(globals(), 'opccontenttypeswriter', 'aspose.foundation.opcpackaging', 'opccontenttypeswriter')
    opccorepropertieswriter = _lazy_import(globals(), 'opccorepropertieswriter', 'aspose.foundation.opcpackaging', 'opccorepropertieswriter')
    opcrelswriter = _lazy_import(globals(), 'opcrelswriter', 'aspose.foundation.opcpackaging', 'opcrelswriter')
    OpcFlatPackage = _lazy_import(globals(), 'OpcFlatPackage', 'aspose.foundation.opcpackaging.opcflatpackage', 'OpcFlatPackage')
    OpcPackage = _lazy_import(globals(), 'OpcPackage', 'aspose.foundation.opcpackaging.opcpackage', 'OpcPackage')
    OpcPackageBase = _lazy_import(globals(), 'OpcPackageBase', 'aspose.foundation.opcpackaging.opcpackagebase', 'OpcPackageBase')
    CompressionLevel = _lazy_import(globals(), 'CompressionLevel', 'aspose.words_foss.model.saving.compressionlevel', 'CompressionLevel')
    DataSpaces = _lazy_import(globals(), 'DataSpaces', 'aspose.words_foss.rw.officecrypto.dataspaces', 'DataSpaces')
    DocxBuilder = _lazy_import(globals(), 'DocxBuilder', 'aspose.words_foss.rw.nrx.writer.docxbuilder', 'DocxBuilder')
    DocxRelationshipTypes = _lazy_import(globals(), 'DocxRelationshipTypes', 'aspose.words_foss.model.nrx.docxrelationshiptypes', 'DocxRelationshipTypes')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    OoxmlSaveOptions = _lazy_import(globals(), 'OoxmlSaveOptions', 'aspose.words_foss.model.saving.ooxmlsaveoptions', 'OoxmlSaveOptions')
    OpcPartsComparer = _lazy_import(globals(), 'OpcPartsComparer', 'aspose.words_foss.rw.docx.writer.opcpartscomparer', 'OpcPartsComparer')
    OpcSignatureWriterDocx = _lazy_import(globals(), 'OpcSignatureWriterDocx', 'aspose.words_foss.rw.officecrypto.opcsignaturewriterdocx', 'OpcSignatureWriterDocx')
    SaveOutputParameters = _lazy_import(globals(), 'SaveOutputParameters', 'aspose.words_foss.model.saving.saveoutputparameters', 'SaveOutputParameters')
    Zip64Mode = _lazy_import(globals(), 'Zip64Mode', 'aspose.words_foss.model.saving.zip64mode', 'Zip64Mode')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.writer.docxdocumentwriter import DocxDocumentWriter


class DocxWriter(IDocumentWriter):
    __root_name: str = "/"

    def __init__(self) -> None:
        self.__image_bytes_table: BytesHashToObjDictionary[str] = BytesHashToObjDictionary()
        self.__embedded_part_numbers: StringToIntDictionary = StringToIntDictionary()
        self.__temp_filer: TempFiler | None = None
        self.__rel_types: DocxRelationshipTypes | None = None
        self.__docx_namespaces: DocxNamespaces | None = None
        self.__save_info: SaveInfo | None = None
        self.__package: OpcPackageBase = OpcPackage()

    def add_image_bytes(self, imageBytes: list[int], imagePartName: str) -> None:
        # A byte array cannot be a key, so the key is the SHA-512 hash of its contents.
        self.__image_bytes_table.add(hashutil.get_sha_512_hash(imageBytes), imagePartName)

    @staticmethod
    def add_inner_relation_explicitly(pPart: OpcPackagePart, cPart: CustomPart) -> None:
        if pPart is None or cPart.is_external:
            return

        key_name = OpcPackageBase.make_relative(pPart.name, cPart.name)
        pPart.rels.add(cPart.original_id, cPart.relationship_type, key_name, cPart.is_external)

    def check_can_save_macros(self) -> None:
        if not self.save_info.Document.has_macros:
            return

        save_format = self.save_info.save_format
        if save_format in (SaveFormat.Docx, SaveFormat.Dotx, SaveFormat.FlatOpc):
            raise InvalidOperationException(
                "This document contains macros (VBA project) and you are "
                "attempting to save it in a Macro-Free format. "
                "Such document will be invalid if created. "
                "You need to either save it in a Macro-Enabled format (.DOCM or .DOTM) or "
                "remove macros before saving using the Document.RemoveMacros method.")
        if save_format in (SaveFormat.Docm, SaveFormat.Dotm,
                           SaveFormat.FlatOpcMacroEnabled, SaveFormat.FlatOpcTemplateMacroEnabled):
            # Do nothing, all ok.
            return
        raise InvalidOperationException("Unexpected save format.")

    @property
    def compliance(self) -> OoxmlComplianceCore:
        return OoxmlComplianceInfo.get_compliance(self.document.compliance_info, self.save_options)

    def create_part_and_builder(self, partName: str, contentType: str, relType: str) -> DocxBuilder:
        part = self.package.create_child_part(None, partName, contentType, relType)
        return DocxBuilder(part, self.is_pretty_format, self.compliance,
                           MsWordVersionCore.Unspecified, self.warning_callback)

    @property
    def document(self) -> Document:
        return self.save_info.Document

    @property
    def docx_namespaces(self) -> DocxNamespaces:
        if self.__docx_namespaces is None:
            self.__docx_namespaces = DocxNamespaces(self.compliance == OoxmlComplianceCore.IsoStrict)
        return self.__docx_namespaces

    @staticmethod
    def get_corresponding_compression_level(compressionLevel: CompressionLevel) -> ZipCompressionLevel:
        if compressionLevel == CompressionLevel.SuperFast:
            return ZipCompressionLevel.Level1
        if compressionLevel == CompressionLevel.Fast:
            return ZipCompressionLevel.Level3
        if compressionLevel == CompressionLevel.Normal:
            return ZipCompressionLevel.Level5
        if compressionLevel == CompressionLevel.Maximum:
            return ZipCompressionLevel.Level9
        raise ArgumentOutOfRangeException()

    @staticmethod
    def get_corresponding_zip_64_option(zip64: Zip64Mode) -> Zip64Option:
        if zip64 == Zip64Mode.Never:
            return Zip64Option.Never
        if zip64 == Zip64Mode.IfNecessary:
            return Zip64Option.AsNecessary
        if zip64 == Zip64Mode.Always:
            return Zip64Option.Always
        raise ArgumentOutOfRangeException()

    def get_document_content_type(self) -> str:
        save_format = self.save_info.save_format
        if save_format in (SaveFormat.Docx, SaveFormat.FlatOpc):
            return docxcontenttype.Docx
        if save_format in (SaveFormat.Docm, SaveFormat.FlatOpcMacroEnabled):
            return docxcontenttype.Docm
        if save_format in (SaveFormat.Dotx, SaveFormat.FlatOpcTemplate):
            return docxcontenttype.Dotx
        if save_format in (SaveFormat.Dotm, SaveFormat.FlatOpcTemplateMacroEnabled):
            return docxcontenttype.Dotm
        raise InvalidOperationException("Unexpected save format.")

    def get_image_part_name(self, imageBytes: list[int]) -> str:
        # A byte array cannot be a key, so the key is the SHA-512 hash of its contents.
        return self.__image_bytes_table[hashutil.get_sha_512_hash(imageBytes)]

    def get_next_embedded_part_number(self, relType: str) -> int:
        i = self.__embedded_part_numbers[relType]
        if StringToIntDictionary.is_null_substitute(i):
            i = 0

        i += 1
        self.__embedded_part_numbers[relType] = i
        return i

    @staticmethod
    def is_digital_signature_supported(saveFormat: SaveFormat) -> bool:
        return saveFormat in (SaveFormat.Docx, SaveFormat.Dotx, SaveFormat.Docm, SaveFormat.Dotm)

    @property
    def is_pretty_format(self) -> bool:
        return self.save_options.pretty_format

    @staticmethod
    def is_write_content_types(saveFormat: SaveFormat) -> bool:
        # For FlatOpc we do not need to write ContentTypes XML because content type is written as an attribute of each part.
        return saveFormat in (SaveFormat.Docx, SaveFormat.Docm, SaveFormat.Dotx, SaveFormat.Dotm)

    @property
    def package(self) -> OpcPackageBase:
        return self.__package

    @package.setter
    def package(self, value: OpcPackageBase) -> None:
        self.__package = value

    @property
    def rel_types(self) -> DocxRelationshipTypes:
        if self.__rel_types is None:
            self.__rel_types = DocxRelationshipTypes(self.compliance == OoxmlComplianceCore.IsoStrict)
        return self.__rel_types

    @property
    def save_info(self) -> SaveInfo:
        return self.__save_info

    @save_info.setter
    def save_info(self, value: SaveInfo) -> None:
        self.__save_info = value

    @property
    def save_options(self) -> OoxmlSaveOptions:
        return self.save_info.SaveOptions

    def save_to_stream(self, saveInfo: SaveInfo) -> SaveOutputParameters:
        from aspose.words_foss.rw.docx.writer import docxcustompropertieswriter
        from aspose.words_foss.rw.docx.writer import docxextentedpropertieswriter
        from aspose.words_foss.rw.docx.writer import docxtaskpaneaddinswriter

        self.save_info = saveInfo

        self.check_can_save_macros()

        save_format = saveInfo.save_format
        if save_format in (SaveFormat.FlatOpc, SaveFormat.FlatOpcTemplate,
                           SaveFormat.FlatOpcMacroEnabled, SaveFormat.FlatOpcTemplateMacroEnabled):
            self.package = OpcFlatPackage()
        elif save_format in (SaveFormat.Docx, SaveFormat.Docm, SaveFormat.Dotx, SaveFormat.Dotm):
            # WORDSNET-19478 Use a specific comparator.
            save_options = saveInfo.SaveOptions
            self.package = OpcPackage(
                OpcPartsComparer(),
                DocxWriter.get_corresponding_compression_level(save_options.compression_level),
                DocxWriter.get_corresponding_zip_64_option(save_options.zip_64_mode))
        else:
            raise InvalidOperationException("Unexpected SaveFormat value " + save_format.name + ".")

        self.__temp_filer = TempFiler(saveInfo.SaveOptions.temp_folder)

        doc_writer = self.write_document()
        docxtaskpaneaddinswriter.write(doc_writer)
        docxextentedpropertieswriter.write(self)
        self.write_core_properties()
        docxcustompropertieswriter.write(self)

        non_custom_part_names: list[str] = []
        for part in self.package.parts:
            non_custom_part_names.append(part.name)
        self.write_package_custom_parts("/", non_custom_part_names)

        opcrelswriter.write(self.package, self.is_pretty_format)

        if DocxWriter.is_write_content_types(saveInfo.save_format):
            opccontenttypeswriter.write(self.package, self.is_pretty_format)

        so = saveInfo.SaveOptions if isinstance(saveInfo.SaveOptions, OoxmlSaveOptions) else None

        # WORDSNET-25896 Implemented SaveOptions.DigitalSignatureDetails option.
        if (so is not None and so.digital_signature_details is not None
                and DocxWriter.is_digital_signature_supported(saveInfo.save_format)):
            signature = so.digital_signature_details.get_digital_signature()
            if signature is not None:
                signature_writer = OpcSignatureWriterDocx(self.package)
                signature_writer.write(signature)

        if so is not None and stringutil.has_chars(so.password):
            # Write encrypted.
            temp_stream = MemoryStream()
            self.package.save(temp_stream)

            fs = DataSpaces.encrypt(temp_stream, so.password)
            fs.save(saveInfo.Stream)
        else:
            # Write normal.
            self.package.save(saveInfo.Stream)

        self.__temp_filer.cleanup()

        return SaveOutputParameters(self.get_document_content_type())

    @property
    def warning_callback(self) -> IWarningCallback:
        return self.save_info.Document.warning_callback

    def write_core_properties(self) -> None:
        builder = self.create_part_and_builder("/docProps/core.xml",
                                               docxcontenttype.CoreProperties,
                                               self.rel_types.core_properties)
        props = self.document.built_in_document_properties
        opccorepropertieswriter.write(
            builder,
            props.title,
            props.subject,
            props.author,
            props.keywords,
            props.comments,
            props.last_saved_by,
            str(props.revision_number),
            props.last_printed,
            props.created_time,
            props.last_saved_time,
            props.category,
            props.content_status,
            str(props[propertyname.Language].value),
            str(props[propertyname.DocVersion].value))

    def write_document(self) -> "DocxDocumentWriter":
        from aspose.words_foss.rw.docx.writer.docxdocumentwriter import DocxDocumentWriter

        self.save_info.make_z_index_docx_style()

        doc_writer = DocxDocumentWriter(self, self.__temp_filer)
        doc_writer.write()

        return doc_writer

    def write_package_custom_parts(self, parentName: str, nonCustomPartNames: list[str]) -> None:
        for c_part in self.document.package_custom_parts:
            if c_part.parent_part_name != parentName:
                continue

            # WORDSNET-5682 Adds +1 to custom part name if it already exists, mimics MSWord behavior.
            # WORDSNET-22604 We need to check for matches only with non-custom parts.
            if c_part.name in nonCustomPartNames:
                index = c_part.name.rfind(".")
                if index < 0:
                    raise ArgumentOutOfRangeException("startIndex")
                c_part.name = c_part.name[:index] + "1" + c_part.name[index:]

            if c_part.is_external:
                self.package.rels.add(c_part.relationship_type, c_part.name, True)
            else:
                p_name = c_part.parent_part_name
                p_part = None if p_name == self.__root_name else self.package.fetch_part_by_name(p_name)

                # For nested custom parts apply preserved relation identifiers.
                DocxWriter.add_inner_relation_explicitly(p_part, c_part)

                # WORDSNET-22604 If OpcPackagePart already exists, just do nothing.
                if not self.package.parts.contains(c_part.name):
                    opc_part = self.package.create_child_part(
                        p_part,
                        c_part.name,
                        c_part.content_type,
                        c_part.relationship_type)

                    # It is necessary to use this constructor to avoid UnauthorizedAccessException
                    # while writing resources as base64.
                    opc_part.stream = MemoryStream(c_part.data, 0, len(c_part.data), True, True)

                    # WORDSNET-10389 Custom parts can has relationships with another parts recursively.
                    self.write_package_custom_parts(opc_part.name, nonCustomPartNames)