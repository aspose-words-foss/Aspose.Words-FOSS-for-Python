"""Org.BouncyCastle.Asn1.Asn1Encodable."""
from __future__ import annotations

import abc

from org_bouncycastle.iasn1convertible import IAsn1Convertible


class Asn1Encodable(IAsn1Convertible):
    Der = "DER"
    Ber = "BER"

    @abc.abstractmethod
    def to_asn1_object(self):
        """ToAsn1Object() -> Asn1Object."""

    def get_encoded(self, encoding: str | None = None) -> bytearray:
        """GetEncoded() / GetEncoded(string encoding): the full encoding — tag, length, value."""
        return bytearray(self.to_asn1_object()._encode())

    def get_der_encoded(self) -> bytearray:
        try:
            return self.get_encoded(Asn1Encodable.Der)
        except Exception:
            return None

    def equals(self, obj) -> bool:
        if obj is self:
            return True
        if not isinstance(obj, IAsn1Convertible):
            return False
        return self.to_asn1_object()._asn1_equals(obj.to_asn1_object())

    def __eq__(self, obj) -> bool:
        return self.equals(obj)

    def get_hash_code(self) -> int:
        return self.to_asn1_object()._asn1_hash_code()

    def __hash__(self) -> int:
        return self.get_hash_code()
