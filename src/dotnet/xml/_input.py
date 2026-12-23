from __future__ import annotations

import codecs
import re

from dotnet.encoding import UTF32Encoding
from dotnet.exceptions import ArgumentException, NotSupportedException
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.encoding import TextReader
    from dotnet.encoding import UTF8Encoding
    from dotnet.encoding import UnicodeEncoding
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    TextReader = _lazy_import(globals(), 'TextReader', 'dotnet.encoding', 'TextReader')
    UTF8Encoding = _lazy_import(globals(), 'UTF8Encoding', 'dotnet.encoding', 'UTF8Encoding')
    UnicodeEncoding = _lazy_import(globals(), 'UnicodeEncoding', 'dotnet.encoding', 'UnicodeEncoding')

BLOCK = 1 << 16
DECL_LIMIT = 1 << 14
UNICODE_NAMES = ("ucs-2", "utf-16", "iso-10646-ucs-2", "ucs-4")
_DECL = re.compile(r"<\?xml[ \t\r\n]")
_ENCODING = re.compile(r"[ \t\r\n]encoding[ \t\r\n]*=[ \t\r\n]*(['\"])(.*?)\1", re.S)
_SURROGATE = re.compile("[\ud800-\udfff]")


class BadBytes(Exception):
    pass


class SurrogateCode(BadBytes):
    pass


class UnsupportedEbcdic(Exception):
    pass


class Ucs4Encoding(UTF32Encoding):

    def __init__(self, web_name: str, big_endian: bool) -> None:
        super().__init__(big_endian, True, True)
        self._ucs4_name = web_name

    @property
    def web_name(self) -> str:
        return self._ucs4_name


UCS4_1234 = "ucs-4 (Bigendian)"
UCS4_4321 = "ucs-4"
UCS4_2143 = "ucs-4 (order 2143)"
UCS4_3412 = "ucs-4 (order 3412)"
_ORDERS = {UCS4_2143: (1, 0, 3, 2), UCS4_3412: (2, 3, 0, 1)}


def _latin_1(data: bytes, errors: str, final: bool) -> tuple[str, int]:
    return codecs.latin_1_decode(data, errors)


def _reorder(order: tuple[int, int, int, int]):
    def decode(data: bytes, errors: str, final: bool) -> tuple[str, int]:
        size = len(data) - len(data) % 4
        swapped = bytearray(size)
        for i in range(4):
            swapped[i::4] = data[order[i]:size:4]
        return codecs.utf_32_be_decode(bytes(swapped), errors, final)
    return decode


class Failure:

    NO_BOM = "bom"


_CODECS = {"utf-8": "utf-8", "utf-16": "utf-16-le", "utf-16BE": "utf-16-be", "utf-32": "utf-32-le", "utf-32BE": "utf-32-be",
           UCS4_4321: "utf-32-le", UCS4_1234: "utf-32-be"}


def _python(web_name: str):
    if web_name == "utf-8":
        return codecs.utf_8_decode, "strict"
    if web_name == "utf-16":
        return codecs.utf_16_le_decode, "surrogatepass"
    if web_name == "utf-16BE":
        return codecs.utf_16_be_decode, "surrogatepass"
    if web_name in ("utf-32", UCS4_4321):
        return codecs.utf_32_le_decode, "strict"
    if web_name in ("utf-32BE", UCS4_1234):
        return codecs.utf_32_be_decode, "strict"
    if web_name in _ORDERS:
        return _reorder(_ORDERS[web_name]), "strict"
    if web_name == "iso-8859-1":
        return _latin_1, "strict"
    return None, None


def pairs(text: str) -> str:
    if _SURROGATE.search(text) is None:
        return text
    return text.encode("utf-16-le", "surrogatepass").decode("utf-16-le", "surrogatepass")


