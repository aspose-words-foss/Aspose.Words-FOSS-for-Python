from __future__ import annotations
import base64
from abc import ABC

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.crypto import hashutil
    from aspose.foundation.crypto.cryptoalgorithm import CryptoAlgorithm
    from aspose.foundation.crypto.digestalgorithm import DigestAlgorithm
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.words_foss.rw.officecrypto.c14transform import C14Transform
    from aspose.words_foss.model.digitalsignatures.digitalsignature import DigitalSignature
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import UTF8Encoding
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.officecrypto.referencecollection import ReferenceCollection
    from aspose.words_foss.rw.officecrypto import officecryptonames
else:
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    CryptoAlgorithm = _lazy_import(globals(), 'CryptoAlgorithm', 'aspose.foundation.crypto.cryptoalgorithm', 'CryptoAlgorithm')
    DigestAlgorithm = _lazy_import(globals(), 'DigestAlgorithm', 'aspose.foundation.crypto.digestalgorithm', 'DigestAlgorithm')
    AnyXmlBuilder = _lazy_import(globals(), 'AnyXmlBuilder', 'aspose.foundation.xml.anyxmlbuilder', 'AnyXmlBuilder')
    C14Transform = _lazy_import(globals(), 'C14Transform', 'aspose.words_foss.rw.officecrypto.c14transform', 'C14Transform')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    UTF8Encoding = _lazy_import(globals(), 'UTF8Encoding', 'dotnet.encoding', 'UTF8Encoding')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    officecryptonames = _lazy_import(globals(), 'officecryptonames', 'aspose.words_foss.rw.officecrypto', 'officecryptonames')


