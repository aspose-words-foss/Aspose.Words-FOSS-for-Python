"""Org.BouncyCastle.Asn1.DerSequence."""
from __future__ import annotations

from org_bouncycastle.asn1sequence import Asn1Sequence


class DerSequence(Asn1Sequence):

    def __init__(self, *elements) -> None:
        """DerSequence(), DerSequence(Asn1Encodable), DerSequence(params Asn1Encodable[]),
        DerSequence(Asn1EncodableVector)."""
        if len(elements) == 1 and isinstance(elements[0], (list, tuple)):
            elements = elements[0]
        super().__init__(elements)

    @staticmethod
    def from_vector(vector) -> "DerSequence":
        return DerSequence(list(vector))


DerSequence.empty = DerSequence()
