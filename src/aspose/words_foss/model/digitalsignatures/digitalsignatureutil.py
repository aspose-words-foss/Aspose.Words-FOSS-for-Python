from __future__ import annotations

import os
import typing
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.crypto.digestalgorithm import DigestAlgorithm
    from aspose.foundation.opcpackaging import opcrelationshiptype
    from aspose.foundation.opcpackaging.opcpackage import OpcPackage
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.words_foss.model.digitalsignatures.certificateholder import CertificateHolder
    from aspose.words_foss.rw.officecrypto.dataspaces import DataSpaces
    from aspose.words_foss.model.digitalsignatures.digitalsignature import DigitalSignature
    from aspose.words_foss.model.digitalsignatures.digitalsignaturecollection import DigitalSignatureCollection
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.rw.factories.fileformatdetector import FileFormatDetector
    from aspose.words_foss.rw.officecrypto import officecryptonames
    from aspose.words_foss.rw.officecrypto.opcreferenceresolver import OpcReferenceResolver
    from aspose.words_foss.model.digitalsignatures.signoptions import SignOptions
    from aspose.words_foss.model.document.unsupportedfileformatexception import UnsupportedFileFormatException
    from aspose.words_foss.rw.officecrypto.xmldsigreader import XmlDsigReader
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    DigestAlgorithm = _lazy_import(globals(), 'DigestAlgorithm', 'aspose.foundation.crypto.digestalgorithm', 'DigestAlgorithm')
    opcrelationshiptype = _lazy_import(globals(), 'opcrelationshiptype', 'aspose.foundation.opcpackaging', 'opcrelationshiptype')
    OpcPackage = _lazy_import(globals(), 'OpcPackage', 'aspose.foundation.opcpackaging.opcpackage', 'OpcPackage')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    DataSpaces = _lazy_import(globals(), 'DataSpaces', 'aspose.words_foss.rw.officecrypto.dataspaces', 'DataSpaces')
    DigitalSignature = _lazy_import(globals(), 'DigitalSignature', 'aspose.words_foss.model.digitalsignatures.digitalsignature', 'DigitalSignature')
    DigitalSignatureCollection = _lazy_import(globals(), 'DigitalSignatureCollection', 'aspose.words_foss.model.digitalsignatures.digitalsignaturecollection', 'DigitalSignatureCollection')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    FileFormatDetector = _lazy_import(globals(), 'FileFormatDetector', 'aspose.words_foss.rw.factories.fileformatdetector', 'FileFormatDetector')
    officecryptonames = _lazy_import(globals(), 'officecryptonames', 'aspose.words_foss.rw.officecrypto', 'officecryptonames')
    OpcReferenceResolver = _lazy_import(globals(), 'OpcReferenceResolver', 'aspose.words_foss.rw.officecrypto.opcreferenceresolver', 'OpcReferenceResolver')
    UnsupportedFileFormatException = _lazy_import(globals(), 'UnsupportedFileFormatException', 'aspose.words_foss.model.document.unsupportedfileformatexception', 'UnsupportedFileFormatException')
    XmlDsigReader = _lazy_import(globals(), 'XmlDsigReader', 'aspose.words_foss.rw.officecrypto.xmldsigreader', 'XmlDsigReader')

__not_supported_by_file_format: str = "Signing feature is not supported by this file format."


def decrypt_file_system(fileSystem: FileSystem, password: str) -> MemoryStream:
    data_spaces = DataSpaces(fileSystem)
    if data_spaces.is_encrypted_ecma_376():
        decrypted_stream = data_spaces.decrypt(password)

        # Release the references to the structured storage so it can be collected.
        data_spaces = None
        fileSystem = None

        return decrypted_stream
    raise UnsupportedFileFormatException("Unknown file format.")


def get_digest_method(digestAlgorithm: DigestAlgorithm) -> str:
    if digestAlgorithm == DigestAlgorithm.Sha256:
        return "http://www.w3.org/2001/04/xmlenc#sha256"
    return "http://www.w3.org/2000/09/xmldsig#sha1"


def load_from_xps(stream: typing.IO[bytes]) -> DigitalSignatureCollection:
    stream.seek(0)
    package = OpcPackage(stream)

    signatures = DigitalSignatureCollection()

    signature_origin_part = package.get_part_by_relationship_type(
        None, opcrelationshiptype.DigitalSignatureOrigin
    )
    if signature_origin_part is not None:
        for rel in signature_origin_part.rels:
            signature_part_name = signature_origin_part.get_related_part_name(rel)
            signature_part = package.fetch_part_by_name(signature_part_name)

            certificate_part = package.get_part_by_relationship_type(
                signature_part, opcrelationshiptype.DigitalSignatureCertificate
            )

            cert = cryptoutilpal.create_holder(
                certificate_part.get_as_memory_stream().to_array()
            )

            XmlDsigReader.read(
                signature_part.stream, cert, OpcReferenceResolver(package), signatures, None
            )

    return signatures


@overload
def load_signatures(fileName: str, /) -> DigitalSignatureCollection: ...
@overload
def load_signatures(stream: typing.IO[bytes], /) -> DigitalSignatureCollection: ...
def load_signatures(fileName: str | typing.IO[bytes], /) -> DigitalSignatureCollection:
    if isinstance(fileName, str):
        with open(fileName, "rb") as file_stream:
            return load_signatures(file_stream)

    stream = fileName
    detector = FileFormatDetector()
    format_info = detector.detect(stream)

    if format_info.load_format in (
        LoadFormat.Doc,
        LoadFormat.Dot,
        LoadFormat.Docx,
        LoadFormat.Dotx,
        LoadFormat.Dotm,
        LoadFormat.Docm,
        LoadFormat.Odt,
        LoadFormat.Ott,
    ):
        # Simplify the task for a while and use existing code.
        doc = Document(stream, None, False)
        return doc.digital_signatures

    raise InvalidOperationException(__not_supported_by_file_format)


