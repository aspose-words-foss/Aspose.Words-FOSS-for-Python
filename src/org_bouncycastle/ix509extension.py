"""Org.BouncyCastle.X509.IX509Extension."""
from __future__ import annotations

import abc


class IX509Extension(abc.ABC):

    @abc.abstractmethod
    def get_critical_extension_oids(self):
        """GetCriticalExtensionOids() -> ISet of string OIDs."""

    @abc.abstractmethod
    def get_non_critical_extension_oids(self):
        """GetNonCriticalExtensionOids() -> ISet of string OIDs."""

    @abc.abstractmethod
    def get_extension_value(self, oid):
        """GetExtensionValue(DerObjectIdentifier oid) -> Asn1OctetString or None."""
