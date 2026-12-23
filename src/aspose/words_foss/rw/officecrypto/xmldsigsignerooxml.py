from __future__ import annotations
import base64

from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.rw.officecrypto.xmldsigsignermsformatbase import XmlDsigSignerMsFormatBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.crypto import hashutil
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import UTF8Encoding
    from aspose.words_foss.model.digitalsignatures.digitalsignature import DigitalSignature
    from aspose.words_foss.rw.officecrypto.referencecollection import ReferenceCollection
    from aspose.words_foss.model.digitalsignatures.xmldsiglevel import XmlDsigLevel
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    AnyXmlBuilder = _lazy_import(globals(), 'AnyXmlBuilder', 'aspose.foundation.xml.anyxmlbuilder', 'AnyXmlBuilder')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    UTF8Encoding = _lazy_import(globals(), 'UTF8Encoding', 'dotnet.encoding', 'UTF8Encoding')
    DigitalSignature = _lazy_import(globals(), 'DigitalSignature', 'aspose.words_foss.model.digitalsignatures.digitalsignature', 'DigitalSignature')
    XmlDsigLevel = _lazy_import(globals(), 'XmlDsigLevel', 'aspose.words_foss.model.digitalsignatures.xmldsiglevel', 'XmlDsigLevel')


def _guid_text(value) -> str:
    # A Guid held as text: braces dropped, upper case.
    return "" if value is None else str(value).strip().strip("{}").upper()


def _is_empty_guid(value) -> bool:
    # Guid.Empty: every digit is zero.
    return _guid_text(value).replace("-", "").strip("0") == ""


def _guid_braced_upper(value) -> str:
    # Guid.ToString("B").ToUpper()
    return "{" + _guid_text(value) + "}"


def _to_base64(data) -> str:
    # Convert.ToBase64String
    return base64.b64encode(bytes(data)).decode("ascii")


