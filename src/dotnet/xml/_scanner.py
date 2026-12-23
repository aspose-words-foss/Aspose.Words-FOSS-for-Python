from __future__ import annotations

import re
from collections import deque
from xml.parsers import expat

from dotnet.xml._input import BadBytes
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.xml._input import SurrogateCode
else:
    SurrogateCode = _lazy_import(globals(), 'SurrogateCode', 'dotnet.xml._input', 'SurrogateCode')

ASTRAL = "\U00010000"


def units(text: str) -> int:
    if text.isascii() or max(text) < ASTRAL:
        return len(text)
    return len(text) + sum(1 for c in text if c >= ASTRAL)


def advance(line: int, col: int, cr: bool, text: str) -> tuple[int, int, bool]:
    if not text:
        return line, col, cr
    if "\n" not in text and "\r" not in text:
        return line, col + units(text), False
    body = text[1:] if cr and text[0] == "\n" else text
    if "\r" in body:
        body = body.replace("\r\n", "\n").replace("\r", "\n")
    breaks = body.count("\n")
    if breaks:
        line += breaks
        col = 1 + units(body[body.rfind("\n") + 1:])
    else:
        col += units(body)
    return line, col, text[-1] == "\r"


MORE = "more"
END = "end"
BAD = "bad"


class Malformed(Exception):

    def __init__(self, code: int, line: int, column: int, tail: str) -> None:
        super().__init__(code)
        self.code = code
        self.line = line
        self.column = column
        self.tail = tail


class Undecodable(Exception):

    def __init__(self, positionless: bool = False) -> None:
        super().__init__()
        self.positionless = positionless


