from __future__ import annotations
import typing
from typing import overload

from aspose.foundation.io.streamutil import copy_stream_to_byte_array
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.crypto.cryptoalgorithm import CryptoAlgorithm
    from dotnet.encoding import MemoryStream
    from dotnet.cryptography import X509Certificate2
    from dotnet.exceptions import SecurityException
    from org_bouncycastle import Asn1InputStream
    from org_bouncycastle import AsymmetricKeyEntry
    from org_bouncycastle import AsymmetricKeyParameter
    from org_bouncycastle import Base64
    from org_bouncycastle import DerSequence
    from org_bouncycastle import DotNetUtilities
    from org_bouncycastle import DsaKeyParameters
    from org_bouncycastle import ECKeyParameters
    from org_bouncycastle import InvalidParameterException
    from org_bouncycastle import Pkcs12Store
    from org_bouncycastle import X509Certificate
    from org_bouncycastle import X509CertificateParser
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    CryptoAlgorithm = _lazy_import(globals(), 'CryptoAlgorithm', 'aspose.foundation.crypto.cryptoalgorithm', 'CryptoAlgorithm')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    X509Certificate2 = _lazy_import(globals(), 'X509Certificate2', 'dotnet.cryptography', 'X509Certificate2')
    SecurityException = _lazy_import(globals(), 'SecurityException', 'dotnet.exceptions', 'SecurityException')
    Asn1InputStream = _lazy_import(globals(), 'Asn1InputStream', 'org_bouncycastle', 'Asn1InputStream')
    Base64 = _lazy_import(globals(), 'Base64', 'org_bouncycastle', 'Base64')
    DotNetUtilities = _lazy_import(globals(), 'DotNetUtilities', 'org_bouncycastle', 'DotNetUtilities')
    DsaKeyParameters = _lazy_import(globals(), 'DsaKeyParameters', 'org_bouncycastle', 'DsaKeyParameters')
    ECKeyParameters = _lazy_import(globals(), 'ECKeyParameters', 'org_bouncycastle', 'ECKeyParameters')
    InvalidParameterException = _lazy_import(globals(), 'InvalidParameterException', 'org_bouncycastle', 'InvalidParameterException')
    Pkcs12Store = _lazy_import(globals(), 'Pkcs12Store', 'org_bouncycastle', 'Pkcs12Store')
    X509CertificateParser = _lazy_import(globals(), 'X509CertificateParser', 'org_bouncycastle', 'X509CertificateParser')


def convert_der_to_ieee_1363(signature: list[int]) -> list[int]:
    input_ = Asn1InputStream(MemoryStream(signature))
    der_sequence = input_.read_object()

    r_bytes = der_sequence[0].get_encoded()
    s_bytes = der_sequence[1].get_encoded()

    # IEEE1363 sequence is 40 bytes length and consists of two numbers sticked together.
    length = 20
    p1363 = [0] * (2 * length)
    p1363[0:length] = r_bytes[len(r_bytes) - length:len(r_bytes)]
    p1363[length:2 * length] = s_bytes[len(s_bytes) - length:len(s_bytes)]

    return p1363


def create_from_byte_array(bytes: list[int]) -> X509Certificate:
    from aspose.foundation.crypto import cryptoutilpal  # noqa: F401

    decoded = Base64.decode(bytes) if is_bytes_base_64(bytes) else bytes
    return X509CertificateParser().read_certificate(decoded)


@overload
def create_holder(bytes: list[int], /) -> "CertificateHolderInternal": ...
@overload
def create_holder(pkcs12Store: Pkcs12Store, certAlias: str, privateKey: AsymmetricKeyEntry, storeStream: typing.IO[bytes], password: str, /) -> "CertificateHolderInternal": ...
def create_holder(bytes: list[int] | Pkcs12Store, certAlias: str = ..., privateKey: AsymmetricKeyEntry = ..., storeStream: typing.IO[bytes] = ..., password: str = ..., /) -> "CertificateHolderInternal":
    from aspose.foundation.crypto.certificateholderinternal import CertificateHolderInternal

    if certAlias is ...:
        certificate = create_from_byte_array(bytes)

        holder = CertificateHolderInternal.create()
        holder.certificate_bc = certificate
        return holder

    pkcs12_store = bytes
    holder = CertificateHolderInternal()
    holder.certificate_bc = pkcs12_store.get_certificate(certAlias).certificate
    holder.certificate_native = X509Certificate2(copy_stream_to_byte_array(storeStream), password)
    holder.private_key_bc = privateKey.key
    return holder


@overload
def create_holder_for_pkcs_12(storeStream: typing.IO[bytes], password: str, /) -> "CertificateHolderInternal": ...
@overload
def create_holder_for_pkcs_12(storeStream: typing.IO[bytes], password: str, alias: str, /) -> "CertificateHolderInternal": ...
def create_holder_for_pkcs_12(storeStream: typing.IO[bytes], password: str, alias: str = ..., /) -> "CertificateHolderInternal":
    if alias is ...:
        alias = None

    if storeStream is None:
        raise InvalidParameterException("StoreStream cannot be null")

    if password is None:
        raise InvalidParameterException("KeyStore password must exist")

    # load store
    pkcs12_store = Pkcs12Store()
    pkcs12_store.load(storeStream, list(password))

    # if alias is null then find the first alias which can be used to retrieve private key.
    # otherwise use alias which was provided by user.
    cert_alias = alias
    if cert_alias is None:
        for al in pkcs12_store.aliases:
            if pkcs12_store.is_key_entry(al) and pkcs12_store.get_key(al).key.is_private:
                cert_alias = al
                break

    if cert_alias is None:
        raise SecurityException("At least one certificate and its private key must be present.")

    private_key = pkcs12_store.get_key(cert_alias)
    if private_key is None:
        raise SecurityException("Private key was not found by alias '" + cert_alias + "'")

    return create_holder(pkcs12_store, cert_alias, private_key, storeStream, password)


def get_crypto_algorithm(key: AsymmetricKeyParameter) -> CryptoAlgorithm:
    if isinstance(key, ECKeyParameters):
        return CryptoAlgorithm.ECDSA

    return CryptoAlgorithm.DSA if isinstance(key, DsaKeyParameters) else CryptoAlgorithm.RSA


def get_crypto_algorithm_by_private_key(certificateHolder: "CertificateHolderInternal") -> CryptoAlgorithm:
    return get_crypto_algorithm(certificateHolder.private_key_bc)


def is_bytes_base_64(ascii: list[int]) -> bool:
    from aspose.foundation.crypto import cryptoutilpal

    if ascii is None:
        return True

    for i in range(len(ascii)):
        if ascii[i] == cryptoutilpal.__cr or ascii[i] == cryptoutilpal.__nl:
            continue

        is_base64_char = ascii[i] == cryptoutilpal.__pad or arrayutil.contains(
            cryptoutilpal.__base_64_alphabet, ascii[i]
        )
        if not is_base64_char:
            return False
    return True


def to_native_certificate(certificate: X509Certificate) -> X509Certificate2:
    return X509Certificate2(DotNetUtilities.to_x_509_certificate(certificate))