from __future__ import annotations
import base64
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import StringBuilder
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.crypto import hashutil
    from aspose.foundation.crypto.digestalgorithm import DigestAlgorithm
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.rw.officecrypto.ireferenceresolver import IReferenceResolver
    from aspose.words_foss.rw.officecrypto.transformcollection import TransformCollection
    from aspose.words_foss.rw.officecrypto import xmlentities
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    TransformCollection = _lazy_import(globals(), 'TransformCollection', 'aspose.words_foss.rw.officecrypto.transformcollection', 'TransformCollection')
    xmlentities = _lazy_import(globals(), 'xmlentities', 'aspose.words_foss.rw.officecrypto', 'xmlentities')


class Reference:
    @overload
    def __init__(self, uri: str, /) -> None: ...
    @overload
    def __init__(self, uri: str, contentType: str, /) -> None: ...
    @overload
    def __init__(self, xmlReader: AnyXmlReader, /) -> None: ...
    def __init__(self, uri: str | AnyXmlReader, contentType: str = ..., /) -> None:
        self.__reference_resolver: IReferenceResolver = None
        self.__transform_collection: TransformCollection = TransformCollection()
        self.__uri: str = None
        self.__digest_value: str = None
        self.__digest_method: str = None
        self.__is_valid: bool = False
        if isinstance(uri, AnyXmlReader):
            xml_reader = uri
            self.__uri = xml_reader.read_attribute("URI", None)
            while xml_reader.read_child("Reference"):
                local_name = xml_reader.local_name
                if local_name == "DigestValue":
                    self.digest_value = xml_reader.read_string()
                elif local_name == "DigestMethod":
                    self.digest_method = xml_reader.read_attribute("Algorithm", "")
                elif local_name == "Transforms":
                    self.transform_collection.read(xml_reader)
                else:
                    xml_reader.ignore_element()
        elif contentType is ...:
            self.__uri = uri
        else:
            uri_text = "" if uri is None else uri
            content_type_text = "" if contentType is None else contentType
            self.__uri = f"{uri_text}?ContentType={content_type_text}"

    def compute_digest_value(self, digestAlgorithm: DigestAlgorithm) -> str:
        memory_stream: MemoryStream = self.__reference_resolver.resolve(self)
        data_bytes = self.transform_collection.apply(memory_stream).to_array()
        hash_bytes = hashutil.compute_hash(cryptoutilpal.create_hash_algorithm(digestAlgorithm), data_bytes)
        return base64.b64encode(bytes(hash_bytes)).decode("ascii")

    @property
    def digest_method(self) -> str:
        return self.__digest_method

    @digest_method.setter
    def digest_method(self, value: str) -> None:
        self.__digest_method = value

    @property
    def digest_value(self) -> str:
        return self.__digest_value

    @digest_value.setter
    def digest_value(self, value: str) -> None:
        self.__digest_value = value

    @staticmethod
    def entitize(uri: str) -> str:
        sb = StringBuilder()
        for ch in uri:
            if "\x01" <= ch <= "\x09":
                sb.append_format("&#{0};", chr(ord("0") + ord(ch)))
            else:
                sb.append(ch)
        return sb.to_string()

    @property
    def is_external(self) -> bool:
        return not self.__uri.startswith("#")

    @property
    def is_valid(self) -> bool:
        return self.__is_valid

    @is_valid.setter
    def is_valid(self, value: bool) -> None:
        self.__is_valid = value

    @property
    def name(self) -> str:
        return xmlentities.expand(self.__uri).split("?")[0]

    @property
    def reference_resolver(self) -> IReferenceResolver:
        return self.__reference_resolver

    @reference_resolver.setter
    def reference_resolver(self, value: IReferenceResolver) -> None:
        self.__reference_resolver = value

    def to_string(self) -> str:
        external = "External" if self.is_external else "Internal"
        valid = "Valid" if self.__is_valid else "Not valid"
        return f"Reference [{external}, {valid}, {self.name}]"

    def __str__(self) -> str:
        return self.to_string()

    @property
    def transform_collection(self) -> TransformCollection:
        return self.__transform_collection

    @property
    def uri(self) -> str:
        return self.__uri

    @uri.setter
    def uri(self, value: str) -> None:
        self.__uri = value

    def write(self, writer: AnyXmlBuilder, digestAlgorithm: DigestAlgorithm) -> None:
        from aspose.words_foss.model.digitalsignatures import digitalsignatureutil

        writer.start_element("Reference")
        writer.write_attribute_string("URI", self.entitize(self.uri))
        self.transform_collection.write(writer)
        writer.start_element("DigestMethod")
        writer.write_attribute_string("Algorithm", digitalsignatureutil.get_digest_method(digestAlgorithm))
        writer.end_element()
        writer.write_element("DigestValue", self.compute_digest_value(digestAlgorithm))
        writer.end_element("Reference")