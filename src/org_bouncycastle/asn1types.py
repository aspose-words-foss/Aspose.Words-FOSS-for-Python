"""BouncyCastle ASN.1 types that parsing returns: DerInteger, DerSet, strings and others."""
from __future__ import annotations

from org_bouncycastle.asn1object import Asn1Object
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle.asn1object import encode_tlv
    from org_bouncycastle.asn1sequence import Asn1Sequence
else:
    encode_tlv = _lazy_import(globals(), 'encode_tlv', 'org_bouncycastle.asn1object', 'encode_tlv')
    Asn1Sequence = _lazy_import(globals(), 'Asn1Sequence', 'org_bouncycastle.asn1sequence', 'Asn1Sequence')


class DerInteger(Asn1Object):

    def __init__(self, value) -> None:
        from org_bouncycastle.biginteger import BigInteger
        if isinstance(value, BigInteger):
            self._bytes = bytes(value.to_byte_array())
        elif isinstance(value, int):
            self._bytes = bytes(BigInteger(value).to_byte_array())
        else:
            self._bytes = bytes(value)

    @property
    def value(self):
        from org_bouncycastle.biginteger import BigInteger
        return BigInteger(self._bytes)

    @property
    def positive_value(self):
        from org_bouncycastle.biginteger import BigInteger
        return BigInteger(1, self._bytes)

    def _encode(self) -> bytes:
        return encode_tlv(0x02, self._bytes)

    def __str__(self) -> str:
        return str(self.value)


class DerEnumerated(DerInteger):

    def _encode(self) -> bytes:
        return encode_tlv(0x0A, self._bytes)


class DerBoolean(Asn1Object):

    def __init__(self, value) -> None:
        self._value = bytes([0xFF if value else 0]) if isinstance(value, bool) else bytes(value)

    @property
    def is_true(self) -> bool:
        return self._value[0] != 0

    def _encode(self) -> bytes:
        return encode_tlv(0x01, self._value)

    def __str__(self) -> str:
        return "TRUE" if self.is_true else "FALSE"


class DerNull(Asn1Object):

    def _encode(self) -> bytes:
        return b"\x05\x00"

    def __str__(self) -> str:
        return "NULL"


DerNull.instance = DerNull()


class DerOctetString(Asn1Object):

    def __init__(self, data) -> None:
        self._data = bytes(data)

    def get_octets(self) -> bytearray:
        return bytearray(self._data)

    def _encode(self) -> bytes:
        return encode_tlv(0x04, self._data)

    def __str__(self) -> str:
        return "#" + self._data.hex()


class DerBitString(Asn1Object):

    def __init__(self, data, pad_bits: int = 0) -> None:
        self._data = bytes(data)
        self._pad_bits = pad_bits

    def get_bytes(self) -> bytearray:
        return bytearray(self._data)

    @property
    def pad_bits(self) -> int:
        return self._pad_bits

    def get_octets(self) -> bytearray:
        if self._pad_bits != 0:
            raise RuntimeError("attempt to get non-octet aligned data from BIT STRING")
        return bytearray(self._data)

    def get_string(self) -> str:
        return "#" + self._encode().hex().upper()

    def _encode(self) -> bytes:
        return encode_tlv(0x03, bytes([self._pad_bits]) + self._data)


class Asn1Set(Asn1Object):

    def __init__(self, *elements) -> None:
        """DerSet(), DerSet(Asn1Encodable), DerSet(params Asn1Encodable[]), DerSet(Asn1EncodableVector)."""
        if len(elements) == 1 and isinstance(elements[0], (list, tuple)):
            elements = elements[0]
        self._set = list(elements)

    def __getitem__(self, index: int):
        if index < 0 or index >= len(self._set):
            raise IndexError("Index was out of range.")
        return self._set[index]

    @property
    def count(self) -> int:
        return len(self._set)

    def __len__(self) -> int:
        return len(self._set)

    def __iter__(self):
        return iter(list(self._set))

    @staticmethod
    def get_instance(obj) -> "Asn1Set":
        if obj is None or isinstance(obj, Asn1Set):
            return obj
        converted = obj.to_asn1_object()
        if isinstance(converted, Asn1Set):
            return converted
        raise ValueError("unknown object in GetInstance: " + type(obj).__name__)

    def _encode(self) -> bytes:
        return encode_tlv(0x31, b"".join(e.to_asn1_object()._encode() for e in self._set))


