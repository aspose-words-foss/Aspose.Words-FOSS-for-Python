from __future__ import annotations

import base64
import datetime
import re
import typing
import uuid
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.crypto import hashutil
    from aspose.foundation.crypto.certificateholderinternal import CertificateHolderInternal
    from aspose.foundation.crypto.digestalgorithm import DigestAlgorithm
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.rw.officecrypto.c14transform import C14Transform
    from aspose.words_foss.model.digitalsignatures.digitalsignature import DigitalSignature
    from aspose.words_foss.model.digitalsignatures.digitalsignaturecollection import DigitalSignatureCollection
    from aspose.words_foss.model.digitalsignatures.digitalsignaturetype import DigitalSignatureType
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.globalization import DateTimeFormatInfo
    from aspose.words_foss.rw.officecrypto.ireferenceresolver import IReferenceResolver
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.rw.officecrypto.reference import Reference
    from aspose.words_foss.rw.officecrypto.referencecollection import ReferenceCollection
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.digitalsignatures.xmldsiglevel import XmlDsigLevel
    from aspose.words_foss.rw.officecrypto import officecryptonames
    from aspose.words_foss.model.document import warningstrings
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    DigestAlgorithm = _lazy_import(globals(), 'DigestAlgorithm', 'aspose.foundation.crypto.digestalgorithm', 'DigestAlgorithm')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    C14Transform = _lazy_import(globals(), 'C14Transform', 'aspose.words_foss.rw.officecrypto.c14transform', 'C14Transform')
    DigitalSignature = _lazy_import(globals(), 'DigitalSignature', 'aspose.words_foss.model.digitalsignatures.digitalsignature', 'DigitalSignature')
    DigitalSignatureType = _lazy_import(globals(), 'DigitalSignatureType', 'aspose.words_foss.model.digitalsignatures.digitalsignaturetype', 'DigitalSignatureType')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    DateTimeFormatInfo = _lazy_import(globals(), 'DateTimeFormatInfo', 'dotnet.globalization', 'DateTimeFormatInfo')
    Reference = _lazy_import(globals(), 'Reference', 'aspose.words_foss.rw.officecrypto.reference', 'Reference')
    ReferenceCollection = _lazy_import(globals(), 'ReferenceCollection', 'aspose.words_foss.rw.officecrypto.referencecollection', 'ReferenceCollection')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    XmlDsigLevel = _lazy_import(globals(), 'XmlDsigLevel', 'aspose.words_foss.model.digitalsignatures.xmldsiglevel', 'XmlDsigLevel')
    officecryptonames = _lazy_import(globals(), 'officecryptonames', 'aspose.words_foss.rw.officecrypto', 'officecryptonames')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')


def _from_base64_string(text: str) -> list[int]:
    # Convert.FromBase64String skips white space.
    stripped = "".join(c for c in text if c not in " \t\r\n")
    return list(base64.b64decode(stripped, validate=True))


def _guid_string(text: str) -> str:
    # new Guid(text), or Guid.Empty for a blank text.
    if text is None or not stringutil.has_chars(text):
        return "00000000-0000-0000-0000-000000000000"
    return str(uuid.UUID(text))


