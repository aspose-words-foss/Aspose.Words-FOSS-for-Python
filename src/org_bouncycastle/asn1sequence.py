"""Org.BouncyCastle.Asn1.Asn1Sequence."""
from __future__ import annotations

from org_bouncycastle.asn1object import Asn1Object
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle.asn1object import encode_tlv
else:
    encode_tlv = _lazy_import(globals(), 'encode_tlv', 'org_bouncycastle.asn1object', 'encode_tlv')


class Asn1Sequence(Asn1Object):

    def __init__(self, elements=()) -> None:
        self._seq = [e for e in elements]

    @staticmethod
    def get_instance(obj) -> "Asn1Sequence":
        from org_bouncycastle.iasn1convertible import IAsn1Convertible
        if obj is None or isinstance(obj, Asn1Sequence):
            return obj
        if isinstance(obj, (bytes, bytearray)):
            return Asn1Sequence.get_instance(Asn1Object.from_byte_array(obj))
        if isinstance(obj, IAsn1Convertible):
            converted = obj.to_asn1_object()
            if isinstance(converted, Asn1Sequence):
                return converted
        raise ValueError("unknown object in GetInstance: " + type(obj).__name__)

    def __getitem__(self, index: int):
        """this[int index]."""
        if index < 0 or index >= len(self._seq):
            raise IndexError("Index was out of range.")
        return self._seq[index]

    def get_item(self, index: int):
        return self[index]

    @property
    def count(self) -> int:
        return len(self._seq)

    def __len__(self) -> int:
        return len(self._seq)

    def __iter__(self):
        return iter(list(self._seq))

    def get_enumerator(self):
        return iter(list(self._seq))

    def to_array(self) -> list:
        return list(self._seq)

    def _encode(self) -> bytes:
        return encode_tlv(0x30, b"".join(e.to_asn1_object()._encode() for e in self._seq))

    def __str__(self) -> str:
        return "[" + ", ".join(str(e) for e in self._seq) + "]"
