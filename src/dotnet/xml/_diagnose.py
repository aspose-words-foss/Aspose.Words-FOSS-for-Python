from __future__ import annotations

from dotnet.xml._buffer import NUL, _Stop
from dotnet.xml._dtdparser import DtdParser
from dotnet.xml._names import NS_XML, NS_XMLNS, XML, XMLNS
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import XmlException
    from dotnet.xml import _messages
    from dotnet.xml._buffer import char_args
    from dotnet.xml._buffer import is_attr
    from dotnet.xml._buffer import is_char_data
    from dotnet.xml._buffer import is_high
    from dotnet.xml._buffer import is_low
    from dotnet.xml._buffer import is_name
    from dotnet.xml._buffer import is_start
    from dotnet.xml._buffer import is_text
    from dotnet.xml._buffer import is_ws
else:
    _messages = _lazy_import(globals(), '_messages', 'dotnet.xml', '_messages')
    char_args = _lazy_import(globals(), 'char_args', 'dotnet.xml._buffer', 'char_args')
    is_attr = _lazy_import(globals(), 'is_attr', 'dotnet.xml._buffer', 'is_attr')
    is_char_data = _lazy_import(globals(), 'is_char_data', 'dotnet.xml._buffer', 'is_char_data')
    is_high = _lazy_import(globals(), 'is_high', 'dotnet.xml._buffer', 'is_high')
    is_low = _lazy_import(globals(), 'is_low', 'dotnet.xml._buffer', 'is_low')
    is_name = _lazy_import(globals(), 'is_name', 'dotnet.xml._buffer', 'is_name')
    is_start = _lazy_import(globals(), 'is_start', 'dotnet.xml._buffer', 'is_start')
    is_text = _lazy_import(globals(), 'is_text', 'dotnet.xml._buffer', 'is_text')
    is_ws = _lazy_import(globals(), 'is_ws', 'dotnet.xml._buffer', 'is_ws')

DOCUMENT = 0
ELEMENT = 1
ATTRIBUTE = 2


class Element:

    __slots__ = ("name", "prefix", "local", "line", "col")

    def __init__(self, name: str, prefix: str, local: str, line: int, col: int) -> None:
        self.name = name
        self.prefix = prefix
        self.local = local
        self.line = line
        self.col = col