def _exact_pattern(fmt: str, am: str, pm: str) -> tuple[re.Pattern, list[str]]:
    parts: list[str] = []
    kinds: list[str] = []
    i = 0
    while i < len(fmt):
        c = fmt[i]
        if c in "yMdHhmsfFtKz":
            j = i
            while j < len(fmt) and fmt[j] == c:
                j += 1
            count = j - i
            i = j
            if c == "y":
                body = r"\d{2}" if count == 2 else (r"\d{4}" if count == 4 else r"\d{1,4}")
            elif c in "Md":
                if count > 2:
                    raise ValueError("month and day names are not supported")
                body = r"\d{2}" if count == 2 else r"\d{1,2}"
            elif c in "Hhms":
                body = r"\d{2}" if count == 2 else r"\d{1,2}"
            elif c == "f":
                body = r"\d{%d}" % count
            elif c == "F":
                body = r"\d{0,%d}" % count
            elif c == "t":
                body = "|".join(re.escape(x) for x in (am, pm))
            elif c == "K":
                body = r"Z|[+-]\d{2}:\d{2}"
            else:
                body = (r"[+-]\d{1,2}", r"[+-]\d{2}", r"[+-]\d{2}:\d{2}")[min(count, 3) - 1]
            parts.append("(" + body + ")" + ("?" if c == "K" else ""))
            kinds.append(c)
        elif c in "'\"":
            end = fmt.find(c, i + 1)
            if end < 0:
                raise ValueError("unterminated literal in format")
            parts.append(re.escape(fmt[i + 1:end]))
            i = end + 1
        elif c == "\\":
            parts.append(re.escape(fmt[i + 1:i + 2]))
            i += 2
        elif c == "%":
            i += 1
        else:
            parts.append(re.escape(c))
            i += 1
    return re.compile("".join(parts)), kinds


def _parse_exact_utc(value: str, formats: list[str], am: str, pm: str) -> datetime.datetime:
    # DateTime.ParseExact(value, formats, InvariantCulture, AdjustToUniversal).
    for fmt in formats:
        pattern, kinds = _exact_pattern(fmt, am, pm)
        match = pattern.fullmatch(value)
        if match is None:
            continue
        found: dict[str, str] = {}
        for kind, text in zip(kinds, match.groups()):
            if text is not None:
                found[kind] = text
        year_text = found.get("y", "1")
        year = int(year_text)
        if "y" in found and len(year_text) <= 2:
            # Two-digit years fall in the window ending in 2029, as the Gregorian calendar does.
            year += 2000
            if year > 2029:
                year -= 100
        if "H" in found:
            hour = int(found["H"])
        else:
            hour = int(found.get("h", "0")) % 12
            if found.get("t") == pm:
                hour += 12
        fraction = found.get("f", found.get("F", ""))
        micro = int((fraction + "000000")[:6])
        try:
            naive = datetime.datetime(
                year,
                int(found.get("M", "1")),
                int(found.get("d", "1")),
                hour,
                int(found.get("m", "0")),
                int(found.get("s", "0")),
                micro,
            )
        except ValueError:
            continue
        zone = found.get("K", found.get("z", ""))
        if zone == "":
            return naive.astimezone(datetime.timezone.utc).replace(tzinfo=None)
        if zone == "Z":
            return naive
        sign = -1 if zone[0] == "-" else 1
        digits = zone[1:].replace(":", "")
        offset = datetime.timedelta(hours=int(digits[:2]), minutes=int(digits[2:] or "0"))
        return naive - sign * offset
    raise ValueError(f"The string '{value}' was not recognized as a valid DateTime.")


