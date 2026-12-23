from __future__ import annotations
import base64
from typing import overload

from aspose.words_foss.rw.officecrypto.xmldsigsignerbase import XmlDsigSignerBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from aspose.foundation.base import stringutil
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.crypto.certificateholderinternal import CertificateHolderInternal
    from aspose.foundation.crypto.cryptoalgorithm import CryptoAlgorithm
    from aspose.foundation.crypto.digestalgorithm import DigestAlgorithm
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.rw.officecrypto.c14transform import C14Transform
    from aspose.words_foss.model.digitalsignatures.digitalsignature import DigitalSignature
    from aspose.words_foss.rw.officecrypto.referencecollection import ReferenceCollection
    from aspose.words_foss.model.digitalsignatures import digitalsignatureutil
    from aspose.words_foss.rw.officecrypto import officecryptonames
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    CryptoAlgorithm = _lazy_import(globals(), 'CryptoAlgorithm', 'aspose.foundation.crypto.cryptoalgorithm', 'CryptoAlgorithm')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    C14Transform = _lazy_import(globals(), 'C14Transform', 'aspose.words_foss.rw.officecrypto.c14transform', 'C14Transform')
    digitalsignatureutil = _lazy_import(globals(), 'digitalsignatureutil', 'aspose.words_foss.model.digitalsignatures', 'digitalsignatureutil')
    officecryptonames = _lazy_import(globals(), 'officecryptonames', 'aspose.words_foss.rw.officecrypto', 'officecryptonames')