class _Decoder:

    def __init__(self, encoding: Encoding, own: bool) -> None:
        web_name = encoding.web_name
        self.decode, self.errors = _python(web_name) if own or web_name == "iso-8859-1" else (None, None)
        self.dotnet = None if self.decode is not None else encoding.get_decoder()
        self.ucs4 = isinstance(encoding, Ucs4Encoding)

    def run(self, data: bytes, final: bool) -> tuple[str, int, bool]:
        if self.dotnet is not None:
            n = self.dotnet.get_char_count(data, 0, len(data), final)
            chars = [""] * n
            self.dotnet.get_chars(data, 0, len(data), chars, 0, final)
            return pairs("".join(chars)), len(data), False
        try:
            text, used = self.decode(data, self.errors, final)
            return text, used, False
        except UnicodeDecodeError as e:
            if self.ucs4 and "surrogate" in e.reason:
                raise SurrogateCode() from None
            text, used = self.decode(data[:e.start], self.errors, False)
            if final and e.reason in ("truncated data", "unexpected end of data"):
                return text, len(data), False
            return text, used, True


def _decl_done(head: str) -> bool:
    if len(head) < 6:
        return not "<?xml ".startswith(head) and not head.startswith("<?xml")
    return _DECL.match(head) is None or "?>" in head


def _detect(head: bytes) -> tuple[Encoding | None, int]:
    if len(head) < 2:
        return None, 0
    first = head[0] << 8 | head[1]
    second = (head[2] << 8 | head[3]) if len(head) >= 4 else 0
    if first == 0x0000:
        if second == 0xFEFF:
            return Ucs4Encoding(UCS4_1234, True), 4
        if second == 0x003C:
            return Ucs4Encoding(UCS4_1234, True), 0
        if second == 0xFFFE:
            return Ucs4Encoding(UCS4_2143, True), 4
        if second == 0x3C00:
            return Ucs4Encoding(UCS4_2143, True), 0
    elif first == 0xFEFF:
        if second == 0x0000:
            return Ucs4Encoding(UCS4_3412, True), 4
        return UnicodeEncoding(True, True), 2
    elif first == 0xFFFE:
        if second == 0x0000:
            return Ucs4Encoding(UCS4_4321, False), 4
        return UnicodeEncoding(False, True), 2
    elif first == 0x3C00:
        if second == 0x0000:
            return Ucs4Encoding(UCS4_4321, False), 0
        return UnicodeEncoding(False, True), 0
    elif first == 0x003C:
        if second == 0x0000:
            return Ucs4Encoding(UCS4_3412, True), 0
        return UnicodeEncoding(True, True), 0
    elif first == 0xEFBB and (second & 0xFF00) == 0xBF00:
        return UTF8Encoding(True, True), 3
    elif first == 0x4C6F and second == 0xA794:
        raise UnsupportedEbcdic()
    return None, 0


def _declared(name: str, current: Encoding | None) -> tuple[Encoding | None, str | None, bool]:
    if name.lower() in UNICODE_NAMES:
        if current is not None and current.web_name in ("utf-16", "utf-16BE") or name.lower() == "ucs-4":
            return current, None, True
        return current, Failure.NO_BOM, True
    if name.lower() == "utf-8":
        return UTF8Encoding(True, True), None, True
    try:
        return Encoding.get_encoding(name), None, False
    except (ArgumentException, NotSupportedException) as e:
        return None, e, False


