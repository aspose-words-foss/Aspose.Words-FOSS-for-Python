from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.io import streamutil
    from aspose.foundation.opcpackaging import opccontenttype
    from aspose.foundation.opcpackaging import opcrelationshiptype
    from aspose.foundation.opcpackaging.opcpackage import OpcPackage
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.model.digitalsignatures.digitalsignature import DigitalSignature
    from aspose.words_foss.rw.officecrypto.opcreferenceresolver import OpcReferenceResolver
    from aspose.words_foss.rw.officecrypto.reference import Reference
    from aspose.words_foss.rw.officecrypto.referencecollection import ReferenceCollection
else:
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    opccontenttype = _lazy_import(globals(), 'opccontenttype', 'aspose.foundation.opcpackaging', 'opccontenttype')
    opcrelationshiptype = _lazy_import(globals(), 'opcrelationshiptype', 'aspose.foundation.opcpackaging', 'opcrelationshiptype')
    OpcReferenceResolver = _lazy_import(globals(), 'OpcReferenceResolver', 'aspose.words_foss.rw.officecrypto.opcreferenceresolver', 'OpcReferenceResolver')
    Reference = _lazy_import(globals(), 'Reference', 'aspose.words_foss.rw.officecrypto.reference', 'Reference')
    ReferenceCollection = _lazy_import(globals(), 'ReferenceCollection', 'aspose.words_foss.rw.officecrypto.referencecollection', 'ReferenceCollection')


class OpcSignatureWriterBase(ABC):

    def __init__(self, package: OpcPackage, xmlKeyInfo: bool) -> None:
        self.__package: OpcPackage = package
        self.__xml_key_info: bool = xmlKeyInfo

    @abstractmethod
    def add_relationship_reference(self, package: OpcPackage, part: OpcPackagePart, refs: ReferenceCollection) -> None:
        raise NotImplementedError

    @staticmethod
    def fetch_signature_origin_part(package: OpcPackage, name: str, type: str) -> OpcPackagePart:
        origin_part = package.get_part_by_relationship_type(None, type)

        if origin_part is None:
            origin_part = package.create_child_part(None, name, opccontenttype.DigitalSignatureOrigin, type)

        return origin_part

    @abstractmethod
    def get_certificate_part_name(self, package: OpcPackage) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_signature_origin_part_name(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_signature_part_name(self, package: OpcPackage) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_signature_stream(self, refs: ReferenceCollection, signature: DigitalSignature) -> MemoryStream:
        raise NotImplementedError

    @abstractmethod
    def is_excluded_part(self, part: OpcPackagePart) -> bool:
        raise NotImplementedError

    def write(self, signature: DigitalSignature) -> None:
        # Collect References.
        refs = ReferenceCollection(OpcReferenceResolver(self.__package))

        # Add root relationships.
        self.add_relationship_reference(self.__package, None, refs)

        # Add parts which are not excluded and their relationships.
        for part in self.__package.parts:
            if self.is_excluded_part(part) or (part.content_type == opccontenttype.Relationships):
                continue

            # Add reference to part relationships.
            if part.rels.count > 0:
                self.add_relationship_reference(self.__package, part, refs)

            refs.add(Reference(part.name, part.content_type))

        signature_origin_part_name = self.get_signature_origin_part_name()
        signature_origin_part = self.fetch_signature_origin_part(
            self.__package, signature_origin_part_name, opcrelationshiptype.DigitalSignatureOrigin)

        signature_part_name = self.get_signature_part_name(self.__package)

        # Append signature to package.
        signature_part = self.__package.create_child_part(
            signature_origin_part,
            signature_part_name,
            opccontenttype.DigitalSignature,
            opcrelationshiptype.DigitalSignature)

        # Get signature stream.
        signature_stream = self.get_signature_stream(refs, signature)
        signature_stream.position = 0
        streamutil.copy_stream(signature_stream, signature_part.stream)

        if not self.__xml_key_info:
            certificate_part_name = self.get_certificate_part_name(self.__package)

            certificate_part = self.__package.create_child_part(
                signature_part,
                certificate_part_name,
                opccontenttype.DigitalSignatureCertificate,
                opcrelationshiptype.DigitalSignatureCertificate)

            exported_cert = cryptoutilpal.get_encoded_data(signature.certificate_holder_internal)
            streams.write(certificate_part.stream, exported_cert, 0, len(exported_cert))

        self.__package.update_relationships_and_content_types()