class XmlDsigSignerBase(ABC):
    @staticmethod
    def compute_base_64(stream: MemoryStream, digestAlgorithm: DigestAlgorithm) -> str:
        hash_value = hashutil.compute_hash(
            cryptoutilpal.create_hash_algorithm(digestAlgorithm),
            stream.to_array(),
        )
        return base64.b64encode(bytes(hash_value)).decode("ascii")

    @staticmethod
    def compute_signature_value(signedInfo: MemoryStream, signature: DigitalSignature) -> str:
        digest_algorithm = cryptoutilpal.get_digest_algorithm_by_private_key(
            signature.certificate_holder_internal
        )

        c14_transform = C14Transform()
        c14_transform.propagate_namespace(officecryptonames.DsigReferenceUri)
        signed_info_bytes = c14_transform.apply(signedInfo).to_array()
        signature_bytes = cryptoutilpal.generate_signature(
            signature.certificate_holder_internal,
            signed_info_bytes,
            digest_algorithm,
        )

        return base64.b64encode(bytes(signature_bytes)).decode("ascii")

    @staticmethod
    def get_algorithm_uri(algorithm: CryptoAlgorithm, digestAlgorithm: DigestAlgorithm) -> str:
        if algorithm == CryptoAlgorithm.RSA:
            return XmlDsigSignerBase.get_rsa_uri(digestAlgorithm)
        if algorithm == CryptoAlgorithm.DSA:
            return "http://www.w3.org/2000/09/xmldsig#dsa-sha1"
        if algorithm == CryptoAlgorithm.ECDSA:
            return "http://www.w3.org/2001/04/xmldsig-more#ecdsa-sha256"
        raise InvalidOperationException("Unexpected CryptoAlgorithm value.")

    def get_objects(self, refs: ReferenceCollection, signature: DigitalSignature) -> list[MemoryStream]:
        raise NotImplementedError

    @staticmethod
    def get_rsa_uri(digestAlgorithm: DigestAlgorithm) -> str:
        if digestAlgorithm == DigestAlgorithm.Sha256:
            return "http://www.w3.org/2001/04/xmldsig-more#rsa-sha256"
        if digestAlgorithm == DigestAlgorithm.Sha384:
            return "http://www.w3.org/2001/04/xmldsig-more#rsa-sha384"
        if digestAlgorithm == DigestAlgorithm.Sha512:
            return "http://www.w3.org/2001/04/xmldsig-more#rsa-sha512"
        return "http://www.w3.org/2000/09/xmldsig#rsa-sha1"

    def get_signature(self, refs: ReferenceCollection, signature: DigitalSignature) -> MemoryStream:
        raise NotImplementedError

    def get_signature_core(
        self,
        refs: ReferenceCollection,
        signature: DigitalSignature,
        xmlKeyInfo: bool,
    ) -> MemoryStream:
        # Get Object nodes that will be signed.
        objects = self.get_objects(refs, signature)

        crypto_algorithm = cryptoutilpal.get_crypto_algorithm_by_private_key(
            signature.certificate_holder_internal
        )
        digest_algorithm = cryptoutilpal.get_digest_algorithm_by_private_key(
            signature.certificate_holder_internal
        )

        # Get SignedInfo node with signatures for Object nodes.
        signed_info = self.get_signed_info(objects, refs, crypto_algorithm, digest_algorithm)

        # Make initial XML file that will be signed.
        builder = AnyXmlBuilder(MemoryStream(), UTF8Encoding(False), False)

        # Start document to write XML declaration.
        builder.start_document("Signature")
        builder.write_attribute_string("xmlns", officecryptonames.DsigReferenceUri)
        builder.write_attribute_string("Id", self.get_signature_id())

        self.write_signed_info(builder, signed_info)
        self.write_signature_value(builder, signed_info, signature)
        if xmlKeyInfo:
            self.write_key_info(builder, signature)
        self.write_objects(builder, objects)

        builder.full_end_element("Signature")

        builder.flush()
        return builder.base_stream

    def get_signature_id(self) -> str:
        raise NotImplementedError

    def get_signed_info(
        self,
        objects: list[MemoryStream],
        refs: ReferenceCollection,
        cryptoAlgorithm: CryptoAlgorithm,
        digestAlgorithm: DigestAlgorithm,
    ) -> MemoryStream:
        builder = AnyXmlBuilder(MemoryStream(), UTF8Encoding(False), False)

        builder.start_element("SignedInfo")

        builder.start_element("CanonicalizationMethod")
        builder.write_attribute_string("Algorithm", C14Transform.Algorithm)
        builder.end_element()

        builder.start_element("SignatureMethod")
        builder.write_attribute_string(
            "Algorithm",
            XmlDsigSignerBase.get_algorithm_uri(cryptoAlgorithm, digestAlgorithm),
        )
        builder.end_element()

        self.write_references(builder, objects, refs, digestAlgorithm)

        builder.end_element("SignedInfo")

        builder.flush()
        return builder.base_stream

    @staticmethod
    def write_c_14_transform_elements(builder: AnyXmlBuilder) -> None:
        builder.start_element("Transforms")

        c14_transform = C14Transform()
        c14_transform.write(builder)

        builder.end_element("Transforms")

    def write_key_info(self, builder: AnyXmlBuilder, signature: DigitalSignature) -> None:
        raise NotImplementedError

    def write_objects(self, builder: AnyXmlBuilder, objects: list[MemoryStream]) -> None:
        raise NotImplementedError

    def write_references(
        self,
        builder: AnyXmlBuilder,
        objects: list[MemoryStream],
        refs: ReferenceCollection,
        digestAlgorithm: DigestAlgorithm,
    ) -> None:
        raise NotImplementedError

    @staticmethod
    def write_signature_value(
        builder: AnyXmlBuilder,
        signedInfo: MemoryStream,
        signature: DigitalSignature,
    ) -> None:
        builder.start_element("SignatureValue")
        builder.write_raw(XmlDsigSignerBase.compute_signature_value(signedInfo, signature))
        builder.end_element()

    @staticmethod
    def write_signed_info(builder: AnyXmlBuilder, signedInfo: MemoryStream) -> None:
        signedInfo.position = 0
        builder.write_raw(signedInfo, False)