class XmlDsigSignerOoxml(XmlDsigSignerMsFormatBase):

    def get_objects(self, refs: ReferenceCollection, signature: DigitalSignature) -> list[MemoryStream]:
        objects_count = DigitalSignature.get_objects_count(signature.xml_dsig_level)
        objects = [None] * objects_count
        objects[0] = XmlDsigSignerOoxml.get_package_object(refs, signature)
        objects[1] = XmlDsigSignerOoxml.get_office_object(signature)

        if signature.xml_dsig_level >= XmlDsigLevel.XAdEsEpes:
            objects[2] = XmlDsigSignerOoxml.get_signed_properties(signature)

        return objects

    @staticmethod
    def get_office_object(signature: DigitalSignature) -> MemoryStream:
        builder = AnyXmlBuilder(MemoryStream(), UTF8Encoding(False), False)

        builder.start_element("Object")
        builder.write_attribute_string("Id", "idOfficeObject")

        builder.start_element("SignatureProperties")
        builder.start_element("SignatureProperty")
        builder.write_attribute_string("Id", "idOfficeV1Details")
        builder.write_attribute_string("Target", "#idPackageSignature")

        builder.start_element("SignatureInfoV1")
        builder.write_attribute_string(
            "xmlns",
            DocxNamespaces.get_namespace(DocxNamespace.MicrosoftDigitalSignature, False))

        # See MS-OI29500, 3.7.2.5 ST_SignatureType (Signature Type)
        # https://msdn.microsoft.com/en-us/library/ff531759(v=office.12).aspx
        is_visible_signature_line = not _is_empty_guid(signature.setup_id)
        if is_visible_signature_line:
            builder.write_element("SetupID", _guid_braced_upper(signature.setup_id))
        else:
            builder.write_empty_element("SetupID")

        builder.write_empty_element("SignatureText")

        if is_visible_signature_line and arrayutil.has_data(signature.image_bytes):
            builder.write_element("SignatureImage", _to_base64(signature.image_bytes))
        else:
            builder.write_empty_element("SignatureImage")

        builder.write_element("SignatureComments", signature.comments)
        builder.write_element("WindowsVersion", "6.1")
        builder.write_element("OfficeVersion", "12.0")
        builder.write_element("ApplicationVersion", "12.0")
        builder.write_element("Monitors", "1")
        builder.write_element("HorizontalResolution", "1920")
        builder.write_element("VerticalResolution", "1200")
        builder.write_element("ColorDepth", "32")

        provider_id = (
            "{00000000-0000-0000-0000-000000000000}"
            if _is_empty_guid(signature.provider_id)
            else _guid_braced_upper(signature.provider_id))
        builder.write_element("SignatureProviderId", provider_id)

        builder.write_empty_element("SignatureProviderUrl")
        builder.write_element("SignatureProviderDetails", "9")

        manifest_hash_algorithm = (
            "http://www.w3.org/2000/09/xmldsig#sha1"
            if signature.xml_dsig_level == XmlDsigLevel.XmlDSig
            else "")
        builder.write_element("ManifestHashAlgorithm", manifest_hash_algorithm)
        builder.write_element("SignatureType", "2" if is_visible_signature_line else "1")

        builder.end_element("SignatureInfoV1")
        builder.end_element("SignatureProperty")
        builder.end_element("SignatureProperties")
        builder.end_element("Object")

        builder.flush()
        return builder.base_stream

    @staticmethod
    def get_package_object(refs: ReferenceCollection, signature: DigitalSignature) -> MemoryStream:
        builder = AnyXmlBuilder(MemoryStream(), UTF8Encoding(False), False)

        builder.start_element("Object")
        builder.write_attribute_string("Id", "idPackageObject")
        # Word writes the mdssi namespace into the SignatureTime element; the
        # namespace is written to the PackageObject node as the digest needs it.
        builder.write_attribute_string(
            "xmlns:mdssi",
            DocxNamespaces.get_namespace(DocxNamespace.DigitalSignature, False))

        builder.start_element("Manifest")
        digest_algorithm = cryptoutilpal.get_digest_algorithm_by_private_key(
            signature.certificate_holder_internal)
        for r in refs:
            r.write(builder, digest_algorithm)
        builder.end_element("Manifest")

        builder.start_element("SignatureProperties")
        builder.start_element("SignatureProperty")
        builder.write_attribute_string("Id", "idSignatureTime")
        builder.write_attribute_string("Target", "#idPackageSignature")

        builder.start_element("mdssi:SignatureTime")
        builder.write_element("mdssi:Format", "YYYY-MM-DDThh:mm:ssTZD")
        builder.write_element("mdssi:Value", formatterpal.date_time_to_xml_utc(signature.sign_time))
        builder.end_element("mdssi:SignatureTime")

        builder.end_element("SignatureProperty")
        builder.end_element("SignatureProperties")

        builder.end_element("Object")

        builder.flush()
        return builder.base_stream

    def get_signature(self, refs: ReferenceCollection, signature: DigitalSignature) -> MemoryStream:
        return self.get_signature_core(refs, signature, True)

    @staticmethod
    def get_signed_properties(signature: DigitalSignature) -> MemoryStream:
        builder = AnyXmlBuilder(MemoryStream(), UTF8Encoding(False), False)

        builder.start_element("Object")

        builder.start_element("xd:QualifyingProperties")
        builder.write_attribute_string("xmlns:xd", "http://uri.etsi.org/01903/v1.3.2#")
        builder.write_attribute_string("Target", "#idPackageSignature")

        builder.start_element("xd:SignedProperties")
        builder.write_attribute_string("Id", "idSignedProperties")

        builder.start_element("xd:SignedSignatureProperties")
        builder.write_element("xd:SigningTime", formatterpal.date_time_to_xml_utc(signature.sign_time))

        builder.start_element("xd:SigningCertificate")
        builder.start_element("xd:Cert")

        builder.start_element("xd:CertDigest")
        builder.start_element("DigestMethod")
        builder.write_attribute_string("Algorithm", "http://www.w3.org/2001/04/xmlenc#sha256")
        builder.end_element("DigestMethod")

        digest_algorithm = cryptoutilpal.get_digest_algorithm_by_private_key(
            signature.certificate_holder_internal)
        cert_hash = hashutil.compute_hash(
            cryptoutilpal.create_hash_algorithm(digest_algorithm),
            cryptoutilpal.get_encoded_data(signature.certificate_holder_internal))
        builder.write_element("DigestValue", _to_base64(cert_hash))
        builder.end_element("xd:CertDigest")

        builder.start_element("xd:IssuerSerial")
        builder.write_element(
            "X509IssuerName",
            cryptoutilpal.get_issuer(signature.certificate_holder_internal))
        builder.write_element(
            "X509SerialNumber",
            cryptoutilpal.get_serial_number(signature.certificate_holder_internal))
        builder.end_element("xd:IssuerSerial")

        builder.end_element("xd:Cert")
        builder.end_element("xd:SigningCertificate")

        builder.start_element("xd:SignaturePolicyIdentifier")
        builder.write_empty_element("xd:SignaturePolicyImplied ")
        builder.end_element("xd:SignaturePolicyIdentifier")

        builder.end_element("xd:SignedSignatureProperties")

        builder.end_element("xd:SignedProperties")
        builder.end_element("xd:QualifyingProperties")
        builder.end_element("Object")

        builder.flush()
        return builder.base_stream