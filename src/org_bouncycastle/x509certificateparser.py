"""Org.BouncyCastle.X509.X509CertificateParser — DER, PEM and PKCS#7 SignedData."""
from __future__ import annotations

import base64
import io
import re

_PEM = re.compile(rb"-----BEGIN (?:X509 )?CERTIFICATE-----(.*?)-----END (?:X509 )?CERTIFICATE-----", re.S)
_SIGNED_DATA = "1.2.840.113549.1.7.2"


class X509CertificateParser:

    def __init__(self) -> None:
        self._pending: list = []

    def read_certificate(self, input):
        """ReadCertificate(byte[] input), ReadCertificate(Stream inStream): None if there is no data."""
        if self._pending:
            return self._pending.pop(0)
        certificates = self._read_all(input)
        if not certificates:
            return None
        self._pending = certificates[1:]
        return certificates[0]

    def read_certificates(self, input) -> list:
        """ReadCertificates(byte[] input), ReadCertificates(Stream inStream)."""
        return self._read_all(input)

    @staticmethod
    def _read_all(input) -> list:
        from org_bouncycastle.asn1object import Asn1Object
        from org_bouncycastle.derobjectidentifier import DerObjectIdentifier
        from org_bouncycastle.x509certificate import X509Certificate
        if input is None:
            raise ValueError("Value cannot be null.\nParameter name: input")
        data = input.read() if isinstance(input, io.IOBase) or hasattr(input, "read") else bytes(input)
        if not data:
            return []
        if data[0] != 0x30:
            return [X509Certificate(base64.b64decode(b"".join(m.group(1).split())))
                    for m in _PEM.finditer(data)]
        structure = Asn1Object.from_byte_array(data)
        first = structure[0]
        if isinstance(first, DerObjectIdentifier) and first.id == _SIGNED_DATA:
            signed = structure[1].get_object()
            out = []
            for item in signed:
                if type(item).__name__ == "DerTaggedObject" and item.tag_no == 0:
                    for cert in item.get_implicit_set():
                        out.append(X509Certificate(cert.get_encoded()))
            return out
        return [X509Certificate(data)]