class Diagnoser(DtdParser):

    def __init__(self, text: str, more, line: int, col: int, *, single: bool, fragment: int, root_parsed: bool,
                 elements: list[Element], namespaces: bool, normalize: bool, expand_entities: bool,
                 has_dtd: bool, entities, lookup, at_start: bool = False,
                 check_encoding=None, load_external=None, entity_outer: list[Element] | None = None,
                 skip_until: int = 0) -> None:
        super().__init__(text, more, line, col, namespaces=namespaces, normalize=normalize,
                         load_external=load_external)
        self.fragment = fragment
        self.root_parsed = root_parsed
        self.elements = list(elements)
        self.expand = expand_entities
        self.has_dtd = has_dtd
        self.entities = entities
        self.lookup = lookup
        self.nodes: list[tuple[str, str, int, int, int]] = []
        self.partial: dict | None = None
        self.single = single
        self.at_start = at_start
        self.check_encoding = check_encoding
        self.entity_outer = None if entity_outer is None else list(entity_outer)
        self.closed_outer = False
        self.skip_until = skip_until
        self.open_names: list[Element] = [] if entity_outer is None else list(entity_outer)

    def record(self, kind: str, raw: str, line: int, col: int, start: int) -> None:
        if start >= self.skip_until:
            self.nodes.append((kind, raw, line, col, len(self.elements)))

    def fragment_attribute(self) -> XmlException | None:
        self.fragment = ATTRIBUTE
        try:
            self.attribute_value_slow(0, NUL)
        except _Stop as stop:
            return stop.error
        return None

    def begin(self, **fields) -> None:
        self.partial = fields

    def begin_pi(self, target: str) -> None:
        self.begin(type=7, name=target, local=target, prefix="", ns="", value="")

    def run(self) -> XmlException | None:
        try:
            if self.at_start:
                self.declaration()
            while True:
                if self.entity_outer is not None:
                    if not self.element_content():
                        return None
                elif not self.elements:
                    if not self.document_content():
                        return None
                elif not self.element_content():
                    return None
                if self.single:
                    return None
        except _Stop as stop:
            return stop.error

    def document_content(self) -> bool:
        self.partial = None
        while True:
            need_more = False
            pos = self.pos
            ch = self.at(pos)
            if ch == "<" and pos < self.used:
                need_more = True
                if self.used - pos < 4:
                    if self.read_data() == 0:
                        self.fail(_messages.XML_INVALID_ROOT_DATA)
                    continue
                pos += 1
                c = self.at(pos)
                if c == "?":
                    self.pos = pos + 1
                    self.pi()
                    return True
                if c == "!":
                    pos += 1
                    if self.used - pos < 2:
                        if self.read_data() == 0:
                            self.fail(_messages.XML_INVALID_ROOT_DATA)
                        continue
                    c = self.at(pos)
                    if c == "-":
                        if self.at(pos + 1) == "-":
                            self.pos = pos + 2
                            self.cdata_or_comment(True)
                            return True
                        self.unexpected(pos + 1, "-")
                    elif c == "[":
                        if self.fragment != DOCUMENT:
                            pos += 1
                            while self.used - pos < 6:
                                if self.read_data() == 0:
                                    self.fail(_messages.XML_INVALID_ROOT_DATA)
                            if self.s.startswith("CDATA[", pos):
                                self.pos = pos + 6
                                self.cdata_or_comment(False)
                                return True
                            self.unexpected(pos, "CDATA[")
                        self.fail_at(self.pos, _messages.XML_INVALID_ROOT_DATA)
                    else:
                        if self.fragment == DOCUMENT:
                            self.pos = pos
                            self.doctype()
                            return True
                        self.pos = pos
                        if self.unexpected_token_text() == "DOCTYPE":
                            self.fail(_messages.XML_BAD_DTDLOCATION)
                        self.unexpected(pos, "<!--", "<[CDATA[")
                elif c == "/":
                    self.fail_at(pos + 1, _messages.XML_UNEXPECTED_END_TAG)
                else:
                    if self.root_parsed and self.fragment == DOCUMENT:
                        self.fail_at(pos, _messages.XML_MULTIPLE_ROOTS)
                    self.pos = pos
                    self.root_parsed = True
                    self.element()
                    return True
            elif ch == "&" and pos < self.used:
                if self.fragment == DOCUMENT:
                    self.fail_at(pos, _messages.XML_INVALID_ROOT_DATA)
                self.text()
                return True
            elif pos >= self.used or ch == NUL:
                if self.read_data() == 0:
                    if need_more:
                        self.fail(_messages.XML_INVALID_ROOT_DATA)
                    if not self.root_parsed and self.fragment == DOCUMENT:
                        self.fail_bare(_messages.XML_MISSING_ROOT)
                    return False
            else:
                if self.fragment == DOCUMENT:
                    self.root_whitespace()
                else:
                    self.text()
                return True

    def element_content(self) -> bool:
        self.partial = None
        while True:
            pos = self.pos
            ch = self.at(pos)
            if ch == "<" and pos < self.used:
                c = self.at(pos + 1)
                if c == "?":
                    self.pos = pos + 2
                    self.pi()
                    return True
                if c == "!":
                    pos += 2
                    if self.used - pos < 2:
                        if self.read_data() == 0:
                            self.unclosed()
                        continue
                    c = self.at(pos)
                    if c == "-":
                        if self.at(pos + 1) == "-":
                            self.pos = pos + 2
                            self.cdata_or_comment(True)
                            return True
                        self.unexpected(pos + 1, "-")
                    elif c == "[":
                        pos += 1
                        if self.used - pos < 6:
                            if self.read_data() == 0:
                                self.unclosed()
                            continue
                        if self.s.startswith("CDATA[", pos):
                            self.pos = pos + 6
                            self.cdata_or_comment(False)
                            return True
                        self.unexpected(pos, "CDATA[")
                    else:
                        self.pos = pos
                        if self.unexpected_token_text() == "DOCTYPE":
                            self.fail(_messages.XML_BAD_DTDLOCATION)
                        self.unexpected(pos, "<!--", "<[CDATA[")
                elif c == "/":
                    self.pos = pos + 2
                    self.end_element()
                    return True
                else:
                    if pos + 1 >= self.used:
                        if self.read_data() == 0:
                            self.unclosed()
                        continue
                    self.pos = pos + 1
                    self.element()
                    return True
            elif ch == "&" and pos < self.used:
                self.text()
                return True
            elif pos >= self.used:
                if self.read_data() == 0:
                    if self.entity_outer is not None:
                        if self.elements or self.closed_outer:
                            self.fail_at(self.used, _messages.XML_INCOMPLETE_ENTITY)
                        return False
                    if self.used - self.pos != 0:
                        self.unclosed()
                    if not self.elements and self.fragment != DOCUMENT:
                        return False
                    self.unclosed()
            else:
                self.text()
                return True

    def unclosed(self) -> None:
        open_elements = self.elements if self.entity_outer is None else self.open_names + self.elements
        if not open_elements:
            self.fail_at(self.used, _messages.XML_UNEXPECTED_EOF1)
        names = ", ".join(e.name for e in reversed(open_elements)) + "."
        self.fail_at(self.used, _messages.XML_UNEXPECTED_EOFIN_ELEMENT_CONTENT.format(names))

    def element(self) -> None:
        line, col = self.line, self.line_pos
        pos, colon = self.qname(self.pos, True)
        name = self.s[self.pos:pos]
        if colon >= 0 and self.namespaces:
            prefix, local = self.s[self.pos:colon], self.s[colon + 1:pos]
        else:
            prefix, local = "", name
        element = Element(name, prefix, local, line, col)
        self.begin(type=1, name=name, local=local, prefix=prefix, ns="", value="", empty=False, attrs=[])
        ch = self.at(pos)
        if is_ws(ch):
            self.pos = pos
            self.attributes(element)
            return
        if ch == ">":
            self.pos = pos + 1
            self.elements.append(element)
        elif ch == "/":
            if pos + 1 >= self.used:
                self.pos = pos
                if self.read_data() == 0:
                    self.fail_at(pos, _messages.XML_UNEXPECTED_EOF.format(">"))
            if self.at(pos + 1) == ">":
                self.pos = pos + 2
                self.partial["empty"] = True
            else:
                self.unexpected(pos, ">")
        else:
            self.bad_name_char(pos)
        self.element_lookup(element)

    def element_lookup(self, element: Element) -> None:
        if element.prefix and self.namespaces and self.lookup(element.prefix) is None:
            self.fail(_messages.XML_UNKNOWN_NS.format(element.prefix), element.line, element.col)

    def attributes(self, element: Element) -> None:
        pos = self.pos
        attrs: list[tuple[str, str, str, int, int]] = []
        declared: dict[str, str] = {}
        while True:
            line_delta = 0
            while True:
                ch = self.at(pos)
                if not is_ws(ch):
                    break
                if ch == "\n":
                    self.new_line(pos + 1)
                    line_delta += 1
                elif ch == "\r":
                    if self.at(pos + 1) == "\n":
                        self.new_line(pos + 2)
                        line_delta += 1
                        pos += 1
                    elif pos + 1 < self.used:
                        self.new_line(pos + 1)
                        line_delta += 1
                    else:
                        self.pos = pos
                        self.line -= line_delta
                        if self.read_data() == 0:
                            self.unclosed_in_attributes(element)
                        pos = self.pos
                        continue
                pos += 1
            ch = self.at(pos)
            start_size = 1 if is_start(ch) else 0
            if start_size == 0:
                if ch == ">" and pos < self.used:
                    self.pos = pos + 1
                    self.elements.append(element)
                    break
                if ch == "/" and pos < self.used:
                    if pos + 1 >= self.used:
                        self.line -= line_delta
                        if self.read_data() == 0:
                            self.unclosed_in_attributes(element)
                        pos = self.pos
                        continue
                    if self.at(pos + 1) == ">":
                        self.pos = pos + 2
                        self.partial["empty"] = True
                        break
                    self.unexpected(pos + 1, ">")
                elif pos >= self.used:
                    self.line -= line_delta
                    if self.read_data() == 0:
                        self.unclosed_in_attributes(element)
                    pos = self.pos
                    continue
                elif ch != ":" or self.namespaces:
                    args = char_args(ch, self.at(pos + 1) if pos + 1 < self.used else NUL)
                    self.fail_at(pos, _messages.XML_BAD_START_NAME_CHAR.format(*args))
            if pos == self.pos:
                self.expecting_whitespace(pos)
            self.pos = pos
            name_line, name_col = self.line, self.line_pos
            end, colon = self.qname(pos, True)
            aname = self.s[pos:end]
            if colon >= 0 and self.namespaces:
                prefix, local = self.s[pos:colon], self.s[colon + 1:end]
            else:
                prefix, local = "", aname
            record = [aname, prefix, local, "", NUL, name_line, name_col, 0, 0]
            self.partial["attrs"].append(record)
            pos = end
            if self.at(pos) != "=":
                self.pos = pos
                self.eat_whitespace()
                pos = self.pos
                if self.at(pos) != "=":
                    self.unexpected(pos, "=")
            pos += 1
            quote = self.at(pos)
            if quote not in "\"'" or pos >= self.used:
                self.pos = pos
                self.eat_whitespace()
                pos = self.pos
                quote = self.at(pos)
                if quote not in "\"'" or pos >= self.used:
                    self.unexpected(pos, '"', "'")
            pos += 1
            self.pos = pos
            value_line, value_col = self.line, self.line_pos
            while is_attr(self.at(pos)):
                pos += 1
            if self.at(pos) == quote and pos < self.used:
                value = self.s[self.pos:pos]
                self.pos = pos + 1
            else:
                value = self.attribute_value_slow(pos, quote)
            record[3:5] = value, quote
            record[7:9] = value_line, value_col
            pos = self.pos
            attrs.append((prefix, local, aname, name_line, name_col))
            if not self.namespaces:
                continue
            if not prefix:
                if local == XMLNS:
                    self.add_namespace("", value, declared, value_line, value_col, name_line, name_col)
            elif prefix == XMLNS:
                if not value:
                    self.fail(_messages.XML_BAD_NAMESPACE_DECL, value_line, value_col - 1)
                self.add_namespace(local, value, declared, value_line, value_col, name_line, name_col)
            elif prefix == XML and local == "space":
                stripped = value.strip(" \t\r\n")
                if stripped not in ("preserve", "default"):
                    self.partial["space"] = self.partial.get("space", 0)
                    self.fail(_messages.XML_INVALID_XML_SPACE.format(value), name_line, name_col)
                self.partial["space"] = 2 if stripped == "preserve" else 1
            elif prefix == XML and local == "lang":
                self.partial["lang"] = value
        if self.namespaces:
            ns = declared.get(element.prefix)
            if ns is None:
                ns = self.lookup(element.prefix)
            if ns is None:
                self.fail(_messages.XML_UNKNOWN_NS.format(element.prefix), element.line, element.col)
            self.partial["ns"] = ns
            resolved = []
            for prefix, local, aname, line, col in attrs:
                if not prefix:
                    ns = NS_XMLNS if local == XMLNS else ""
                elif prefix == XMLNS:
                    ns = NS_XMLNS
                else:
                    ns = declared.get(prefix)
                    if ns is None:
                        ns = self.lookup(prefix)
                    if ns is None:
                        self.fail(_messages.XML_UNKNOWN_NS.format(prefix), line, col)
                resolved.append((local, ns, aname, line, col))
        else:
            resolved = [(aname, "", aname, line, col) for _, _, aname, line, col in attrs]
        seen = set()
        for local, ns, aname, line, col in resolved:
            if (local, ns) in seen:
                self.fail(_messages.XML_DUP_ATTRIBUTE_NAME.format(aname), line, col)
            seen.add((local, ns))

    def unclosed_in_attributes(self, element: Element) -> None:
        names = ", ".join(e.name for e in reversed(self.elements))
        self.fail_at(self.used, _messages.XML_UNEXPECTED_EOFIN_ELEMENT_CONTENT.format(names + "." if names else ""))

    def add_namespace(self, prefix: str, uri: str, declared: dict[str, str], vline: int, vcol: int,
                      line: int, col: int) -> None:
        if uri == NS_XMLNS:
            if prefix == XMLNS:
                self.fail(_messages.XML_XMLNS_PREFIX, vline, vcol)
            self.fail(_messages.XML_NAMESPACE_DECL_XML_XMLNS.format(prefix), vline, vcol)
        if not uri and prefix:
            self.fail(_messages.XML_BAD_NAMESPACE_DECL, line, col)
        if prefix == XML and uri != NS_XML:
            self.fail(_messages.XML_XML_PREFIX, line, col)
        if prefix == XMLNS:
            self.fail(_messages.XML_XMLNS_PREFIX, line, col)
        declared[prefix] = uri

    def attribute_value_slow(self, pos: int, quote: str) -> str:
        parts = []
        while True:
            while is_attr(self.at(pos)):
                pos += 1
            if pos > self.pos:
                parts.append(self.s[self.pos:pos])
                self.pos = pos
            ch = self.at(pos)
            if ch == quote and pos < self.used:
                break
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
                    if self.read_data() == 0:
                        self.fail(_messages.XML_UNCLOSED_QUOTE)
                    pos = self.pos
                    continue
                self.new_line(pos)
                continue
            if ch in "\t\"'>" and pos < self.used:
                pos += 1
                continue
            if ch == "<" and pos < self.used:
                self.fail_at(pos, _messages.XML_BAD_ATTRIBUTE_CHAR.format("<", "0x3C"))
            if ch == "&" and pos < self.used:
                self.pos = pos
                pos = self.reference(True)
                continue
            if pos >= self.used:
                if self.read_data() == 0:
                    if self.used - self.pos > 0 and self.at(self.pos) != "\r":
                        self.fail(_messages.XML_UNEXPECTED_EOF1)
                    if self.fragment == ATTRIBUTE:
                        break
                    self.fail(_messages.XML_UNCLOSED_QUOTE)
                pos = self.pos
                continue
            if is_high(ch):
                if pos + 1 >= self.used:
                    if self.read_data() == 0:
                        self.fail(_messages.XML_UNCLOSED_QUOTE)
                    continue
                if is_low(self.at(pos + 1)):
                    pos += 2
                    continue
                pos += 1
            self.invalid_char(pos)
        self.pos = pos + 1
        return "".join(parts)

    def reference(self, in_attribute: bool) -> int:
        if self.pos + 1 >= self.used:
            if self.read_data() == 0:
                self.fail(_messages.XML_UNEXPECTED_EOF1)
        if self.at(self.pos + 1) == "#":
            end = self.numeric_ref()
            self.pos = end
            return end
        end = self.named_ref()
        if end >= 0:
            self.pos = end
            return end
        if not self.expand:
            self.pos += 1
            self.entity_name()
            return self.pos
        self.pos += 1
        saved_col = self.line_pos
        try:
            end = self.name(self.pos)
        except _Stop:
            self.fail(_messages.XML_ERROR_PARSING_ENTITY_NAME, self.line, saved_col)
        if self.at(end) != ";":
            self.unexpected(end, ";")
        col = self.line_pos
        name = self.s[self.pos:end]
        self.pos = end + 1
        entity = None if self.entities is None else self.entities.get(name)
        if entity is None:
            self.fail(_messages.XML_UNDECLARED_ENTITY.format(name), self.line, col)
        if entity.ndata is not None:
            self.fail(_messages.XML_UNPARSED_ENTITY_REF.format(name), self.line, col)
        if entity.value is None and in_attribute:
            self.fail(_messages.XML_EXTERNAL_ENTITY_IN_ATT_VALUE.format(name), self.line, col)
        return self.pos

    def text(self) -> None:
        start = pos = self.pos
        line, col = self.line, self.line_pos
        while True:
            ch = self.at(pos)
            while is_text(ch) and pos < self.used:
                pos += 1
                ch = self.at(pos)
            if pos < self.used:
                if ch == "\t":
                    pos += 1
                    continue
                if ch == "\n":
                    pos += 1
                    self.new_line(pos)
                    continue
                if ch == "\r":
                    if self.at(pos + 1) == "\n":
                        pos += 2
                    elif pos + 1 < self.used or self.eof:
                        pos += 1
                    else:
                        self.read_data()
                        continue
                    self.new_line(pos)
                    continue
                if ch == "<":
                    self.pos = pos
                    self.record("text", self.s[start:pos], line, col, start)
                    return
                if ch == "&":
                    self.pos = pos
                    if self.general_ref(pos):
                        if pos + 1 >= self.used and self.read_data() == 0:
                            self.fail(_messages.XML_UNEXPECTED_EOF1)
                        if not self.expand:
                            if pos > start:
                                self.record("text", self.s[start:pos], line, col, start)
                            ref_line, ref_col = self.line, self.line_pos + 1
                            self.pos = pos + 1
                            name = self.entity_name()
                            self.record("ref", name, ref_line, ref_col, pos)
                            return
                    pos = self.reference(False)
                    continue
                if ch == "]":
                    if self.used - pos < 3 and not self.eof:
                        if self.read_data():
                            continue
                    if self.at(pos + 1) == "]" and self.at(pos + 2) == ">":
                        self.fail_at(pos, _messages.XML_CDATAEND_IN_TEXT)
                    pos += 1
                    continue
                if is_high(ch):
                    if pos + 1 >= self.used:
                        if self.read_data():
                            continue
                        self.fail_at(pos, _messages.XML_UNEXPECTED_EOF1)
                    if is_low(self.at(pos + 1)):
                        pos += 2
                        continue
                    pos += 1
                if ch == NUL and pos == self.used - 1 and self.read_data() == 0:
                    self.used -= 1
                    self.s = self.s[:self.used]
                    self.pos = pos
                    self.record("text", self.s[start:pos], line, col, start)
                    return
                self.invalid_char(pos)
            self.pos = pos
            if self.read_data() == 0:
                if self.entity_outer is not None and (self.elements or self.closed_outer):
                    self.fail_at(self.used, _messages.XML_INCOMPLETE_ENTITY)
                self.record("text", self.s[start:pos], line, col, start)
                return

    def general_ref(self, pos: int) -> bool:
        while self.used - pos < 6 and self.read_data():
            pass
        if self.at(pos + 1) == "#":
            return False
        for name in ("amp;", "apos;", "quot;", "lt;", "gt;"):
            if self.s.startswith(name, pos + 1):
                return False
        return True

    def root_whitespace(self) -> None:
        start = self.pos
        line, col = self.line, self.line_pos
        self.eat_whitespace()
        ch = self.at(self.pos)
        if (ch == "<" and self.pos < self.used) or self.used - self.pos == 0:
            if self.pos > start:
                self.record("ws", self.s[start:self.pos], line, col, start)
            return
        if ch == NUL and self.pos == self.used - 1:
            if self.read_data() == 0:
                self.used -= 1
                self.s = self.s[:self.used]
                if self.pos > start:
                    self.record("ws", self.s[start:self.pos], line, col, start)
                return
        if is_char_data(ch):
            self.fail(_messages.XML_INVALID_ROOT_DATA)
        self.invalid_char(self.pos)

    def end_element(self) -> None:
        name_line, name_col, name_at = self.line, self.line_pos, self.pos
        stack = self.elements if self.elements or self.entity_outer is None else self.entity_outer
        if not stack:
            self.fail(_messages.XML_UNEXPECTED_END_TAG)
        start = stack[-1]
        while self.used - self.pos < len(start.name) + 1:
            if self.read_data() == 0:
                break
        if not self.s.startswith(start.name, self.pos):
            self.tag_mismatch(start)
        while True:
            pos = self.pos + len(start.name)
            ch = self.at(pos)
            if pos >= self.used:
                if self.read_data() == 0:
                    self.unclosed()
                continue
            if is_name(ch) or ch == ":":
                self.tag_mismatch(start)
            if ch != ">":
                while is_ws(self.at(pos)) and pos < self.used:
                    ch = self.at(pos)
                    pos += 1
                    if ch == "\n":
                        self.new_line(pos)
                    elif ch == "\r":
                        if self.at(pos) == "\n":
                            pos += 1
                        elif pos >= self.used and not self.eof:
                            break
                        self.new_line(pos)
            ch = self.at(pos)
            if ch == ">" and pos < self.used:
                break
            if pos >= self.used:
                if self.read_data() == 0:
                    self.unclosed()
                continue
            self.unexpected(pos, ">")
        stack.pop()
        if stack is self.entity_outer:
            self.closed_outer = True
            self.record("end", start.name, name_line, name_col, name_at)
        self.pos = pos + 1

    def tag_mismatch(self, start: Element) -> None:
        end, _ = self.qname(self.pos, True)
        args = [start.name, str(start.line), str(start.col), self.s[self.pos:end]]
        self.fail(_messages.XML_TAG_MISMATCH_EX.format(*args))

    def root_seen(self) -> bool:
        return self.root_parsed

    def dtd_seen(self) -> bool:
        return self.has_dtd

    def doctype(self) -> None:
        try:
            super().doctype()
        except _Stop:
            self.partial = self.partial_attributes()
            raise
        self.has_dtd = True
        self.entities = self.general

    def declaration_error(self) -> XmlException | None:
        try:
            self.declaration()
        except _Stop as stop:
            return stop.error
        return None

    def text_declaration(self) -> bool:
        try:
            self.eat_whitespace()
            return self.declaration(True)
        except _Stop as stop:
            raise stop.error from None

    def declaration(self, text: bool = False) -> bool:
        invalid = _messages.XML_INVALID_TEXT_DECL if text else _messages.XML_INVALID_XML_DECL
        while self.used - self.pos < 6:
            if self.read_data() == 0:
                return False
        if not self.s.startswith("<?xml", self.pos) or is_name(self.at(self.pos + 5)) or self.at(self.pos + 5) == ":":
            return False
        self.pos += 5
        if not text:
            self.begin(type=17, name="xml", local="xml", prefix="", ns="", value="", attrs=[])
        state = 0
        encoding = False
        while True:
            ws = self.eat_whitespace()
            if self.at(self.pos) == "?" and self.pos < self.used:
                if self.at(self.pos + 1) == ">":
                    if state == 0:
                        self.fail(invalid)
                    self.pos += 2
                    if text and not encoding:
                        self.fail(invalid)
                    return True
                if self.pos + 1 >= self.used:
                    if self.read_data() == 0:
                        self.fail(_messages.XML_UNEXPECTED_EOF1)
                    continue
                self.unexpected(self.pos, "'>'")
            if ws == 0 and state != 0:
                self.unexpected(self.pos, "?>")
            end = self.name(self.pos)
            name = self.s[self.pos:end]
            if name == "version" and state == 0:
                pass
            elif name == "encoding" and (state == 1 or text and state == 0):
                state = 1
            elif name == "standalone" and state in (1, 2) and not text:
                state = 2
            else:
                self.fail(invalid)
            if not text:
                self.partial["attrs"].append(name)
            self.pos = end
            if self.at(self.pos) != "=":
                self.eat_whitespace()
                if self.at(self.pos) != "=":
                    self.unexpected(self.pos, "=")
            self.pos += 1
            quote = self.at(self.pos)
            if quote not in "\"'" or self.pos >= self.used:
                self.eat_whitespace()
                quote = self.at(self.pos)
                if quote not in "\"'" or self.pos >= self.used:
                    self.unexpected(self.pos, '"', "'")
            self.pos += 1
            pos = self.pos
            while True:
                while is_attr(self.at(pos)):
                    pos += 1
                if self.at(pos) == quote and pos < self.used:
                    value = self.s[self.pos:pos]
                    if state == 0:
                        if not self.s.startswith("1.0", self.pos):
                            self.fail(_messages.XML_INVALID_VERSION_NUMBER.format(value))
                        state = 1
                    elif state == 1:
                        failure = None if self.check_encoding is None else self.check_encoding(value)
                        if failure == "bom":
                            self.fail_bare(_messages.XML_MISSING_BYTE_ORDER_MARK)
                        if failure is not None:
                            self.fail(_messages.XML_UNKNOWN_ENCODING.format(value), inner=failure)
                        encoding = True
                        state = 2
                    else:
                        if value not in ("yes", "no"):
                            self.fail(_messages.XML_INVALID_XML_DECL, self.line, self.line_pos - 1)
                        state = 3
                    self.pos = pos + 1
                    break
                if pos >= self.used:
                    if self.read_data() == 0:
                        self.fail(_messages.XML_UNCLOSED_QUOTE)
                    continue
                self.fail(invalid)