class Scanner:

    def __init__(self, source) -> None:
        self._source = source
        self._tokens: deque[str] = deque()
        parser = expat.ParserCreate("utf-8")
        parser.UseForeignDTD(True)
        parser.DefaultHandler = self._tokens.append
        self._parser = parser
        self.line = 1
        self.col = 1
        self._cr = False
        self.start_line = 1
        self.start_col = 1
        self._tail = ""
        self._done = False
        self._failure: Exception | None = None
        self._first = True
        self._held = ""
        self._fed = 0
        self._offset = 0
        self._subs: deque[tuple[int, str]] = deque()
        self._subset = _Subset()
        self.restored = False
        self._read = 0
        self._ends: deque[int] = deque()

    def next(self) -> str | None:
        tokens = self._tokens
        while not tokens:
            if self._done:
                if self._failure is not None:
                    failure, self._failure = self._failure, None
                    raise failure
                return None
            self._fill()
        token = tokens.popleft()
        offset = self._offset
        self._offset = end = offset + len(token)
        subs = self._subs
        if subs and subs[0][0] < end:
            self.restored = True
            token = self._restore(token, offset)
        else:
            self.restored = False
        self.start_line = line = self.line
        self.start_col = col = self.col
        if "\n" not in token and "\r" not in token:
            self.col = col + (len(token) if token.isascii() else units(token))
            self._cr = False
        else:
            self.line, self.col, self._cr = advance(line, col, self._cr, token)
        return token

    def _restore(self, text: str, offset: int) -> str:
        subs = self._subs
        end = offset + len(text)
        while subs and subs[0][0] < end:
            at, original = subs.popleft()
            i = at - offset
            text = text[:i] + original + text[i + len(original):]
        return text

    def _substitute(self, chunk: str) -> str:
        base = self._fed
        if self._subset.state != _DONE:
            chunk = self._hide_subset(chunk, base)
        if self._first:
            self._first = False
            if chunk[:1] == "\ufeff":
                chunk = "x" + chunk[1:]
                self._subs.append((base, "\ufeff"))
            m = _ENCODING_ATTR.match(chunk)
            if m:
                at, end = m.start(1), m.end(1)
                self._subs.append((base + at, chunk[at:end]))
                chunk = chunk[:at] + " " * (end - at) + chunk[end:]
            m = _STANDALONE.match(chunk)
            if m:
                at = m.start(2)
                end = m.end(3)
                original = chunk[at:end]
                replaced = m.group(2) + "no" + m.group(2) + chunk[m.end(2) + 4:end] + " "
                chunk = chunk[:at] + replaced + chunk[end:]
                self._subs.append((base + at, original))
            self._subs = deque(sorted(self._subs))
        if "\0" in chunk:
            chunk = self._hide_nul(chunk, base)
        if "<!ENTITY" in chunk or "<!ATTLIST" in chunk:
            chunk = self._hide_entities(chunk, base)
        if "&#" not in chunk:
            return chunk
        parts = []
        last = 0
        for m in _CHARREF.finditer(chunk):
            digits = m.group(1)
            code = int(digits[1:], 16) if digits[0] == "x" else int(digits)
            if _xml_char(code):
                continue
            n = len(digits) - (1 if digits[0] == "x" else 0)
            replacement = ("x" if digits[0] == "x" else "") + "0" * (n - 1) + "9"
            self._subs.append((base + m.start(1), digits))
            parts.append(chunk[last:m.start(1)])
            parts.append(replacement)
            last = m.end(1)
        if not parts:
            return chunk
        parts.append(chunk[last:])
        self._subs = deque(sorted(self._subs))
        return "".join(parts)

    def _hide_subset(self, chunk: str, base: int) -> str:
        spans = self._subset.spans(chunk)
        if not spans:
            return chunk
        parts = []
        last = 0
        for start, end in spans:
            original = chunk[start:end]
            self._subs.append((base + start, original))
            parts.append(chunk[last:start])
            parts.append(_BLANK.sub(" ", original))
            last = end
        parts.append(chunk[last:])
        self._subs = deque(sorted(self._subs))
        return "".join(parts)

    def _hide_nul(self, chunk: str, base: int) -> str:
        at = chunk.find("\0")
        while at >= 0:
            self._subs.append((base + at, "\0"))
            at = chunk.find("\0", at + 1)
        self._subs = deque(sorted(self._subs))
        return chunk.replace("\0", "\x01")

    def _hide_entities(self, chunk: str, base: int) -> str:
        found = []
        for m in _ENTITY_DECL.finditer(chunk):
            found.append((m.start(1), m.group(1)))
        if "<!ATTLIST" in chunk:
            for m in _ATTLIST.finditer(chunk):
                for ref in _NAMED_REF.finditer(m.group(0)):
                    found.append((m.start() + ref.start(), "&"))
            found.sort()
        if not found:
            return chunk
        parts = []
        last = 0
        for at, original in found:
            self._subs.append((base + at, original))
            parts.append(chunk[last:at])
            parts.append("_" * len(original))
            last = at + len(original)
        parts.append(chunk[last:])
        self._subs = deque(sorted(self._subs))
        return "".join(parts)

    def _fill(self) -> None:
        tokens = self._tokens
        bad = None
        try:
            chunk = self._source.read()
        except BadBytes as e:
            chunk = ""
            bad = e
        ends = self._ends
        while ends and ends[0] <= self._offset:
            ends.popleft()
        if chunk:
            self._read += len(chunk)
            ends.append(self._read)
        final = not chunk
        if chunk:
            chunk = self._held + chunk
            self._held = ""
            cut = chunk.rfind("&", max(0, len(chunk) - 24))
            if cut >= 0 and ";" not in chunk[cut:] and chunk[cut + 1:cut + 2] in ("#", ""):
                self._held = chunk[cut:]
                chunk = chunk[:cut]
            cut = chunk.rfind("<", max(0, len(chunk) - 64))
            if cut >= 0 and ">" not in chunk[cut:]:
                self._held = chunk[cut:] + self._held
                chunk = chunk[:cut]
        else:
            chunk, self._held = self._held, ""
        try:
            if chunk:
                chunk = self._substitute(chunk)
                self._fed += len(chunk)
                self._tail += chunk
                self._parser.Parse(chunk.encode("utf-8", "surrogatepass"), False)
            if final:
                self._done = True
                if bad is not None:
                    self._failure = Undecodable(isinstance(bad, SurrogateCode))
                else:
                    self._parser.Parse(b"", True)
        except expat.ExpatError as e:
            self._done = True
            self._failure = Malformed(e.code, e.lineno, e.offset, "")
        delivered = sum(map(len, tokens))
        if delivered:
            self._tail = self._tail[delivered:]
        if isinstance(self._failure, Malformed):
            self._failure.tail = self._restored_tail()

    def _restored_tail(self) -> str:
        start = self._offset + sum(map(len, self._tokens))
        tail = self._tail
        for at, original in self._subs:
            if at >= start:
                i = at - start
                tail = tail[:i] + original + tail[i + len(original):]
        return tail + self._held

    def split(self, text: str, start: int) -> list[str]:
        cuts = [end - start for end in self._ends if start < end < start + len(text)]
        bounds = [0, *cuts, len(text)]
        return [text[a:b] for a, b in zip(bounds, bounds[1:])]

    def peek(self) -> str:
        while not self._tokens and not self._done:
            self._fill()
        if not self._tokens:
            return self._restored_tail()
        token = self._tokens[0]
        offset = self._offset
        end = offset + len(token)
        for at, original in self._subs:
            if at >= end:
                break
            i = at - offset
            token = token[:i] + original + token[i + len(original):]
        return token

    def following(self) -> str:
        while not self._tokens and not self._done:
            self._fill()
        if self._tokens or self._restored_tail():
            return MORE
        return BAD if isinstance(self._failure, Undecodable) else END

    @property
    def consumed(self) -> int:
        return self._offset

    @property
    def at_start(self) -> bool:
        return self._offset == 0

    @property
    def tail(self) -> str:
        return self._restored_tail()

    def end(self) -> tuple[int, int]:
        line, col, _ = advance(self.line, self.col, self._cr, self._restored_tail())
        return line, col

    def close(self) -> None:
        self._tokens.clear()
        self._done = True
        self._failure = None


