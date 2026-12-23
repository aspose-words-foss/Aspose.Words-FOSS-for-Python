"""Org.BouncyCastle.Asn1.IAsn1Convertible."""
from __future__ import annotations

import abc


class IAsn1Convertible(abc.ABC):

    @abc.abstractmethod
    def to_asn1_object(self):
        """ToAsn1Object() -> Asn1Object."""