class StreamInput:

    def __init__(self, stream) -> None:
        self.stream = stream
        self.detected: Encoding | None = None
        self.encoding: Encoding | None = None
        self.failure: str | Exception | None = None
        self.failed_name = ""
        self._decoder: _Decoder | None = None
        self._bytes = b""
        self._eof = False
        self._bad = False
        self._started = False
        self._queue: list[str] = []

    def _more(self) -> bool:
        if self._eof:
            return False
        data = self.stream.read(BLOCK)
        if not data:
            self._eof = True
            return False
        self._bytes += bytes(data)
        return True

    def _start(self) -> str:
        while len(self._bytes) < 4 and self._more():
            pass
        detected, skip = _detect(self._bytes[:4])
        if detected is None and self._bytes.startswith(b"\xef\xbb\xbf"):
            skip = 3
        self._bytes = self._bytes[skip:]
        decl = ""
        if detected is None:
            while True:
                head = self._bytes[:DECL_LIMIT].decode("latin-1")
                if _decl_done(head) or len(self._bytes) >= DECL_LIMIT or not self._more():
                    break
            if _DECL.match(head):
                end = head.find("?>")
                if end >= 0:
                    decl = head[:end + 2]
        else:
            self.encoding = detected
            prefix_decoder = _Decoder(detected, True)
            while True:
                head, used, _ = prefix_decoder.run(self._bytes[:DECL_LIMIT], False)
                if _decl_done(head) or len(self._bytes) >= DECL_LIMIT or not self._more():
                    break
            if _DECL.match(head) and head.find("?>") >= 0:
                decl = head[:head.find("?>") + 2]
        current = detected
        own = True
        self.detected = detected
        if decl:
            found = _ENCODING.search(decl)
            if found:
                chosen, failure, chosen_own = _declared(found.group(2), current)
                if failure is not None:
                    self.failure = failure
                    self.failed_name = found.group(2)
                elif chosen is not None and (current is None or chosen.web_name != current.web_name):
                    current, own = chosen, chosen_own
        if detected is None:
            consumed = len(decl)
        else:
            consumed = len(decl.encode(_CODECS.get(detected.web_name, "utf-32-be"), "surrogatepass"))
        if current is None:
            current = UTF8Encoding(True, True)
        self.encoding = current
        self._bytes = self._bytes[consumed:]
        self._decoder = _Decoder(current, own)
        return decl

    def read(self) -> str:
        if self._queue:
            return self._queue.pop(0)
        if self._bad:
            raise BadBytes()
        if not self._started:
            self._started = True
            decl = self._start()
            if decl:
                return decl
        return self._decode_block()

    def _decode_block(self) -> str:
        while True:
            if not self._bytes and not self._more():
                return ""
            text, used, bad = self._decoder.run(self._bytes, self._eof)
            if text and self._decoder.errors == "surrogatepass" and "\ud800" <= text[-1] <= "\udbff" and not bad \
                    and not self._eof:
                text = text[:-1]
                used -= 2
            self._bytes = self._bytes[used:]
            if bad:
                self._bad = True
                if text:
                    return pairs(text) if self._decoder.errors == "surrogatepass" else text
                raise BadBytes()
            if text:
                return text
            if self._eof:
                return ""
            self._more()

    def check(self, name: str) -> str | None:
        return _declared(name, self.detected)[1]

    def prime(self) -> None:
        if not self._started:
            self._started = True
            decl = self._start()
            self._queue = [decl] if decl else []
            if self._decoder.ucs4:
                text = self._decode_block()
                if text:
                    self._queue.append(text)

    def close(self) -> None:
        self.stream.close()


class TextInput:

    def __init__(self, reader) -> None:
        self.reader = reader
        self.encoding: Encoding | None = Encoding.unicode
        self.failure = None
        self.failed_name = ""
        self._held = ""
        self._dotnet = isinstance(reader, TextReader)

    def read(self) -> str:
        if self._dotnet:
            buffer = [""] * BLOCK
            count = self.reader.read(buffer, 0, BLOCK)
            text = "".join(buffer[:count])
        else:
            text = self.reader.read(BLOCK)
        if not text:
            text, self._held = self._held, ""
            return text
        text = self._held + text
        self._held = ""
        if "\ud800" <= text[-1] <= "\udbff":
            self._held, text = text[-1], text[:-1]
        return pairs(text)

    def check(self, name: str) -> str | None:
        return None

    def close(self) -> None:
        self.reader.close()


class StringInput:

    def __init__(self, text: str) -> None:
        self._text = text
        self._at = 0
        self.encoding: Encoding | None = Encoding.unicode
        self.failure = None
        self.failed_name = ""

    def read(self) -> str:
        at = self._at
        self._at = at + BLOCK
        return self._text[at:at + BLOCK]

    def check(self, name: str) -> str | None:
        return None

    def close(self) -> None:
        pass
