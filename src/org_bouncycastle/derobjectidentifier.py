"""Org.BouncyCastle.Asn1.DerObjectIdentifier."""
from __future__ import annotations

import re

from org_bouncycastle.asn1object import Asn1Object
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle.asn1object import encode_tlv
else:
    encode_tlv = _lazy_import(globals(), 'encode_tlv', 'org_bouncycastle.asn1object', 'encode_tlv')

_VALID = re.compile(r"^[0-2](\.(0|[1-9][0-9]*))+$")


class DerObjectIdentifier(Asn1Object):

    def __init__(self, identifier: str) -> None:
        if identifier is None:
            raise ValueError("Value cannot be null.\nParameter name: identifier")
        if not _VALID.match(identifier) or (identifier[0] in "01" and
                                            int(identifier.split(".")[1]) > 39):
            raise ValueError("string " + identifier + " not an OID")
        self._identifier = identifier

    @staticmethod
    def get_instance(obj) -> "DerObjectIdentifier":
        if obj is None or isinstance(obj, DerObjectIdentifier):
            return obj
        if isinstance(obj, (bytes, bytearray)):
            return DerObjectIdentifier.get_instance(Asn1Object.from_byte_array(obj))
        if hasattr(obj, "to_asn1_object"):
            converted = obj.to_asn1_object()
            if isinstance(converted, DerObjectIdentifier):
                return converted
        raise ValueError("illegal object in GetInstance: " + type(obj).__name__)

    @staticmethod
    def _from_content(content: bytes) -> "DerObjectIdentifier":
        parts, value, first = [], 0, True
        for b in content:
            value = (value << 7) | (b & 0x7F)
            if b & 0x80:
                continue
            if first:
                if value < 40:
                    parts += [0, value]
                elif value < 80:
                    parts += [1, value - 40]
                else:
                    parts += [2, value - 80]
                first = False
            else:
                parts.append(value)
            value = 0
        return DerObjectIdentifier(".".join(str(p) for p in parts))

    @property
    def id(self) -> str:
        return self._identifier

    def branch(self, branch_id: str) -> "DerObjectIdentifier":
        return DerObjectIdentifier(self._identifier + "." + branch_id)

    def on(self, stem: "DerObjectIdentifier") -> bool:
        return self._identifier.startswith(stem.id + ".")

    def _encode(self) -> bytes:
        parts = [int(p) for p in self._identifier.split(".")]
        out = bytearray()
        for i, value in enumerate([parts[0] * 40 + parts[1]] + parts[2:]):
            chunk = [value & 0x7F]
            value >>= 7
            while value:
                chunk.append(0x80 | (value & 0x7F))
                value >>= 7
            out += bytes(reversed(chunk))
        return encode_tlv(0x06, bytes(out))

    def _asn1_equals(self, other) -> bool:
        return isinstance(other, DerObjectIdentifier) and other._identifier == self._identifier

    def _asn1_hash_code(self) -> int:
        return hash(self._identifier) & 0x7FFFFFFF

    def __str__(self) -> str:
        return self._identifier

    def to_string(self) -> str:
        return self._identifier