_PROLOG, _PI, _COMMENT, _HEAD, _HEAD_QUOTE, _SUBSET, _SUBSET_QUOTE, _SUBSET_COMMENT, _SUBSET_PI, _DONE = range(10)


class _Subset:

    def __init__(self) -> None:
        self.state = _PROLOG
        self.quote = ""
        self.recent = ""

    def spans(self, chunk: str) -> list[tuple[int, int]]:
        out = []
        i = 0
        n = len(chunk)
        start = 0 if self.state >= _SUBSET else -1
        while i < n and self.state != _DONE:
            state = self.state
            if state == _PROLOG:
                m = _PROLOG_SKIP.match(chunk, i)
                i = m.end()
                if i == n:
                    break
                if chunk.startswith("<?", i):
                    self.state, self.recent, i = _PI, "", i + 2
                elif chunk.startswith("<!--", i):
                    self.state, self.recent, i = _COMMENT, "", i + 4
                elif chunk.startswith("<!DOCTYPE", i):
                    self.state, i = _HEAD, i + 9
                else:
                    self.state = _DONE
            elif state in (_PI, _SUBSET_PI, _COMMENT, _SUBSET_COMMENT):
                mark = "?>" if state in (_PI, _SUBSET_PI) else "-->"
                text = self.recent + chunk[i:]
                k = text.find(mark)
                if k < 0:
                    self.recent = text[-(len(mark) - 1):]
                    i = n
                else:
                    i += k + len(mark) - len(self.recent)
                    self.state = _PROLOG if state in (_PI, _COMMENT) else _SUBSET
            elif state in (_HEAD_QUOTE, _SUBSET_QUOTE):
                k = chunk.find(self.quote, i)
                if k < 0:
                    i = n
                else:
                    i = k + 1
                    self.state = _HEAD if state == _HEAD_QUOTE else _SUBSET
            elif state == _HEAD:
                m = _HEAD_STOP.search(chunk, i)
                if m is None:
                    i = n
                    continue
                i = m.end()
                c = m.group()
                if c == "[":
                    self.state = _SUBSET
                    start = i
                elif c == ">":
                    self.state = _DONE
                else:
                    self.state, self.quote = _HEAD_QUOTE, c
            else:
                m = _SUBSET_STOP.search(chunk, i)
                if m is None:
                    i = n
                    continue
                c = m.group()
                i = m.end()
                if c == "]":
                    if i - 1 > start:
                        out.append((start, i - 1))
                    self.state = _DONE
                    start = -1
                elif c == "<?":
                    self.state, self.recent = _SUBSET_PI, ""
                elif c == "<!--":
                    self.state, self.recent = _SUBSET_COMMENT, ""
                else:
                    self.state, self.quote = _SUBSET_QUOTE, c
        if start >= 0 and n > start:
            out.append((start, n))
        return out


def _xml_char(code: int) -> bool:
    if code < 0x20:
        return code in (0x9, 0xA, 0xD)
    if code <= 0xD7FF:
        return True
    if code < 0xE000:
        return False
    if code <= 0xFFFD:
        return True
    return 0x10000 <= code <= 0x10FFFF


_ENCODING_ATTR = re.compile(r"<\?xml[ \t\r\n](?:[^?>]|\?(?!>))*?[ \t\r\n](encoding[ \t\r\n]*=[ \t\r\n]*(?:\"[^\"]*\"|'[^']*'))")
_ENTITY_DECL = re.compile(r"<!ENTITY[ \t\r\n]+([^% \t\r\n>][^ \t\r\n>]*)")
_CHARREF = re.compile(r"&#(x[0-9A-Fa-f]+|[0-9]+);")
_ATTLIST = re.compile(r"<!ATTLIST[^>]*")
_NAMED_REF = re.compile(r"&(?!#)")
_STANDALONE = re.compile(r"<\?xml[ \t\r\n](?:[^?]|\?(?!>))*?(standalone[ \t\r\n]*=[ \t\r\n]*)(['\"])yes\2((?:[^?]|\?(?!>))*)\?>")
_PROLOG_SKIP = re.compile("[ \t\r\n\ufeff]*")
_HEAD_STOP = re.compile(r"[\[>'\"]")
_SUBSET_STOP = re.compile(r"\]|<\?|<!--|['\"]")
_BLANK = re.compile("[^\r\n]")