@overload
def remove_all_signatures(srcFileName: str, dstFileName: str, /) -> None: ...
@overload
def remove_all_signatures(srcStream: typing.IO[bytes], dstStream: typing.IO[bytes], /) -> None: ...
def remove_all_signatures(srcFileName: str | typing.IO[bytes], dstFileName: str | typing.IO[bytes], /) -> None:
    if isinstance(srcFileName, str):
        # The source is opened for reading; the destination is opened for writing,
        # created when it does not exist yet and never truncated here.
        with open(srcFileName, "rb") as src_file:
            with open(dstFileName, "r+b" if os.path.exists(dstFileName) else "wb") as dst_file:
                remove_all_signatures(src_file, dst_file)
        return

    src_stream = srcFileName
    dst_stream = dstFileName

    detector = FileFormatDetector()
    format_info = detector.detect(src_stream)
    load_format = format_info.load_format

    if load_format in (LoadFormat.Doc, LoadFormat.Dot):
        fs = FileSystem(src_stream)

        fs.root.remove(officecryptonames.XmlDsigSignatureStorageName)
        fs.root.remove(officecryptonames.CryptoApiSignatureStreamName)

        dst_stream.seek(0)

        # Save file system to destination stream.
        fs.save(dst_stream)

        # Update stream length.
        streams.set_length(dst_stream, dst_stream.tell())

    elif load_format in (LoadFormat.Docx, LoadFormat.Dotx, LoadFormat.Docm, LoadFormat.Dotm):
        package = OpcPackage(src_stream)

        # Look for existing signatures.
        origin_part = package.get_part_by_relationship_type(
            None, opcrelationshiptype.DigitalSignatureOrigin
        )

        if origin_part is not None:
            for rel in origin_part.rels:
                signature_part_name = origin_part.get_related_part_name(rel)
                package.parts.remove(signature_part_name)

            package.parts.remove(origin_part.name)
            origin_part_rel = package.rels.get_first_by_type(
                opcrelationshiptype.DigitalSignatureOrigin
            )
            package.rels.remove(origin_part_rel.id)
            package.update_relationships_and_content_types()

        dst_stream.seek(0)

        # Save package to destination stream.
        package.save(dst_stream)

        streams.set_length(dst_stream, dst_stream.tell())

    elif load_format in (LoadFormat.Odt, LoadFormat.Ott):
        raise NotSupportedException("FOSS")

    else:
        raise InvalidOperationException(__not_supported_by_file_format)


@overload
def sign(srcStream: typing.IO[bytes], dstStream: typing.IO[bytes], certHolder: CertificateHolder, signOptions: SignOptions, /) -> None: ...
@overload
def sign(srcFileName: str, dstFileName: str, certHolder: CertificateHolder, signOptions: SignOptions, /) -> None: ...
@overload
def sign(srcStream: typing.IO[bytes], dstStream: typing.IO[bytes], certHolder: CertificateHolder, /) -> None: ...
@overload
def sign(srcFileName: str, dstFileName: str, certHolder: CertificateHolder, /) -> None: ...
def sign(srcStream: typing.IO[bytes] | str, dstStream: typing.IO[bytes] | str, certHolder: CertificateHolder, signOptions: SignOptions = ..., /) -> None:
    # An argument the caller left out, and the C# null, both mean no options.
    if signOptions is ...:
        signOptions = None

    if isinstance(srcStream, str):
        argumentutil.check_has_chars(srcStream, "srcFileName")
        argumentutil.check_has_chars(dstStream, "dstFileName")

        # The source is opened with read sharing because it can be the same file as the destination.
        with open(srcStream, "rb") as src_file:
            with open(dstStream, "r+b" if os.path.exists(dstStream) else "wb") as dst_file:
                sign(src_file, dst_file, certHolder, signOptions)
        return

    argumentutil.check_not_null(srcStream, "srcStream")
    argumentutil.check_not_null(dstStream, "dstStream")
    argumentutil.check_not_null(certHolder, "certHolder")

    sign_streams(srcStream, dstStream, certHolder, signOptions)

    dstStream.flush()


def sign_streams(srcStream: typing.IO[bytes], dstStream: typing.IO[bytes], certHolder: CertificateHolder, signOptions: SignOptions) -> None:
    signature = DigitalSignature(certHolder)

    if signOptions is not None:
        signOptions.apply_to(signature)

    detector = FileFormatDetector()
    format_info = detector.detect(srcStream)
    load_format = format_info.load_format

    if load_format in (
        LoadFormat.Doc,
        LoadFormat.Dot,
        LoadFormat.Docx,
        LoadFormat.Dotx,
        LoadFormat.Docm,
        LoadFormat.Dotm,
        LoadFormat.Ott,
        LoadFormat.Odt,
    ):
        raise NotSupportedException("FOSS")

    raise InvalidOperationException(__not_supported_by_file_format)


load_signatures = _api.keywords(load_signatures, True, [['fileName'], ['stream']])
remove_all_signatures = _api.keywords(remove_all_signatures, True, [['srcFileName', 'dstFileName'], ['srcStream', 'dstStream']])
sign = _api.keywords(sign, True, [['srcStream', 'dstStream', 'certHolder', 'signOptions'], ['srcFileName', 'dstFileName', 'certHolder', 'signOptions'], ['srcStream', 'dstStream', 'certHolder'], ['srcFileName', 'dstFileName', 'certHolder']])