class XmlDsigReader:
    __input_date_time_formats: list[str] = [
    'yyyy-MM-ddTHH:mm:ss,FF', 'yyyy-MM-ddTHH:mm:ssZ', 'yyyy-MM-ddTHH:mm:sszzz',
    'yyyy-MM-ddTHH:mm:ss.fzzz', 'yyyy-MM-ddTHH:mm:ss.fffzzz',
]

    def __init__(self, warningCallback: IWarningCallback) -> None:
        self.__warning_callback: IWarningCallback = warningCallback

    @staticmethod
    def canonicalize(xml: str) -> list[int]:
        stream = MemoryStream(Encoding.UTF8.get_bytes(xml))

        c14_transform = C14Transform()
        c14_transform.propagate_namespace(officecryptonames.DsigReferenceUri)

        return c14_transform.apply(stream).to_array()

    def get_digest_algorithm(self, algorithmId: str) -> DigestAlgorithm:
        if algorithmId in (
            "http://www.w3.org/2001/04/xmldsig-more#rsa-sha512",
            "http://www.w3.org/2001/04/xmlenc#sha512",
        ):
            return DigestAlgorithm.Sha512

        if algorithmId in (
            "http://www.w3.org/2001/04/xmldsig-more#rsa-sha256",
            "http://www.w3.org/2001/04/xmlenc#sha256",
            "http://www.w3.org/2001/04/xmldsig-more#ecdsa-sha256",
        ):
            return DigestAlgorithm.Sha256

        if algorithmId in (
            "http://www.w3.org/2000/09/xmldsig#dsa-sha1",
            "http://www.w3.org/2000/09/xmldsig#rsa-sha1",
            "http://www.w3.org/2000/09/xmldsig#sha1",
        ):
            return DigestAlgorithm.Sha1

        # WORDSNET-12579: we need to read the file without exception even for
        # algorithms that are not supported.
        self.warn(
            WarningType.UnexpectedContent,
            WarningSource.Unknown,
            warningstrings.NotSupportedAlgorithm.format(algorithmId),
        )
        return DigestAlgorithm.Unknown

    @staticmethod
    def get_element_raw(xmlStream: typing.IO[bytes], elementId: str) -> str:
        strip_id = elementId[1:]

        xml_reader = AnyXmlReader(xmlStream)

        tag_name = xml_reader.local_name
        while xml_reader.read_child(tag_name):
            id_ = xml_reader.read_attribute("Id", "")

            if not stringutil.has_chars(id_) or id_ != strip_id:
                continue

            # Element is found, return raw string.
            return xml_reader.read_outer_xml()

        return None

    @staticmethod
    def get_signed_info_raw(stream: typing.IO[bytes]) -> str:
        xml_reader = AnyXmlReader(stream)

        # SignedInfo MUST be first child of Signature so don't loop.
        xml_reader.read_child("Signature")
        return xml_reader.read_outer_xml() if xml_reader.local_name == "SignedInfo" else None

    @staticmethod
    def parse_sign_time(value: str) -> datetime.datetime:
        # The formats are read from the invariant culture's DateTimeFormatInfo.
        provider = DateTimeFormatInfo.invariant_info
        return _parse_exact_utc(
            value,
            XmlDsigReader.__input_date_time_formats,
            provider.am_designator,
            provider.pm_designator,
        )

    @overload
    @staticmethod
    def read(stream: typing.IO[bytes], resolver: IReferenceResolver, signatures: DigitalSignatureCollection, warningCallback: IWarningCallback, /) -> None: ...

    @overload
    @staticmethod
    def read(stream: typing.IO[bytes], certificate: CertificateHolderInternal, resolver: IReferenceResolver, signatures: DigitalSignatureCollection, warningCallback: IWarningCallback, /) -> None: ...

    @staticmethod
    def read(stream: typing.IO[bytes], resolver: IReferenceResolver | CertificateHolderInternal, signatures: DigitalSignatureCollection | IReferenceResolver, warningCallback: IWarningCallback | DigitalSignatureCollection, warningCallback_5: IWarningCallback = ..., /) -> None:
        if warningCallback_5 is ...:
            certificate = None
            reference_resolver = resolver
            collection = signatures
            callback = warningCallback
        else:
            certificate = resolver
            reference_resolver = signatures
            collection = warningCallback
            callback = warningCallback_5
        reader = XmlDsigReader(callback)
        reader.read_core(stream, certificate, reference_resolver, collection)

    def read_and_verify_signature(self, stream: typing.IO[bytes], certificate: CertificateHolderInternal, resolver: IReferenceResolver) -> DigitalSignature:
        signature = DigitalSignature(DigitalSignatureType.XmlDsig)
        reference_collection = ReferenceCollection(resolver)

        certificate_bytes = None

        signed_info_raw = XmlDsigReader.get_signed_info_raw(stream)
        signature_method = ""

        xml_reader = AnyXmlReader(stream)
        while xml_reader.read_child("Signature"):
            local_name = xml_reader.local_name
            if local_name == "SignatureMethod":
                signature_method = xml_reader.read_attribute("Algorithm", "")
            elif local_name == "Reference":
                reference = Reference(xml_reader)
                reference_collection.add(reference)

                # WORDSNET-27192 Added ability to specify XML-DSig signature level.
                if reference.uri == "#idSignedProperties":
                    signature.xml_dsig_level = XmlDsigLevel.XAdEsEpes
            elif local_name == "X509Certificate":
                certificate_bytes = _from_base64_string(xml_reader.read_string())
            elif local_name == "SignatureValue":
                signature.signature_value = _from_base64_string(xml_reader.read_string())
            elif local_name == "Object":
                id_ = xml_reader.read_attribute("Id", "")
                if id_ == "idValidSigLnImg":
                    signature.image_bytes_valid = _from_base64_string(xml_reader.read_string())
                elif id_ == "idInvalidSigLnImg":
                    signature.image_bytes_invalid = _from_base64_string(xml_reader.read_string())
            elif local_name == "SignatureProperty":
                self.read_signature_property(xml_reader, signature)
            elif local_name == "SigningTime":
                # WORDSNET-18890 When algorithm is ECDSA, Word stores signing time in this element.
                signature.set_sign_time(XmlDsigReader.parse_sign_time(xml_reader.read_string()))
            else:
                # Do not ignore element, go deeper.
                pass

        if signed_info_raw is not None and stringutil.has_chars(signed_info_raw):
            certificate = cryptoutilpal.create_holder(certificate_bytes) if certificate is None else certificate

            signature.set_certificate(certificate)

            # Verify SignedInfo element.
            total_result = self.verify_signed_info(signed_info_raw, signature_method, certificate, signature.signature_value)

            # Verify all references; every one is verified, as the C# does with &=.
            for r in reference_collection:
                total_result &= (
                    self.verify_external_reference(r, resolver)
                    if r.is_external
                    else self.verify_internal_reference(r, stream)
                )

            signature.set_is_valid(total_result)

            # Issue warning for invalid signature.
            if not signature.is_valid:
                self.warn(WarningType.UnexpectedContent, WarningSource.Unknown, warningstrings.InvalidDigitalSignature)

        return signature

    def read_core(self, stream: typing.IO[bytes], certificate: CertificateHolderInternal, resolver: IReferenceResolver, signatures: DigitalSignatureCollection) -> None:
        # If no XmlDsig stream provided return.
        if stream is None:
            return

        xml_reader = AnyXmlReader(stream)

        if xml_reader.local_name == "Signature":
            # There is only one <Signature> element.
            signatures.add(self.read_and_verify_signature(stream, certificate, resolver))
        else:
            # ODT document holds signatures in one document so we should process them one by one.
            # Extract each <Signature> element.
            is_read_child = xml_reader.read_child("document-signatures")
            while is_read_child and not xml_reader.is_end_element("document-signatures"):
                local_name = xml_reader.local_name
                if local_name == "Signature":
                    signature_xml = xml_reader.read_outer_xml()
                    signature_stream = MemoryStream(Encoding.UTF8.get_bytes(signature_xml))
                    signatures.add(self.read_and_verify_signature(signature_stream, certificate, resolver))
                else:
                    xml_reader.ignore_element()

    @staticmethod
    def read_signature_info_v_1(xmlReader: AnyXmlReader, signature: DigitalSignature) -> None:
        while xmlReader.read_child("SignatureInfoV1"):
            local_name = xmlReader.local_name
            if local_name == "SignatureComments":
                signature.set_comments(xmlReader.read_string())
            elif local_name == "SetupID":
                setup_id_text = xmlReader.read_string()
                signature.setup_id = _guid_string(setup_id_text)
            elif local_name == "SignatureText":
                signature.text = xmlReader.read_string()
            elif local_name == "SignatureType":
                signature.visible = xmlReader.read_string() == "2"
            elif local_name == "SignatureImage":
                image = xmlReader.read_string()
                signature.image_bytes = _from_base64_string(image) if stringutil.has_chars(image) else None
            elif local_name == "SignatureProviderId":
                provider_id_text = xmlReader.read_string()
                signature.provider_id = _guid_string(provider_id_text)
            else:
                xmlReader.ignore_element()

    def read_signature_property(self, xmlReader: AnyXmlReader, signature: DigitalSignature) -> None:
        while xmlReader.read_child("SignatureProperty"):
            local_name = xmlReader.local_name
            if local_name == "SignatureTime":
                # OOXML stores signTime in this attribute.
                self.read_signature_time(xmlReader, signature)
            elif local_name == "SignatureInfoV1":
                XmlDsigReader.read_signature_info_v_1(xmlReader, signature)
            elif local_name == "date":
                # ODT stores signTime in this element.
                signature.set_sign_time(XmlDsigReader.parse_sign_time(xmlReader.read_string()))
            else:
                self.warn_and_ignore_element(xmlReader)

    def read_signature_time(self, xmlReader: AnyXmlReader, signature: DigitalSignature) -> None:
        # <SignatureProperty Id="idSignatureTime" Target="#idPackageSignature">
        #   <mdssi:SignatureTime>
        #     <mdssi:Format>YYYY-MM-DDThh:mm:ssTZD</mdssi:Format>
        #     <mdssi:Value>2010-08-30T04:50:01Z</mdssi:Value>
        #   </mdssi:SignatureTime>
        # </SignatureProperty>
        while xmlReader.read_child("SignatureTime"):
            if xmlReader.local_name == "Value":
                signature.set_sign_time(XmlDsigReader.parse_sign_time(xmlReader.read_string()))
            else:
                self.warn_and_ignore_element(xmlReader)

    def verify_external_reference(self, r: Reference, resolver: IReferenceResolver) -> bool:
        stream = r.transform_collection.apply(resolver.resolve(r))
        r.is_valid = self.verify_hash(stream.to_array(), r.digest_method, _from_base64_string(r.digest_value))

        return r.is_valid

    def verify_hash(self, data: list[int], algorithmId: str, hash: list[int]) -> bool:
        digest_algorithm = self.get_digest_algorithm(algorithmId)
        if digest_algorithm == DigestAlgorithm.Unknown:
            return False

        computed_hash = hashutil.compute_hash(cryptoutilpal.create_hash_algorithm(digest_algorithm), data)

        return arrayutil.compare_bytes(hash, computed_hash, len(hash))

    def verify_internal_reference(self, r: Reference, xml: typing.IO[bytes]) -> bool:
        element_raw = XmlDsigReader.get_element_raw(xml, r.uri)

        # If element is not found reference is treated not valid.
        r.is_valid = (
            element_raw is not None
            and stringutil.has_chars(element_raw)
            and self.verify_hash(
                XmlDsigReader.canonicalize(element_raw),
                r.digest_method,
                _from_base64_string(r.digest_value),
            )
        )

        return r.is_valid

    def verify_signed_info(self, signedInfoRaw: str, signatureMethod: str, certificate: CertificateHolderInternal, signature: list[int]) -> bool:
        signed_info_bytes = XmlDsigReader.canonicalize(signedInfoRaw)

        digest_algorithm = self.get_digest_algorithm(signatureMethod)
        if digest_algorithm == DigestAlgorithm.Unknown:
            return False

        return cryptoutilpal.verify_signature(certificate, digest_algorithm, signed_info_bytes, signature)

    def warn(self, type: WarningType, source: WarningSource, description: str) -> None:
        if self.__warning_callback is not None:
            self.__warning_callback.warning(WarningInfo(type, source, description))

    def warn_and_ignore_element(self, xmlReader: AnyXmlReader) -> None:
        # Create warning message.
        message = "Import of element '{0}' is not supported by Aspose.Words.".format(xmlReader.local_name)
        self.warn(WarningType.UnexpectedContent, WarningSource.Unknown, message)

        xmlReader.ignore_element()