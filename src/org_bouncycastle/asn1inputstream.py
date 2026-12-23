"""Org.BouncyCastle.Asn1.Asn1InputStream : FilterStream — DER and BER parsing."""
from __future__ import annotations

import io

from org_bouncycastle.filterstream import FilterStream


class Asn1InputStream(FilterStream):

    def __init__(self, input_stream, limit: int | None = None) -> None:
        """Asn1InputStream(Stream), Asn1InputStream(Stream, int limit), Asn1InputStream(byte[])."""
        if isinstance(input_stream, (bytes, bytearray, memoryview)):
            data = bytes(input_stream)
            input_stream = io.BytesIO(data)
            limit = len(data)
        super().__init__(input_stream)
        self._limit = limit

    def read_object(self):
        """ReadObject(): the next object, or None at the end of the stream."""
        tag = self.s.read(1)
        if not tag:
            return None
        return self._build(tag[0], self.s)

    def _remaining(self) -> int:
        try:
            pos = self.s.tell()
            end = self.s.seek(0, io.SEEK_END)
            self.s.seek(pos)
            return end - pos
        except (OSError, AttributeError):
            return 0

    @staticmethod
    def _read_all(content: bytes) -> list:
        stream = io.BytesIO(content)
        out = []
        while stream.tell() < len(content):
            first = stream.read(1)[0]
            out.append(Asn1InputStream._build(first, stream))
        return out

    @staticmethod
    def _read_exact(stream, n: int) -> bytes:
        data = stream.read(n)
        if len(data) != n:
            raise EOFError("DEF length " + str(n) + " object truncated by " + str(n - len(data)))
        return data

    @staticmethod
    def _build(first: int, stream):
        tag_no = first & 0x1F
        if tag_no == 0x1F:
            tag_no = 0
            while True:
                b = Asn1InputStream._read_exact(stream, 1)[0]
                tag_no = (tag_no << 7) | (b & 0x7F)
                if not b & 0x80:
                    break
        constructed = bool(first & 0x20)
        tag_class = first & 0xC0

        length_byte = Asn1InputStream._read_exact(stream, 1)[0]
        if length_byte == 0x80:
            if not constructed:
                raise OSError("indefinite-length primitive encoding encountered")
            content = Asn1InputStream._read_indefinite(stream)
        else:
            if length_byte & 0x80:
                size = length_byte & 0x7F
                if size > 8:
                    raise OSError("DER length more than 8 bytes: " + str(size))
                length = int.from_bytes(Asn1InputStream._read_exact(stream, size), "big")
            else:
                length = length_byte
            content = Asn1InputStream._read_exact(stream, length)
        return Asn1InputStream._create(tag_class, constructed, tag_no, content)

    @staticmethod
    def _read_indefinite(stream) -> bytes:
        start = stream.tell()
        while True:
            first = Asn1InputStream._read_exact(stream, 1)[0]
            if first == 0:
                if Asn1InputStream._read_exact(stream, 1)[0] != 0:
                    raise OSError("malformed end-of-contents marker")
                end = stream.tell() - 2
                stream.seek(start)
                content = stream.read(end - start)
                stream.seek(end + 2)
                return content
            Asn1InputStream._build(first, stream)

    @staticmethod
    def _create(tag_class: int, constructed: bool, tag_no: int, content: bytes):
        from org_bouncycastle import asn1types as t
        from org_bouncycastle.asn1sequence import Asn1Sequence
        from org_bouncycastle.derobjectidentifier import DerObjectIdentifier
        from org_bouncycastle.dersequence import DerSequence

        if tag_class != 0:
            return t.DerTaggedObject(constructed, tag_no, content, constructed, tag_class)
        if constructed:
            if tag_no == 0x10:
                return DerSequence(Asn1InputStream._read_all(content))
            if tag_no == 0x11:
                return t.DerSet(list(Asn1InputStream._read_all(content)))
            if tag_no in (0x03, 0x04) or tag_no in _STRINGS:
                parts = Asn1InputStream._read_all(content)
                joined = b"".join(bytes(p.get_octets()) if hasattr(p, "get_octets") else p._data
                                  for p in parts)
                return Asn1InputStream._create(0, False, tag_no, joined)
            return t.DerUnknownTag(0x20 | tag_no, content)
        if tag_no == 0x01:
            return t.DerBoolean(content)
        if tag_no == 0x02:
            return t.DerInteger(content)
        if tag_no == 0x03:
            return t.DerBitString(content[1:], content[0] if content else 0)
        if tag_no == 0x04:
            return t.DerOctetString(content)
        if tag_no == 0x05:
            return t.DerNull.instance
        if tag_no == 0x06:
            return DerObjectIdentifier._from_content(content)
        if tag_no == 0x0A:
            return t.DerEnumerated(content)
        if tag_no in _STRINGS:
            return getattr(t, _STRINGS[tag_no])(content)
        return t.DerUnknownTag(tag_no, content)


_STRINGS = {
    0x0C: "DerUtf8String", 0x12: "DerNumericString", 0x13: "DerPrintableString",
    0x14: "DerT61String", 0x15: "DerVideotexString", 0x16: "DerIA5String",
    0x17: "DerUtcTime", 0x18: "DerGeneralizedTime", 0x19: "DerGraphicString",
    0x1A: "DerVisibleString", 0x1B: "DerGeneralString", 0x1C: "DerUniversalString",
    0x1E: "DerBmpString",
}
