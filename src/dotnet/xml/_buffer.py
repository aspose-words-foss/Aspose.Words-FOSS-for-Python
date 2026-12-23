from __future__ import annotations

from array import array

from dotnet.xml._chars import ATTR_VALUE, CHAR_DATA, NC_NAME, NC_START_NAME, PROPERTIES, TEXT, WHITESPACE
from dotnet.xml._input import BadBytes, SurrogateCode
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import OverflowException
    from dotnet.exceptions import XmlException
    from dotnet.xml import _messages
else:
    OverflowException = _lazy_import(globals(), 'OverflowException', 'dotnet.exceptions', 'OverflowException')
    XmlException = _lazy_import(globals(), 'XmlException', 'dotnet.exceptions', 'XmlException')
    _messages = _lazy_import(globals(), '_messages', 'dotnet.xml', '_messages')

NUL = "\0"


class _Stop(Exception):

    def __init__(self, error: XmlException) -> None:
        super().__init__()
        self.error = error


def _units(text: str) -> str:
    if text.isascii() or max(text) < "\U00010000":
        return text
    data = array("H")
    data.frombytes(text.encode("utf-16-le", "surrogatepass"))
    return "".join(map(chr, data))


def _prop(ch: str) -> int:
    return PROPERTIES[ord(ch)] if ch else 0


def is_ws(ch: str) -> bool:
    return bool(_prop(ch) & WHITESPACE)


def is_start(ch: str) -> bool:
    return bool(_prop(ch) & NC_START_NAME)


def is_name(ch: str) -> bool:
    return bool(_prop(ch) & NC_NAME)


def is_text(ch: str) -> bool:
    return bool(_prop(ch) & TEXT)


def is_attr(ch: str) -> bool:
    return bool(_prop(ch) & ATTR_VALUE)


def is_char_data(ch: str) -> bool:
    return bool(_prop(ch) & CHAR_DATA)


def is_high(ch: str) -> bool:
    return "\ud800" <= ch <= "\udbff"


def is_low(ch: str) -> bool:
    return "\udc00" <= ch <= "\udfff"


def char_args(ch: str, nxt: str) -> list[str]:
    if is_high(ch) and nxt != NUL:
        combined = ((ord(ch) - 0xD800) << 10) + (ord(nxt) - 0xDC00) + 0x10000
        return [chr(combined), f"0x{combined:02X}"]
    return ["." if ch == NUL else ch, f"0x{ord(ch):02X}"]