class XmlDsigSignerMsFormatBase(XmlDsigSignerBase):
    __object_reference_uri: str = "http://www.w3.org/2000/09/xmldsig#Object"
    __signed_properties_reference_uri: str = "http://uri.etsi.org/01903#SignedProperties"

    @staticmethod
    def get_object_id(objectStream: MemoryStream) -> str:
        reader = AnyXmlReader(objectStream)

        object_id = reader.read_attribute("Id", None)
        if object_id is not None:
            return object_id

        while reader.read_child("Object"):
            object_id = reader.read_attribute("Id", None)
            if object_id is not None:
                return object_id

        return None

    def get_signature_id(self) -> str:
        return "idPackageSignature"

    @staticmethod
    def get_signed_properties(objectStream: MemoryStream) -> str:
        reader = AnyXmlReader(objectStream)

        while reader.read_child("Object"):
            if reader.local_name == "SignedProperties":
                return reader.read_outer_xml()

        return None

    @staticmethod
    def write_dsa_key_value(builder: AnyXmlBuilder, cert: CertificateHolderInternal) -> None:
        parameters = cryptoutilpal.get_dsa_parameters_from_public_key(cert)

        builder.start_element("DSAKeyValue")
        builder.write_element("P", base64.b64encode(bytes(parameters.p)).decode("ascii"))
        builder.write_element("Q", base64.b64encode(bytes(parameters.q)).decode("ascii"))
        builder.write_element("G", base64.b64encode(bytes(parameters.g)).decode("ascii"))
        builder.write_element("Y", base64.b64encode(bytes(parameters.y)).decode("ascii"))
        builder.end_element()

    def write_key_info(self, builder: AnyXmlBuilder, signature: DigitalSignature) -> None:
        builder.start_element("KeyInfo")

        XmlDsigSignerMsFormatBase.write_key_value(builder, signature.certificate_holder_internal)

        builder.start_element("X509Data")
        builder.write_element(
            "X509Certificate",
            base64.b64encode(
                bytes(cryptoutilpal.get_encoded_data(signature.certificate_holder_internal))
            ).decode("ascii"),
        )
        builder.end_element()

        builder.end_element("KeyInfo")

    @staticmethod
    def write_key_value(builder: AnyXmlBuilder, cert: CertificateHolderInternal) -> None:
        crypto_algorithm = cryptoutilpal.get_crypto_algorithm_by_public_key(cert)

        # Seems Word does not write 'KeyValue' element for ECDSA.
        if crypto_algorithm == CryptoAlgorithm.ECDSA:
            return

        builder.start_element("KeyValue")

        if crypto_algorithm == CryptoAlgorithm.DSA:
            XmlDsigSignerMsFormatBase.write_dsa_key_value(builder, cert)
        else:
            XmlDsigSignerMsFormatBase.write_rsa_key_value(builder, cert)

        builder.end_element("KeyValue")

    def write_objects(self, builder: AnyXmlBuilder, objects: list[MemoryStream]) -> None:
        for object_node in objects:
            object_node.position = 0
            builder.write_raw(object_node, False)

    @overload
    @staticmethod
    def write_reference(builder: AnyXmlBuilder, objectStream: MemoryStream, digestAlgorithm: DigestAlgorithm, /) -> None: ...
    @overload
    @staticmethod
    def write_reference(builder: AnyXmlBuilder, digest: str, uri: str, digestMethodAlgorithm: str, /) -> None: ...
    @staticmethod
    def write_reference(builder: AnyXmlBuilder, objectStream: MemoryStream | str, digestAlgorithm: DigestAlgorithm | str, digestMethodAlgorithm: str = ..., /) -> None:
        if digestMethodAlgorithm is ...:
            object_stream = objectStream
            digest_algorithm = digestAlgorithm

            object_id = XmlDsigSignerMsFormatBase.get_object_id(object_stream)
            uri = "#" + ("" if object_id is None else object_id)

            # Check if the specified object stream contains a SignedProperties XML node,
            # then we need to write a reference to this inner node only.
            signed_properties_reference = XmlDsigSignerMsFormatBase.get_signed_properties(object_stream)
            stream = (
                MemoryStream(Encoding.UTF8.get_bytes(signed_properties_reference))
                if stringutil.has_chars(signed_properties_reference)
                else object_stream
            )

            c14_transform = C14Transform()
            c14_transform.propagate_namespace(officecryptonames.DsigReferenceUri)
            digest = XmlDsigSignerBase.compute_base_64(c14_transform.apply(stream), digest_algorithm)

            algorithm = digitalsignatureutil.get_digest_method(digest_algorithm)

            XmlDsigSignerMsFormatBase.write_reference(builder, digest, uri, algorithm)
        else:
            digest = objectStream
            uri = digestAlgorithm

            builder.start_element("Reference")

            is_signed_properties = (uri == "#idSignedProperties")
            builder.write_attribute_string(
                "Type",
                XmlDsigSignerMsFormatBase.__signed_properties_reference_uri
                if is_signed_properties
                else XmlDsigSignerMsFormatBase.__object_reference_uri,
            )

            builder.write_attribute_string("URI", uri)

            if is_signed_properties:
                XmlDsigSignerBase.write_c_14_transform_elements(builder)

            builder.start_element("DigestMethod")
            builder.write_attribute_string("Algorithm", digestMethodAlgorithm)
            builder.end_element()

            builder.write_element("DigestValue", digest)

            builder.end_element("Reference")

    def write_references(self, builder: AnyXmlBuilder, objects: list[MemoryStream], refs: ReferenceCollection, digestAlgorithm: DigestAlgorithm) -> None:
        for object_node in objects:
            XmlDsigSignerMsFormatBase.write_reference(builder, object_node, digestAlgorithm)

    @staticmethod
    def write_rsa_key_value(builder: AnyXmlBuilder, cert: CertificateHolderInternal) -> None:
        rsa = cryptoutilpal.create_rsa_from_public_key(cert)

        builder.start_element("RSAKeyValue")
        builder.write_element(
            "Modulus",
            base64.b64encode(bytes(rsa.modulus.to_byte_array())).decode("ascii"),
        )
        builder.write_element(
            "Exponent",
            base64.b64encode(bytes(rsa.exponent.to_byte_array())).decode("ascii"),
        )
        builder.end_element()