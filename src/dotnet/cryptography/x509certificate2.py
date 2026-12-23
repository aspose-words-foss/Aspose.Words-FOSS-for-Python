from __future__ import annotations

from cryptography import x509
from cryptography.hazmat.primitives.serialization import pkcs12

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import CryptographicException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    CryptographicException = _lazy_import(globals(), 'CryptographicException', 'dotnet.exceptions', 'CryptographicException')

_EMPTY = "Array may not be empty or null."
_BAD_PASSWORD = "The certificate data cannot be read with the provided password, the password may be incorrect."
_CORRUPTED = "ASN1 corrupted data."
_ERROR_INVALID_PASSWORD = -2147024810
_CRYPT_E_BAD_ENCODE = -2146885630
_SEQUENCE, _INTEGER, _OID = 0x30, 0x02, 0x06
_CONTENT_TYPES = (bytes.fromhex("2a864886f70d010701"), bytes.fromhex("2a864886f70d010702"))
_PEM = b"-----BEGIN"
_UNSET = object()


def _element(data: bytes, at: int) -> tuple | None:
    if at + 2 > len(data):
        return None
    tag, length, at = data[at], data[at + 1], at + 2
    if length & 0x80:
        size = length & 0x7F
        if size == 0 or size > 4 or at + size > len(data):
            return None
        length, at = int.from_bytes(data[at:at + size], "big"), at + size
    if at + length > len(data):
        return None
    return tag, at, at + length


def _is_pfx(data: bytes) -> bool:
    outer = _element(data, 0)
    if outer is None or outer[0] != _SEQUENCE or outer[2] != len(data):
        return False
    version = _element(data, outer[1])
    if version is None or version[0] != _INTEGER or data[version[1]:version[2]] != b"\x03":
        return False
    safe = _element(data, version[2])
    if safe is None or safe[0] != _SEQUENCE:
        return False
    content = _element(data, safe[1])
    return content is not None and content[0] == _OID and data[content[1]:content[2]] in _CONTENT_TYPES


def _failure(message: str, hresult: int) -> CryptographicException:
    error = CryptographicException(message)
    error.h_result = hresult
    return error


def _pkcs12(data: bytes, password: str | None) -> tuple:
    tries = [b"", None] if not password else [password.encode("utf-8")]
    for secret in tries:
        try:
            key, certificate, others = pkcs12.load_key_and_certificates(data, secret)
        except ValueError:
            continue
        if certificate is None and others:
            certificate = others[0]
        if certificate is None:
            raise _failure(_CORRUPTED, _CRYPT_E_BAD_ENCODE)
        return certificate, key
    raise _failure(_BAD_PASSWORD, _ERROR_INVALID_PASSWORD)


def _certificate(data: bytes) -> x509.Certificate:
    try:
        if data.lstrip().startswith(_PEM):
            return x509.load_pem_x509_certificate(data)
        return x509.load_der_x509_certificate(data)
    except ValueError:
        raise _failure(_CORRUPTED, _CRYPT_E_BAD_ENCODE) from None


class X509Certificate2:

    def __init__(self, rawData, password: str | None = _UNSET) -> None:
        if password is _UNSET and not isinstance(rawData, (bytes, bytearray, memoryview, list, tuple)):
            self._certificate, self._private_key = self._copied(rawData)
            return
        if not rawData:
            raise ArgumentException(_EMPTY, "rawData")
        data = bytes(rawData)
        secret = None if password is _UNSET else password
        if _is_pfx(data):
            self._certificate, self._private_key = _pkcs12(data, secret)
        else:
            self._certificate, self._private_key = _certificate(data), None

    @staticmethod
    def _copied(cert) -> tuple:
        if cert is None:
            raise ArgumentNullException("cert")
        if isinstance(cert, X509Certificate2):
            return cert._certificate, cert._private_key
        if isinstance(cert, x509.Certificate):
            return cert, None
        return x509.load_der_x509_certificate(bytes(cert.get_encoded())), None

    @property
    def certificate(self) -> x509.Certificate:
        return self._certificate

    @property
    def private_key(self):
        return self._private_key