class DerSet(Asn1Set):
    pass


class DerStringBase(Asn1Object):
    """IAsn1String: GetString()."""
    TAG = 0
    CODEC = "latin-1"

    def __init__(self, value) -> None:
        if isinstance(value, str):
            self._raw = value.encode(self.CODEC)
        else:
            self._raw = bytes(value)

    def get_string(self) -> str:
        return self._raw.decode(self.CODEC)

    def get_octets(self) -> bytearray:
        return bytearray(self._raw)

    def _encode(self) -> bytes:
        return encode_tlv(self.TAG, self._raw)

    def __str__(self) -> str:
        return self.get_string()


class DerUtf8String(DerStringBase):
    TAG, CODEC = 0x0C, "utf-8"


class DerNumericString(DerStringBase):
    TAG = 0x12


class DerPrintableString(DerStringBase):
    TAG = 0x13


class DerT61String(DerStringBase):
    TAG = 0x14


class DerVideotexString(DerStringBase):
    TAG = 0x15


class DerIA5String(DerStringBase):
    TAG = 0x16


class DerGraphicString(DerStringBase):
    TAG = 0x19


class DerVisibleString(DerStringBase):
    TAG = 0x1A


class DerGeneralString(DerStringBase):
    TAG = 0x1B


class DerUniversalString(DerStringBase):
    TAG, CODEC = 0x1C, "utf-32-be"

    def get_string(self) -> str:
        return "#" + self._encode().hex()


class DerBmpString(DerStringBase):
    TAG, CODEC = 0x1E, "utf-16-be"


class DerUtcTime(DerStringBase):
    TAG = 0x17

    @property
    def time_string(self) -> str:
        return self.get_string()


class DerGeneralizedTime(DerStringBase):
    TAG = 0x18

    @property
    def time_string(self) -> str:
        return self.get_string()


class DerTaggedObject(Asn1Object):
    """[n] EXPLICIT or IMPLICIT: the content is stored as-is and parsed on request."""

    def __init__(self, explicitly: bool, tag_no: int, content: bytes, constructed: bool = True,
                 tag_class: int = 0x80) -> None:
        self._explicit = explicitly
        self._tag_no = tag_no
        self._content = bytes(content)
        self._constructed = constructed
        self._tag_class = tag_class

    @property
    def tag_no(self) -> int:
        return self._tag_no

    @property
    def is_explicit(self) -> bool:
        return self._explicit

    def is_empty(self) -> bool:
        return len(self._content) == 0

    def get_object(self) -> Asn1Object:
        """The explicitly tagged object — the first object of the content."""
        return Asn1Object.from_byte_array(self._content)

    def get_content_octets(self) -> bytes:
        """The content of [n] IMPLICIT OCTET STRING, joined if it is split BER-style."""
        if not self._constructed:
            return self._content
        from org_bouncycastle.asn1inputstream import Asn1InputStream
        return b"".join(bytes(part.get_octets()) for part in Asn1InputStream._read_all(self._content))

    def get_implicit_sequence(self) -> Asn1Sequence:
        from org_bouncycastle.asn1inputstream import Asn1InputStream
        return Asn1Sequence(Asn1InputStream._read_all(self._content))

    def get_implicit_set(self) -> Asn1Set:
        from org_bouncycastle.asn1inputstream import Asn1InputStream
        return Asn1Set(list(Asn1InputStream._read_all(self._content)))

    def _encode(self) -> bytes:
        first = self._tag_class | (0x20 if self._constructed else 0)
        if self._tag_no < 0x1F:
            head = bytes([first | self._tag_no])
        else:
            chunk, n = [self._tag_no & 0x7F], self._tag_no >> 7
            while n:
                chunk.append(0x80 | (n & 0x7F))
                n >>= 7
            head = bytes([first | 0x1F]) + bytes(reversed(chunk))
        from org_bouncycastle.asn1object import encode_length
        return head + encode_length(len(self._content)) + self._content

    def __str__(self) -> str:
        return f"[{self._tag_no}]#{self._content.hex()}"


class DerUnknownTag(Asn1Object):

    def __init__(self, tag: int, data: bytes) -> None:
        self._tag = tag
        self._data = bytes(data)

    def _encode(self) -> bytes:
        return encode_tlv(self._tag, self._data)
