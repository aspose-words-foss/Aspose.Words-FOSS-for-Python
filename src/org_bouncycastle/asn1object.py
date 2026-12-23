"""Org.BouncyCastle.Asn1.Asn1Object."""
from __future__ import annotations

import abc

from org_bouncycastle.asn1encodable import Asn1Encodable


def encode_length(length: int) -> bytes:
    if length < 0x80:
        return bytes([length])
    body = length.to_bytes((length.bit_length() + 7) // 8, "big")
    return bytes([0x80 | len(body)]) + body


def encode_tlv(tag: int, content: bytes) -> bytes:
    if tag < 0x1F or (tag & 0x1F) != 0x1F:
        head = bytes([tag & 0xFF]) if tag <= 0xFF else _high_tag(tag)
    else:
        head = bytes([tag])
    return head + encode_length(len(content)) + content


def _high_tag(tag: int) -> bytes:
    flags, number = tag >> 16, tag & 0xFFFF
    out = [number & 0x7F]
    number >>= 7
    while number:
        out.append(0x80 | (number & 0x7F))
        number >>= 7
    return bytes([flags | 0x1F]) + bytes(reversed(out))


class Asn1Object(Asn1Encodable):

    def to_asn1_object(self) -> "Asn1Object":
        return self

    @staticmethod
    def from_byte_array(data) -> "Asn1Object":
        from org_bouncycastle.asn1inputstream import Asn1InputStream
        stream = Asn1InputStream(bytes(data))
        result = stream.read_object()
        if stream._remaining() != 0:
            raise OSError("extra data found after object")
        return result

    @abc.abstractmethod
    def _encode(self) -> bytes:
        """The full DER encoding of the object."""

    def _asn1_equals(self, other: "Asn1Object") -> bool:
        return type(self) is type(other) and self._encode() == other._encode()

    def _asn1_hash_code(self) -> int:
        return hash(self._encode()) & 0x7FFFFFFF
