"""Org.BouncyCastle.X509.X509ExtensionBase."""
from __future__ import annotations

import abc

from org_bouncycastle.ix509extension import IX509Extension


class X509ExtensionBase(IX509Extension):

    @abc.abstractmethod
    def _get_x509_extensions(self) -> list:
        """[(oid: str, critical: bool, value: DerOctetString)] — GetX509Extensions()."""

    def _get_extension_oids(self, critical: bool):
        extensions = self._get_x509_extensions()
        if extensions is None:
            return None
        return {oid for oid, is_critical, _ in extensions if is_critical == critical}

    def get_critical_extension_oids(self):
        return self._get_extension_oids(True)

    def get_non_critical_extension_oids(self):
        return self._get_extension_oids(False)

    def get_extension_value(self, oid):
        extensions = self._get_x509_extensions() or []
        wanted = oid.id if hasattr(oid, "id") else str(oid)
        for ext_oid, _, value in extensions:
            if ext_oid == wanted:
                return value
        return None
