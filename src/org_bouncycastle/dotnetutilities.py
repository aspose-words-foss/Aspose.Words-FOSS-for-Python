"""Org.BouncyCastle.Security.DotNetUtilities — a bridge to native certificates.

In Python the native certificate is cryptography.x509.Certificate; this is the only
type of the package that returns a cryptography object.
"""
from __future__ import annotations

from cryptography import x509


class DotNetUtilities:

    @staticmethod
    def to_x509_certificate(x509_cert):
        """ToX509Certificate(Org.BouncyCastle.X509.X509Certificate) -> cryptography.x509.Certificate."""
        return x509.load_der_x509_certificate(bytes(x509_cert.get_encoded()))

    @staticmethod
    def from_x509_certificate(x509_cert):
        """FromX509Certificate(X509Certificate) -> Org.BouncyCastle.X509.X509Certificate."""
        from cryptography.hazmat.primitives.serialization import Encoding
        from org_bouncycastle.x509certificate import X509Certificate
        return X509Certificate(x509_cert.public_bytes(Encoding.DER))