class Buffer:

    def __init__(self, text: str, more, line: int, col: int, *, namespaces: bool, normalize: bool) -> None:
        self.s = _units(text)
        self.used = len(self.s)
        self._more = more
        self.eof = False
        self.pos = 0
        self.line = line
        self.line_start = -col
        self.namespaces = namespaces
        self.normalize = normalize
        self.source: str | None = ""
        self.pi_line = 0
        self.pi_col = 0

    def begin_pi(self, target: str) -> None:
        pass

    def at(self, i: int) -> str:
        return self.s[i] if 0 <= i < self.used else NUL

    @property
    def line_pos(self) -> int:
        return self.pos - self.line_start

    def read_data(self) -> int:
        if self.eof:
            return 0
        try:
            text = self._more()
        except SurrogateCode:
            self.fail_bare(_messages.XML_INVALID_CHAR_IN_THIS_ENCODING)
        except BadBytes:
            self.fail_at(self.used, _messages.XML_INVALID_CHAR_IN_THIS_ENCODING)
        if not text:
            self.eof = True
            return 0
        text = _units(text)
        self.s += text
        self.used = len(self.s)
        return len(text)

    def new_line(self, pos: int) -> None:
        self.line += 1
        self.line_start = pos - 1

    def fail(self, message: str, line: int | None = None, col: int | None = None,
             inner: Exception | None = None) -> None:
        if line is None:
            line, col = self.line, self.line_pos
        raise _Stop(XmlException(message, inner, line, col, self.source))

    def fail_at(self, pos: int, message: str) -> None:
        self.pos = pos
        self.fail(message)

    def fail_bare(self, message: str) -> None:
        raise _Stop(XmlException(message, None, 0, 0, self.source))

    def invalid_char(self, pos: int) -> None:
        args = char_args(self.at(pos), self.at(pos + 1) if pos + 1 < self.used else NUL)
        self.fail_at(pos, _messages.XML_INVALID_CHARACTER.format(*args))

    def bad_name_char(self, pos: int, args: list[str] | None = None) -> None:
        if args is None:
            args = char_args(self.at(pos), self.at(pos + 1) if pos + 1 < self.used else NUL)
        self.fail_at(pos, _messages.XML_BAD_NAME_CHAR.format(*args))

    def unexpected_token_text(self) -> str | None:
        if self.pos >= self.used:
            return None
        if is_name(self.at(self.pos)):
            end = self.pos + 1
            while is_name(self.at(end)):
                end += 1
            return self.s[self.pos:end]
        return self.s[self.pos]

    def unexpected(self, pos: int, first: str, second: str | None = None) -> None:
        self.pos = pos
        token = self.unexpected_token_text()
        if token is None:
            self.fail(_messages.XML_UNEXPECTED_EOF1)
        if second is not None:
            self.fail(_messages.XML_UNEXPECTED_TOKENS2.format(token, first, second))
        self.fail(_messages.XML_UNEXPECTED_TOKEN_EX.format(token, first))

    def expecting_whitespace(self, pos: int) -> None:
        self.pos = pos
        token = self.unexpected_token_text()
        if token is None:
            self.fail_at(pos, _messages.XML_UNEXPECTED_EOF1)
        self.fail_at(pos, _messages.XML_EXPECTING_WHITE_SPACE.format(token))

    def qname(self, start: int, is_qname: bool) -> tuple[int, int]:
        colon = -1
        pos = start
        while True:
            ch = self.at(pos)
            if is_start(ch):
                pos += 1
            else:
                if pos + 1 >= self.used:
                    if self.read_data():
                        continue
                    self.fail_at(pos, _messages.XML_UNEXPECTED_EOF.format("Name"))
                if ch != ":" or self.namespaces:
                    args = char_args(ch, self.at(pos + 1) if pos + 1 < self.used else NUL)
                    self.fail_at(pos, _messages.XML_BAD_START_NAME_CHAR.format(*args))
            while True:
                while is_name(self.at(pos)):
                    pos += 1
                ch = self.at(pos)
                if ch == ":":
                    if self.namespaces:
                        if colon != -1 or not is_qname:
                            self.bad_name_char(pos, [":", "0x3A"])
                        colon = pos
                        pos += 1
                        break
                    colon = pos
                    pos += 1
                    continue
                if pos >= self.used:
                    if self.read_data():
                        continue
                    self.fail_at(pos, _messages.XML_UNEXPECTED_EOF.format("Name"))
                return pos, colon

    def name(self, start: int) -> int:
        return self.qname(start, False)[0]

    def entity_name(self) -> str:
        try:
            end = self.name(self.pos)
        except _Stop:
            self.fail(_messages.XML_ERROR_PARSING_ENTITY_NAME)
        if self.at(end) != ";":
            self.fail(_messages.XML_ERROR_PARSING_ENTITY_NAME)
        name = self.s[self.pos:end]
        self.pos = end + 1
        return name

    def numeric_ref(self) -> int:
        while True:
            start = self.pos
            pos = start + 2
            value = 0
            if self.at(pos) == "x":
                pos += 1
                digits = pos
                message = _messages.XML_BAD_HEX_ENTITY
                while self.at(pos) in "0123456789abcdefABCDEF" and pos < self.used:
                    value = value * 16 + int(self.at(pos), 16)
                    if value > 0x7FFFFFFF:
                        self.pos = pos
                        self.fail(_messages.XML_CHAR_ENTITY_OVERFLOW, inner=OverflowException())
                    pos += 1
            elif pos < self.used:
                digits = pos
                message = _messages.XML_BAD_DECIMAL_ENTITY
                while "0" <= self.at(pos) <= "9" and pos < self.used:
                    value = value * 10 + ord(self.at(pos)) - 48
                    if value > 0x7FFFFFFF:
                        self.pos = pos
                        self.fail(_messages.XML_CHAR_ENTITY_OVERFLOW, inner=OverflowException())
                    pos += 1
            else:
                if self.read_data() == 0:
                    self.fail(_messages.XML_UNEXPECTED_EOF.format(""))
                continue
            if self.at(pos) != ";" or digits == pos:
                if pos >= self.used:
                    if self.read_data() == 0:
                        self.fail(_messages.XML_UNEXPECTED_EOF.format(""))
                    continue
                self.fail_at(pos, message)
            if value <= 0xFFFF:
                if not is_char_data(chr(value)) and self.normalize:
                    self.fail_at(start + 3 if self.at(start + 2) == "x" else start + 2,
                                 _messages.XML_INVALID_CHARACTER.format(*char_args(chr(value), NUL)))
            elif self.normalize:
                value -= 0x10000
                high, low = chr(0xD800 + (value >> 10) % 0x10000 % 0x10000), chr(0xDC00 + (value & 0x3FF))
                if not (is_high(high) and is_low(low)):
                    self.fail_at(start + 3 if self.at(start + 2) == "x" else start + 2,
                                 _messages.XML_INVALID_CHARACTER.format(*char_args(high, low)))
            return pos + 1

    def named_ref(self) -> int:
        while True:
            pos = self.pos + 1
            for name in ("amp;", "apos;", "quot;", "lt;", "gt;"):
                if self.s.startswith(name, pos):
                    return pos + len(name)
                if name.startswith(self.s[pos:self.used]) and self.used - pos < len(name):
                    if self.read_data() == 0:
                        return -1
                    break
            else:
                return -1

    def eat_whitespace(self) -> int:
        pos = self.pos
        count = 0
        while True:
            ch = self.at(pos)
            if ch == "\n" and pos < self.used:
                pos += 1
                self.new_line(pos)
                continue
            if ch == "\r" and pos < self.used:
                if self.at(pos + 1) == "\n":
                    pos += 2
                elif pos + 1 < self.used or self.eof:
                    pos += 1
                else:
                    count += pos - self.pos
                    self.pos = pos
                    if self.read_data() == 0:
                        return count
                    pos = self.pos
                    continue
                self.new_line(pos)
                continue
            if ch in "\t " and pos < self.used:
                pos += 1
                continue
            count += pos - self.pos
            self.pos = pos
            if pos >= self.used:
                if self.read_data() == 0:
                    return count
                continue
            return count

    def pi(self) -> None:
        self.pi_line, self.pi_col = self.line, self.line_pos
        end = self.name(self.pos)
        target = self.s[self.pos:end]
        if target.lower() == "xml":
            self.fail(_messages.XML_XML_DECL_NOT_FIRST.format(target) if target == "xml"
                      else _messages.XML_INVALID_PINAME.format(target))
        self.begin_pi(target)
        self.pos = end
        ch = self.at(self.pos)
        if self.eat_whitespace() == 0:
            if self.used - self.pos < 2:
                self.read_data()
            if ch != "?" or self.at(self.pos + 1) != ">":
                self.bad_name_char(self.pos)
        if self.used - self.pos < 2:
            if self.read_data() == 0:
                self.fail_at(self.used, _messages.XML_UNEXPECTED_EOF.format("PI"))
        pos = self.pos
        while True:
            ch = self.at(pos)
            while is_text(ch) and ch != "?" and pos < self.used:
                pos += 1
                ch = self.at(pos)
            if pos < self.used:
                if ch == "?":
                    if self.at(pos + 1) == ">":
                        self.pos = pos + 2
                        return
                    if pos + 1 < self.used:
                        pos += 1
                        continue
                elif ch == "\n":
                    pos += 1
                    self.new_line(pos)
                    continue
                elif ch == "\r":
                    if self.at(pos + 1) == "\n":
                        pos += 2
                        self.new_line(pos)
                        continue
                    if pos + 1 < self.used or self.eof:
                        pos += 1
                        self.new_line(pos)
                        continue
                elif ch in "<&]\t":
                    pos += 1
                    continue
                else:
                    if is_high(ch):
                        if pos + 1 < self.used:
                            if is_low(self.at(pos + 1)):
                                pos += 2
                                continue
                            self.invalid_char(pos + 1)
                    else:
                        self.invalid_char(pos)
            self.pos = pos
            if self.used - self.pos < 2:
                if self.read_data() == 0 and self.used - self.pos < 2:
                    self.fail_at(self.used, _messages.XML_UNEXPECTED_EOF.format("PI"))
            pos = self.pos

    def cdata_or_comment(self, comment: bool) -> None:
        stop = "-" if comment else "]"
        kind = "Comment" if comment else "CDATA"
        if self.used - self.pos < 3:
            if self.read_data() == 0 and self.used - self.pos < 3:
                self.fail(_messages.XML_UNEXPECTED_EOF.format(kind))
        pos = self.pos
        while True:
            ch = self.at(pos)
            while is_text(ch) and ch != stop and pos < self.used:
                pos += 1
                ch = self.at(pos)
            partial = False
            if ch == stop and pos < self.used:
                if self.at(pos + 1) == stop:
                    if self.at(pos + 2) == ">":
                        self.pos = pos + 3
                        return
                    if pos + 2 >= self.used:
                        partial = True
                    elif comment:
                        self.fail_at(pos, _messages.XML_INVALID_COMMENT_CHARS)
                elif pos + 1 >= self.used:
                    partial = True
                if not partial:
                    pos += 1
                    continue
            elif pos < self.used:
                if ch == "\n":
                    pos += 1
                    self.new_line(pos)
                    continue
                if ch == "\r":
                    if self.at(pos + 1) == "\n":
                        pos += 2
                        self.new_line(pos)
                        continue
                    if pos + 1 < self.used or self.eof:
                        pos += 1
                        self.new_line(pos)
                        continue
                    partial = True
                elif ch in "<&]\t":
                    pos += 1
                    continue
                else:
                    if is_high(ch):
                        if pos + 1 >= self.used:
                            partial = True
                        elif is_low(self.at(pos + 1)):
                            pos += 2
                            continue
                        else:
                            self.invalid_char(pos + 1)
                    else:
                        self.invalid_char(pos)
            self.pos = pos
            if self.used - self.pos < 3:
                if self.read_data() == 0 and self.used - self.pos < 3:
                    self.fail(_messages.XML_UNEXPECTED_EOF.format(kind))
            pos = self.pos
