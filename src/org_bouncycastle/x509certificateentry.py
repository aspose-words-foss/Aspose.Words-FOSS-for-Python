"""Org.BouncyCastle.Pkcs.X509CertificateEntry."""
from __future__ import annotations

from org_bouncycastle.pkcs12entry import Pkcs12Entry


class X509CertificateEntry(Pkcs12Entry):

    def __init__(self, cert, attributes: dict | None = None) -> None:
        """X509CertificateEntry(X509Certificate cert[, IDictionary attributes])."""
        super().__init__(attributes)
        self._cert = cert

    @property
    def certificate(self):
        return self._cert

    def equals(self, obj) -> bool:
        return isinstance(obj, X509CertificateEntry) and obj._cert.equals(self._cert)

    def __eq__(self, obj) -> bool:
        return self.equals(obj)

    def __hash__(self) -> int:
        return hash(("X509CertificateEntry", self._cert))
