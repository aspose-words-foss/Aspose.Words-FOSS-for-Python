from __future__ import annotations

from dotnet.xml._buffer import NUL, Buffer, _Stop
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import XmlException
    from dotnet.xml import _messages
    from dotnet.xml._buffer import _units
    from dotnet.xml._buffer import char_args
    from dotnet.xml._buffer import is_attr
    from dotnet.xml._buffer import is_high
    from dotnet.xml._buffer import is_low
    from dotnet.xml._buffer import is_name
    from dotnet.xml._buffer import is_start
    from dotnet.xml._buffer import is_text
    from dotnet.xml._buffer import is_ws
    from dotnet.xml._input import pairs
else:
    XmlException = _lazy_import(globals(), 'XmlException', 'dotnet.exceptions', 'XmlException')
    _messages = _lazy_import(globals(), '_messages', 'dotnet.xml', '_messages')
    _units = _lazy_import(globals(), '_units', 'dotnet.xml._buffer', '_units')
    char_args = _lazy_import(globals(), 'char_args', 'dotnet.xml._buffer', 'char_args')
    is_attr = _lazy_import(globals(), 'is_attr', 'dotnet.xml._buffer', 'is_attr')
    is_high = _lazy_import(globals(), 'is_high', 'dotnet.xml._buffer', 'is_high')
    is_low = _lazy_import(globals(), 'is_low', 'dotnet.xml._buffer', 'is_low')
    is_name = _lazy_import(globals(), 'is_name', 'dotnet.xml._buffer', 'is_name')
    is_start = _lazy_import(globals(), 'is_start', 'dotnet.xml._buffer', 'is_start')
    is_text = _lazy_import(globals(), 'is_text', 'dotnet.xml._buffer', 'is_text')
    is_ws = _lazy_import(globals(), 'is_ws', 'dotnet.xml._buffer', 'is_ws')
    pairs = _lazy_import(globals(), 'pairs', 'dotnet.xml._input', 'pairs')

PUBID = frozenset("\n\r !#$%'()*+,-./0123456789:;=?@ABCDEFGHIJKLMNOPQRSTUVWXYZ_abcdefghijklmnopqrstuvwxyz")

ATTRIBUTE_VALUE = 0
ENTITY_TEXT = 1
EXTERNAL_ID = 2

ATTRIBUTE_TYPES = ("CDATA", "ID", "IDREF", "IDREFS", "ENTITY", "ENTITIES", "NMTOKEN", "NMTOKENS", "NOTATION")


class Entity:

    __slots__ = ("name", "value", "system", "public", "ndata", "line", "col", "external", "param", "in_progress",
                 "base", "declared")

    def __init__(self, name: str, param: bool) -> None:
        self.name = name
        self.value: str | None = None
        self.system: str | None = None
        self.public: str | None = None
        self.ndata: str | None = None
        self.line = 0
        self.col = 0
        self.external = False
        self.param = param
        self.in_progress = False
        self.base = ""
        self.declared = ""


class _Frame:

    __slots__ = ("s", "used", "pos", "line", "line_start", "eof", "more", "entity", "source", "uri", "base",
                 "resolved")

    def __init__(self, owner: Buffer, entity: Entity | None, uri) -> None:
        self.s = owner.s
        self.used = owner.used
        self.pos = owner.pos
        self.line = owner.line
        self.line_start = owner.line_start
        self.eof = owner.eof
        self.more = owner._more
        self.entity = entity
        self.source = owner.source
        self.uri = uri
        self.base = owner.base
        self.resolved = owner.resolved


class PseudoAttribute:

    __slots__ = ("name", "value", "quote", "line", "col", "vline", "vcol")

    def __init__(self, name: str, value: str, quote: str, line: int, col: int, vline: int, vcol: int) -> None:
        self.name = name
        self.value = value
        self.quote = quote
        self.line = line
        self.col = col
        self.vline = vline
        self.vcol = vcol


class DtdParser(Buffer):

    def __init__(self, text: str, more, line: int, col: int, *, namespaces: bool, normalize: bool,
                 load_external=None, resolve_base=None) -> None:
        super().__init__(text, more, line, col, namespaces=namespaces, normalize=normalize)
        self.load_external = load_external
        self.resolve_base = resolve_base
        self.base = ""
        self.resolved = True
        self.external_base = ""
        self.general: dict[str, Entity] = {}
        self.params: dict[str, Entity] = {}
        self.doc_name = ""
        self.public_id: str | None = None
        self.system_id: str | None = None
        self.doctype_attributes: list[PseudoAttribute] = []
        self.subset: str | None = None
        self.doctype_line = 0
        self.doctype_col = 0
        self.doctype_pi: tuple[int, int] | None = None
        self.frames: list[_Frame] = []
        self.uri = None
        self.external_depth = 0
        self.cond_depth = 0
        self.scanning = "QName"
        self.next_scanning = "None"
        self.saved_scanning = "None"
        self.ws_seen = False
        self.token_start = 0
        self.colon = -1
        self.sb: list[str] = []
        self.literal_line = 0
        self.literal_col = 0
        self.literal_quote = '"'
        self.subset_from = -1
        self.free = False
        self.document_base = ""
        self.atoms: list[str] = []

    def touch_base(self) -> None:
        if not self.resolved and self.resolve_base is not None:
            self.base = str(self.resolve_base(None, self.base))
            self.resolved = True

    def fail(self, message: str, line: int | None = None, col: int | None = None,
             inner: Exception | None = None) -> None:
        self.touch_base()
        super().fail(message, line, col, inner)

    def fail_bare(self, message: str) -> None:
        self.touch_base()
        super().fail_bare(message)

    def dfail(self, pos: int, message: str) -> None:
        self.pos = pos
        self.touch_base()
        raise _Stop(XmlException(message, None, self.line, self.line_pos, self.uri))

    def dfail_at(self, message: str, line: int, col: int) -> None:
        self.touch_base()
        raise _Stop(XmlException(message, None, line, col, self.uri))

    def dinvalid(self, pos: int) -> None:
        args = char_args(self.at(pos), self.at(pos + 1) if pos + 1 < self.used else NUL)
        self.dfail(pos, _messages.XML_INVALID_CHARACTER.format(*args))

    def unexpected_text(self, start: int) -> str:
        if is_name(self.at(start)):
            end = start
            while is_name(self.at(end)):
                end += 1
            return self.s[start:end]
        return self.at(start)

    def dunexpected(self, pos: int, first: str, second: str | None = None) -> None:
        token = self.unexpected_text(pos)
        if second is not None:
            self.dfail(self.pos, _messages.XML_UNEXPECTED_TOKENS2.format(token, first, second))
        self.dfail(self.pos, _messages.XML_UNEXPECTED_TOKEN_EX.format(token, first))

    def internal_error(self) -> None:
        self.dfail(self.pos, _messages.XML_INTERNAL_ERROR)

    def doctype(self) -> None:
        while self.used - self.pos < 8:
            if self.read_data() == 0:
                self.fail(_messages.XML_UNEXPECTED_EOF.format("DOCTYPE"))
        if not self.s.startswith("DOCTYPE", self.pos):
            self.unexpected(self.pos, "DOCTYPE" if not self.root_seen() and not self.dtd_seen() else "<!--")
        if not is_ws(self.at(self.pos + 7)):
            self.expecting_whitespace(self.pos + 7)
        if self.dtd_seen():
            self.fail_at(self.pos - 2, _messages.XML_MULTIPLE_DTDS_PROVIDED)
        if self.root_seen():
            self.fail_at(self.pos - 2, _messages.XML_DTD_AFTER_ROOT_ELEMENT)
        self.pos += 8
        self.eat_whitespace()
        self.doctype_line, self.doctype_col = self.line, self.line_pos
        self.parse_in_document()

    def root_seen(self) -> bool:
        return False

    def dtd_seen(self) -> bool:
        return False

    @property
    def parsing_internal(self) -> bool:
        return self.external_depth == 0

    @property
    def top_level(self) -> bool:
        return self.scanning == "SubsetContent" or (
            self.scanning == "ParamEntitySpace" and self.saved_scanning == "SubsetContent")

    def parse_in_document(self) -> None:
        self.scanning = "QName"
        self.next_scanning = "Doctype1"
        if self.get_token(False) != "QName":
            self.internal_error()
        self.doc_name = pairs(self.s[self.token_start:self.pos])
        token = self.get_token(False)
        if token in ("SYSTEM", "PUBLIC"):
            self.external_id(token, "DOCTYPE")
            token = self.get_token(False)
        if token == "LeftBracket":
            self.subset_from = self.pos
            self.parse_subset()
        elif token != "GreaterThan":
            self.internal_error()
        if self.system_id:
            self.parse_external_subset()

    def parse_free_floating(self, base: str, name: str, public: str, system: str, subset: str) -> None:
        self.free = True
        self.scanning = "SubsetContent"
        self.doc_name = name
        self.public_id = public or None
        self.system_id = system or None
        self.document_base = base
        if subset:
            self.push(subset, 1, 1, None, None)
            self.uri = self.source = self.base = base
            self.resolved = not base
            if base and self.resolve_base is not None:
                self.resolve_base(None, base)
            self.scanning = "SubsetContent"
            self.parse_subset()
        if self.system_id:
            self.parse_external_subset()

    def parse_external_subset(self) -> None:
        if self.load_external is None:
            return
        found = self.load_external(self.public_id, self.system_id, None, (0, 0), self.document_base)
        if found is None:
            return
        text, uri, line, col = found
        self.push(text, line, col, None, uri)
        self.external_base = self.base
        self.external_depth += 1
        self.parse_subset()

    def push(self, text: str, line: int, col: int, entity: Entity | None, uri) -> None:
        self.frames.append(_Frame(self, entity, self.uri))
        self.s = _units(text)
        self.used = len(self.s)
        self.pos = 0
        self.line = line
        self.line_start = -col
        self.eof = True
        self._more = _nothing
        if entity is None or entity.value is None:
            self.uri = None if uri is None else str(uri)
            self.source = self.uri
            self.base = "" if uri is None else str(uri)
            self.resolved = True
        else:
            self.base = entity.declared
            self.resolved = not entity.declared

    def pop(self) -> Entity | None:
        frame = self.frames.pop()
        self.s = frame.s
        self.used = frame.used
        self.pos = frame.pos
        self.line = frame.line
        self.line_start = frame.line_start
        self.eof = frame.eof
        self._more = frame.more
        self.source = frame.source
        self.uri = frame.uri
        self.base = frame.base
        self.resolved = frame.resolved
        return frame.entity

    def parse_subset(self) -> None:
        while True:
            token = self.get_token(False)
            depth = len(self.frames)
            if token == "AttlistDecl":
                self.attlist_decl()
            elif token == "ElementDecl":
                self.element_decl()
            elif token == "EntityDecl":
                self.entity_decl()
            elif token == "NotationDecl":
                self.notation_decl()
            elif token == "Comment":
                self.cdata_or_comment(True)
            elif token == "PI":
                self.pi()
                if not self.frames:
                    self.doctype_pi = (self.pi_line, self.pi_col)
            elif token == "CondSectionStart":
                if self.parsing_internal:
                    self.dfail(self.pos - 3, _messages.XML_INVALID_CONDITIONAL_SECTION)
                self.cond_section()
            elif token == "CondSectionEnd":
                if self.cond_depth > 0:
                    self.cond_depth -= 1
                else:
                    self.dfail(self.pos - 3, _messages.XML_UNEXPECTED_CDATA_END)
            elif token == "RightBracket":
                if self.parsing_internal:
                    if self.cond_depth != 0:
                        self.dfail(self.pos, _messages.XML_UNCLOSED_CONDITIONAL_SECTION)
                    if not self.frames and self.subset_from >= 0:
                        self.subset = pairs(self.s[self.subset_from:self.pos - 1])
                    if self.get_token(False) != "GreaterThan":
                        self.dunexpected(self.pos, ">")
                else:
                    self.dfail(self.pos, _messages.XML_EXPECT_DTD_MARKUP)
                return
            elif token == "Eof":
                if self.parsing_internal and not self.free:
                    self.dfail(self.pos, _messages.XML_INCOMPLETE_DTD_CONTENT)
                if self.cond_depth != 0:
                    self.dfail(self.pos, _messages.XML_UNCLOSED_CONDITIONAL_SECTION)
                return
            del depth

    def get_token(self, need_ws: bool) -> str:
        self.ws_seen = False
        while True:
            pos = self.pos
            ch = self.at(pos)
            more = False
            if ch == NUL and pos >= self.used:
                more = True
            elif ch == NUL:
                self.dinvalid(pos)
            elif ch == "\n":
                self.ws_seen = True
                self.pos = pos + 1
                self.new_line(self.pos)
                continue
            elif ch == "\r":
                self.ws_seen = True
                if self.at(pos + 1) == "\n":
                    self.pos = pos + 2
                elif pos + 1 < self.used or self.eof:
                    self.pos = pos + 1
                else:
                    more = True
                if not more:
                    self.new_line(self.pos)
                    continue
            elif ch in "\t ":
                self.ws_seen = True
                self.pos = pos + 1
                continue
            elif ch == "%" and (self.used - pos < 2 or not is_ws(self.at(pos + 1))):
                if self.used - pos < 2:
                    more = True
                else:
                    if self.scanning == "CondSection3":
                        self.pos = pos + 1
                    else:
                        self.handle_reference(True, False, False)
                    continue
            if more:
                if self.eof or self.read_data() == 0:
                    if self.handle_end(False):
                        continue
                    if self.scanning == "SubsetContent":
                        return "Eof"
                    self.dfail(self.pos, _messages.XML_INCOMPLETE_DTD_CONTENT)
                continue
            if need_ws and not self.ws_seen and self.scanning != "ParamEntitySpace":
                self.dfail(pos, _messages.XML_EXPECTING_WHITE_SPACE.format(self.unexpected_text(pos)))
            self.token_start = pos
            while self.scanning == "ParamEntitySpace":
                self.ws_seen = True
                self.scanning = self.saved_scanning
            return getattr(self, "scan_" + self.scanning)()

    def ensure(self, count: int) -> bool:
        while self.used - self.pos < count:
            if self.read_data() == 0:
                return False
        return True

    def incomplete(self) -> None:
        self.dfail(self.pos, _messages.XML_INCOMPLETE_DTD_CONTENT)

    def scan_SubsetContent(self) -> str:
        while True:
            p = self.pos
            ch = self.at(p)
            if ch == "<" and p < self.used:
                c1 = self.at(p + 1)
                if c1 == "!":
                    c2 = self.at(p + 2)
                    if c2 == "E":
                        if self.at(p + 3) == "L":
                            if self.used - p < 9:
                                if self.read_data() == 0:
                                    self.dfail(self.used, _messages.XML_INCOMPLETE_DTD_CONTENT)
                                continue
                            if self.s[p + 4:p + 9] != "EMENT":
                                self.dfail(p, _messages.XML_EXPECT_DTD_MARKUP)
                            self.pos = p + 9
                            self.scanning = "QName"
                            self.next_scanning = "Element1"
                            return "ElementDecl"
                        if self.at(p + 3) == "N":
                            if self.used - p < 8:
                                if self.read_data() == 0:
                                    self.dfail(self.used, _messages.XML_INCOMPLETE_DTD_CONTENT)
                                continue
                            if self.s[p + 4:p + 8] != "TITY":
                                self.dfail(p, _messages.XML_EXPECT_DTD_MARKUP)
                            self.pos = p + 8
                            self.scanning = "Entity1"
                            return "EntityDecl"
                        if self.used - p < 4:
                            if self.read_data() == 0:
                                self.dfail(self.used, _messages.XML_INCOMPLETE_DTD_CONTENT)
                            continue
                        self.dfail(p, _messages.XML_EXPECT_DTD_MARKUP)
                    if c2 == "A":
                        if self.used - p < 9:
                            if self.read_data() == 0:
                                self.dfail(self.used, _messages.XML_INCOMPLETE_DTD_CONTENT)
                            continue
                        if self.s[p + 3:p + 9] != "TTLIST":
                            self.dfail(p, _messages.XML_EXPECT_DTD_MARKUP)
                        self.pos = p + 9
                        self.scanning = "QName"
                        self.next_scanning = "Attlist1"
                        return "AttlistDecl"
                    if c2 == "N":
                        if self.used - p < 10:
                            if self.read_data() == 0:
                                self.dfail(self.used, _messages.XML_INCOMPLETE_DTD_CONTENT)
                            continue
                        if self.s[p + 3:p + 10] != "OTATION":
                            self.dfail(p, _messages.XML_EXPECT_DTD_MARKUP)
                        self.pos = p + 10
                        self.scanning = "Name"
                        self.next_scanning = "Notation1"
                        return "NotationDecl"
                    if c2 == "[":
                        self.pos = p + 3
                        self.scanning = "CondSection1"
                        return "CondSectionStart"
                    if c2 == "-":
                        if self.at(p + 3) == "-":
                            self.pos = p + 4
                            return "Comment"
                        if self.used - p < 4:
                            if self.read_data() == 0:
                                self.dfail(self.used, _messages.XML_INCOMPLETE_DTD_CONTENT)
                            continue
                        self.dfail(p, _messages.XML_EXPECT_DTD_MARKUP)
                    if self.used - p < 3:
                        if self.read_data() == 0:
                            self.dfail(self.used, _messages.XML_INCOMPLETE_DTD_CONTENT)
                        continue
                    self.dfail(p + 2, _messages.XML_EXPECT_DTD_MARKUP)
                if c1 == "?":
                    self.pos = p + 2
                    return "PI"
                if self.used - p < 2:
                    if self.read_data() == 0:
                        self.dfail(self.used, _messages.XML_INCOMPLETE_DTD_CONTENT)
                    continue
                self.dfail(p, _messages.XML_EXPECT_DTD_MARKUP)
            if ch == "]" and p < self.used:
                if self.used - p < 2 and not self.eof:
                    if self.read_data() == 0:
                        self.dfail(self.used, _messages.XML_INCOMPLETE_DTD_CONTENT)
                    continue
                if self.at(p + 1) != "]":
                    self.pos = p + 1
                    self.scanning = "ClosingTag"
                    return "RightBracket"
                if self.used - p < 3 and not self.eof:
                    if self.read_data() == 0:
                        self.dfail(self.used, _messages.XML_INCOMPLETE_DTD_CONTENT)
                    continue
                if self.at(p + 2) == ">":
                    self.pos = p + 3
                    return "CondSectionEnd"
            if self.used - p == 0:
                if self.read_data() == 0:
                    self.dfail(self.used, _messages.XML_INCOMPLETE_DTD_CONTENT)
                continue
            self.dfail(p, _messages.XML_EXPECT_DTD_MARKUP)

    def scan_Name(self) -> str:
        self.scan_qname(False)
        self.scanning = self.next_scanning
        return "Name"

    def scan_QName(self) -> str:
        self.scan_qname(self.namespaces)
        self.scanning = self.next_scanning
        return "QName"

    def scan_Nmtoken(self) -> str:
        self.scan_nmtoken()
        self.scanning = self.next_scanning
        return "Nmtoken"

    def scan_Doctype1(self) -> str:
        ch = self.at(self.pos)
        if ch == "P":
            if not self.eat_keyword("UBLIC"):
                self.dfail(self.pos, _messages.XML_EXPECT_EXTERNAL_OR_CLOSE)
            self.next_scanning = "Doctype2"
            self.scanning = "PublicId1"
            return "PUBLIC"
        if ch == "S":
            if not self.eat_keyword("YSTEM"):
                self.dfail(self.pos, _messages.XML_EXPECT_EXTERNAL_OR_CLOSE)
            self.next_scanning = "Doctype2"
            self.scanning = "SystemId"
            return "SYSTEM"
        if ch == "[" and self.pos < self.used:
            self.pos += 1
            self.scanning = "SubsetContent"
            return "LeftBracket"
        if ch == ">" and self.pos < self.used:
            self.pos += 1
            self.scanning = "SubsetContent"
            return "GreaterThan"
        self.dfail(self.pos, _messages.XML_EXPECT_EXTERNAL_OR_CLOSE)

    def scan_Doctype2(self) -> str:
        ch = self.at(self.pos)
        if ch == "[" and self.pos < self.used:
            self.pos += 1
            self.scanning = "SubsetContent"
            return "LeftBracket"
        if ch == ">" and self.pos < self.used:
            self.pos += 1
            self.scanning = "SubsetContent"
            return "GreaterThan"
        self.dfail(self.pos, _messages.XML_EXPECT_SUB_OR_CLOSE)

    def scan_ClosingTag(self) -> str:
        if self.at(self.pos) != ">" or self.pos >= self.used:
            self.dunexpected(self.pos, ">")
        self.pos += 1
        self.scanning = "SubsetContent"
        return "GreaterThan"

    def scan_Element1(self) -> str:
        while True:
            p = self.pos
            ch = self.at(p)
            if ch == "(" and p < self.used:
                self.scanning = "Element2"
                self.pos = p + 1
                return "LeftParen"
            if ch == "E":
                if self.used - p < 5:
                    if self.read_data() == 0:
                        self.incomplete()
                    continue
                if self.s[p + 1:p + 5] == "MPTY":
                    self.pos = p + 5
                    self.scanning = "ClosingTag"
                    return "EMPTY"
            elif ch == "A":
                if self.used - p < 3:
                    if self.read_data() == 0:
                        self.incomplete()
                    continue
                if self.s[p + 1:p + 3] == "NY":
                    self.pos = p + 3
                    self.scanning = "ClosingTag"
                    return "ANY"
            self.dfail(p, _messages.XML_INVALID_CONTENT_MODEL)

    def scan_Element2(self) -> str:
        if self.at(self.pos) == "#":
            while self.used - self.pos < 7:
                if self.read_data() == 0:
                    self.incomplete()
            if self.s.startswith("PCDATA", self.pos + 1):
                self.pos += 7
                self.scanning = "Element6"
                return "PCDATA"
            self.dfail(self.pos + 1, _messages.XML_EXPECT_PC_DATA)
        self.scanning = "Element3"
        return "None"

    def scan_Element3(self) -> str:
        ch = self.at(self.pos)
        if ch == "(" and self.pos < self.used:
            self.pos += 1
            return "LeftParen"
        if ch == ">" and self.pos < self.used:
            self.pos += 1
            self.scanning = "SubsetContent"
            return "GreaterThan"
        self.scan_qname(self.namespaces)
        self.scanning = "Element4"
        return "QName"

    def scan_Element4(self) -> str:
        self.scanning = "Element5"
        ch = self.at(self.pos)
        token = {"*": "Star", "?": "QMark", "+": "Plus"}.get(ch)
        if token is None or self.pos >= self.used:
            return "None"
        if self.ws_seen:
            self.dfail(self.pos, _messages.XML_EXPECT_NO_WHITESPACE)
        self.pos += 1
        return token

    def scan_Element5(self) -> str:
        ch = self.at(self.pos)
        if self.pos < self.used:
            if ch == ",":
                self.pos += 1
                self.scanning = "Element3"
                return "Comma"
            if ch == "|":
                self.pos += 1
                self.scanning = "Element3"
                return "Or"
            if ch == ")":
                self.pos += 1
                self.scanning = "Element4"
                return "RightParen"
            if ch == ">":
                self.pos += 1
                self.scanning = "SubsetContent"
                return "GreaterThan"
        self.dfail(self.pos, _messages.XML_EXPECT_OP)

    def scan_Element6(self) -> str:
        ch = self.at(self.pos)
        if ch == ")" and self.pos < self.used:
            self.pos += 1
            self.scanning = "Element7"
            return "RightParen"
        if ch == "|" and self.pos < self.used:
            self.pos += 1
            self.next_scanning = "Element6"
            self.scanning = "QName"
            return "Or"
        self.dunexpected(self.pos, ")", "|")

    def scan_Element7(self) -> str:
        self.scanning = "ClosingTag"
        if self.at(self.pos) == "*" and self.pos < self.used and not self.ws_seen:
            self.pos += 1
            return "Star"
        return "None"

    def scan_Attlist1(self) -> str:
        if self.at(self.pos) == ">" and self.pos < self.used:
            self.pos += 1
            self.scanning = "SubsetContent"
            return "GreaterThan"
        if not self.ws_seen:
            self.dfail(self.pos, _messages.XML_EXPECTING_WHITE_SPACE.format(self.unexpected_text(self.pos)))
        self.scan_qname(self.namespaces)
        self.scanning = "Attlist2"
        return "QName"

    def scan_Attlist2(self) -> str:
        while True:
            p = self.pos
            ch = self.at(p)
            if ch == "(" and p < self.used:
                self.pos = p + 1
                self.scanning = "Nmtoken"
                self.next_scanning = "Attlist5"
                return "LeftParen"
            if ch == "C":
                if self.used - p < 5:
                    if self.read_data() == 0:
                        self.incomplete()
                    continue
                if self.s[p + 1:p + 5] != "DATA":
                    self.dfail(p, _messages.XML_INVALID_ATTRIBUTE_TYPE1)
                self.pos = p + 5
                self.scanning = "Attlist6"
                return "CDATA"
            if ch == "E":
                if self.used - p < 9:
                    if self.read_data() == 0:
                        self.incomplete()
                    continue
                self.scanning = "Attlist6"
                if self.s[p + 1:p + 5] != "NTIT":
                    self.dfail(p, _messages.XML_INVALID_ATTRIBUTE_TYPE.format(""))
                c5 = self.at(p + 5)
                if c5 == "I":
                    if self.s[p + 6:p + 8] != "ES":
                        self.dfail(p, _messages.XML_INVALID_ATTRIBUTE_TYPE.format(""))
                    self.pos = p + 8
                    return "ENTITIES"
                if c5 == "Y":
                    self.pos = p + 6
                    return "ENTITY"
                self.dfail(p, _messages.XML_INVALID_ATTRIBUTE_TYPE.format(""))
            if ch == "I":
                if self.used - p < 6:
                    if self.read_data() == 0:
                        self.incomplete()
                    continue
                self.scanning = "Attlist6"
                if self.at(p + 1) != "D":
                    self.dfail(p, _messages.XML_INVALID_ATTRIBUTE_TYPE.format(""))
                if self.at(p + 2) != "R":
                    self.pos = p + 2
                    return "ID"
                if self.s[p + 3:p + 5] != "EF":
                    self.dfail(p, _messages.XML_INVALID_ATTRIBUTE_TYPE.format(""))
                if self.at(p + 5) != "S":
                    self.pos = p + 5
                    return "IDREF"
                self.pos = p + 6
                return "IDREFS"
            if ch == "N":
                if self.used - p < 8 and not self.eof:
                    if self.read_data() == 0:
                        self.incomplete()
                    continue
                c1 = self.at(p + 1)
                if c1 == "O":
                    if self.s[p + 2:p + 8] != "TATION":
                        self.dfail(p, _messages.XML_INVALID_ATTRIBUTE_TYPE.format(""))
                    self.pos = p + 8
                    self.scanning = "Attlist3"
                    return "NOTATION"
                if c1 == "M":
                    if self.s[p + 2:p + 7] != "TOKEN":
                        self.dfail(p, _messages.XML_INVALID_ATTRIBUTE_TYPE.format(""))
                    self.scanning = "Attlist6"
                    if self.at(p + 7) == "S":
                        self.pos = p + 8
                        return "NMTOKENS"
                    self.pos = p + 7
                    return "NMTOKEN"
            self.dfail(p, _messages.XML_INVALID_ATTRIBUTE_TYPE.format(""))

    def scan_Attlist3(self) -> str:
        if self.at(self.pos) == "(" and self.pos < self.used:
            self.pos += 1
            self.scanning = "Name"
            self.next_scanning = "Attlist4"
            return "LeftParen"
        self.dunexpected(self.pos, "(")

    def scan_Attlist4(self) -> str:
        ch = self.at(self.pos)
        if ch == ")" and self.pos < self.used:
            self.pos += 1
            self.scanning = "Attlist6"
            return "RightParen"
        if ch == "|" and self.pos < self.used:
            self.pos += 1
            self.scanning = "Name"
            self.next_scanning = "Attlist4"
            return "Or"
        self.dunexpected(self.pos, ")", "|")

    def scan_Attlist5(self) -> str:
        ch = self.at(self.pos)
        if ch == ")" and self.pos < self.used:
            self.pos += 1
            self.scanning = "Attlist6"
            return "RightParen"
        if ch == "|" and self.pos < self.used:
            self.pos += 1
            self.scanning = "Nmtoken"
            self.next_scanning = "Attlist5"
            return "Or"
        self.dunexpected(self.pos, ")", "|")

    def scan_Attlist6(self) -> str:
        while True:
            p = self.pos
            ch = self.at(p)
            if ch in "\"'" and p < self.used:
                self.scan_literal(ATTRIBUTE_VALUE)
                self.scanning = "Attlist1"
                return "Literal"
            if ch == "#" and p < self.used:
                if self.used - p < 6:
                    if self.read_data() == 0:
                        self.incomplete()
                    continue
                c1 = self.at(p + 1)
                if c1 == "R":
                    if self.used - p < 9:
                        if self.read_data() == 0:
                            self.incomplete()
                        continue
                    if self.s[p + 2:p + 9] != "EQUIRED":
                        self.dfail(p, _messages.XML_EXPECT_ATT_TYPE)
                    self.pos = p + 9
                    self.scanning = "Attlist1"
                    return "REQUIRED"
                if c1 == "I":
                    if self.used - p < 8:
                        if self.read_data() == 0:
                            self.incomplete()
                        continue
                    if self.s[p + 2:p + 8] != "MPLIED":
                        self.dfail(p, _messages.XML_EXPECT_ATT_TYPE)
                    self.pos = p + 8
                    self.scanning = "Attlist1"
                    return "IMPLIED"
                if c1 == "F":
                    if self.s[p + 2:p + 6] != "IXED":
                        self.dfail(p, _messages.XML_EXPECT_ATT_TYPE)
                    self.pos = p + 6
                    self.scanning = "Attlist7"
                    return "FIXED"
            self.dfail(p, _messages.XML_EXPECT_ATT_TYPE)

    def scan_Attlist7(self) -> str:
        if self.at(self.pos) in "\"'" and self.pos < self.used:
            self.scan_literal(ATTRIBUTE_VALUE)
            self.scanning = "Attlist1"
            return "Literal"
        self.dunexpected(self.pos, '"', "'")

    def scan_Notation1(self) -> str:
        ch = self.at(self.pos)
        if ch == "P":
            if not self.eat_keyword("UBLIC"):
                self.dfail(self.pos, _messages.XML_EXPECT_EXTERNAL_OR_CLOSE)
            self.next_scanning = "ClosingTag"
            self.scanning = "PublicId1"
            return "PUBLIC"
        if ch == "S":
            if not self.eat_keyword("YSTEM"):
                self.dfail(self.pos, _messages.XML_EXPECT_EXTERNAL_OR_CLOSE)
            self.next_scanning = "ClosingTag"
            self.scanning = "SystemId"
            return "SYSTEM"
        self.dfail(self.pos, _messages.XML_EXPECT_EXTERNAL_OR_PUBLIC_ID)

    def scan_SystemId(self) -> str:
        if self.at(self.pos) not in "\"'" or self.pos >= self.used:
            self.dunexpected(self.pos, '"', "'")
        self.scan_literal(EXTERNAL_ID)
        self.scanning = self.next_scanning
        return "Literal"

    def scan_Entity1(self) -> str:
        if self.at(self.pos) == "%" and self.pos < self.used:
            self.pos += 1
            self.next_scanning = "Entity2"
            self.scanning = "Name"
            return "Percent"
        self.scan_qname(False)
        self.scanning = "Entity2"
        return "Name"

    def scan_Entity2(self) -> str:
        ch = self.at(self.pos)
        if ch == "P":
            if not self.eat_keyword("UBLIC"):
                self.dfail(self.pos, _messages.XML_EXPECT_EXTERNAL_OR_CLOSE)
            self.next_scanning = "Entity3"
            self.scanning = "PublicId1"
            return "PUBLIC"
        if ch == "S":
            if not self.eat_keyword("YSTEM"):
                self.dfail(self.pos, _messages.XML_EXPECT_EXTERNAL_OR_CLOSE)
            self.next_scanning = "Entity3"
            self.scanning = "SystemId"
            return "SYSTEM"
        if ch in "\"'" and self.pos < self.used:
            self.scan_literal(ENTITY_TEXT)
            self.scanning = "ClosingTag"
            return "Literal"
        self.dfail(self.pos, _messages.XML_EXPECT_EXTERNAL_ID_OR_ENTITY_VALUE)

    def scan_Entity3(self) -> str:
        if self.at(self.pos) == "N" and self.pos < self.used:
            if self.ensure(5) and self.s[self.pos + 1:self.pos + 5] == "DATA":
                self.pos += 5
                self.scanning = "Name"
                self.next_scanning = "ClosingTag"
                return "NData"
        self.scanning = "ClosingTag"
        return "None"

    def scan_PublicId1(self) -> str:
        if self.at(self.pos) not in "\"'" or self.pos >= self.used:
            self.dunexpected(self.pos, '"', "'")
        self.scan_literal(EXTERNAL_ID)
        self.scanning = "PublicId2"
        return "Literal"

    def scan_PublicId2(self) -> str:
        if self.at(self.pos) not in "\"'" or self.pos >= self.used:
            self.scanning = self.next_scanning
            return "None"
        self.scan_literal(EXTERNAL_ID)
        self.scanning = self.next_scanning
        return "Literal"

    def scan_CondSection1(self) -> str:
        if self.at(self.pos) != "I":
            self.dfail(self.pos, _messages.XML_EXPECT_IGNORE_OR_INCLUDE)
        self.pos += 1
        while True:
            p = self.pos
            if self.used - p < 5:
                if self.read_data() == 0:
                    self.incomplete()
                continue
            ch = self.at(p)
            if ch == "N":
                if self.used - p < 6:
                    if self.read_data() == 0:
                        self.incomplete()
                    continue
                if self.s[p + 1:p + 6] == "CLUDE" and not (is_name(self.at(p + 6)) or self.at(p + 6) == ":"):
                    self.next_scanning = "SubsetContent"
                    self.scanning = "CondSection2"
                    self.pos = p + 6
                    return "INCLUDE"
            elif ch == "G":
                if self.s[p + 1:p + 5] == "NORE" and not (is_name(self.at(p + 5)) or self.at(p + 5) == ":"):
                    self.next_scanning = "CondSection3"
                    self.scanning = "CondSection2"
                    self.pos = p + 5
                    return "IGNORE"
            self.dfail(p - 1, _messages.XML_EXPECT_IGNORE_OR_INCLUDE)

    def scan_CondSection2(self) -> str:
        if self.at(self.pos) != "[" or self.pos >= self.used:
            self.dunexpected(self.pos, "[")
        self.pos += 1
        self.scanning = self.next_scanning
        return "LeftBracket"

    def scan_CondSection3(self) -> str:
        depth = 0
        while True:
            p = self.pos
            while is_text(self.at(p)) and self.at(p) != "]":
                p += 1
            self.pos = p
            ch = self.at(p)
            more = False
            if p >= self.used:
                more = True
            elif ch in "\"'\t&":
                self.pos = p + 1
                continue
            elif ch == "\n":
                self.pos = p + 1
                self.new_line(self.pos)
                continue
            elif ch == "\r":
                if self.at(p + 1) == "\n":
                    self.pos = p + 2
                elif p + 1 < self.used or self.eof:
                    self.pos = p + 1
                else:
                    more = True
                if not more:
                    self.new_line(self.pos)
                    continue
            elif ch == "<":
                if self.used - p < 3:
                    more = True
                elif self.at(p + 1) != "!" or self.at(p + 2) != "[":
                    self.pos = p + 1
                    continue
                else:
                    depth += 1
                    self.pos = p + 3
                    continue
            elif ch == "]":
                if self.used - p < 3:
                    more = True
                elif self.at(p + 1) != "]" or self.at(p + 2) != ">":
                    self.pos = p + 1
                    continue
                elif depth > 0:
                    depth -= 1
                    self.pos = p + 3
                    continue
                else:
                    self.pos = p + 3
                    self.scanning = "SubsetContent"
                    return "CondSectionEnd"
            else:
                if is_high(ch):
                    if p + 1 >= self.used:
                        more = True
                    elif is_low(self.at(p + 1)):
                        self.pos = p + 2
                        continue
                    else:
                        self.dinvalid(p + 1)
                else:
                    self.dinvalid(p)
            if more:
                if self.eof or self.read_data() == 0:
                    if self.handle_end(False):
                        continue
                    self.dfail(self.pos, _messages.XML_UNCLOSED_CONDITIONAL_SECTION)

    def eat_keyword(self, rest: str) -> bool:
        if not self.ensure(6):
            return False
        if not self.s.startswith(rest, self.pos + 1):
            return False
        self.pos += 6
        return True

    def scan_qname(self, is_qname: bool) -> None:
        self.token_start = self.pos
        colon = -1
        while True:
            ch = self.at(self.pos)
            if (is_start(ch) or ch == ":") and self.pos < self.used:
                self.pos += 1
            elif self.pos + 1 >= self.used:
                if self.read_in_name():
                    continue
                self.dfail(self.pos, _messages.XML_UNEXPECTED_EOF.format("Name"))
            else:
                args = char_args(ch, self.at(self.pos + 1) if self.pos + 1 < self.used else NUL)
                self.dfail(self.pos, _messages.XML_BAD_START_NAME_CHAR.format(*args))
            while True:
                while is_name(self.at(self.pos)) and self.pos < self.used:
                    self.pos += 1
                if self.at(self.pos) == ":" and self.pos < self.used:
                    if is_qname:
                        if colon != -1:
                            self.dfail(self.pos, _messages.XML_BAD_NAME_CHAR.format(":", "0x3A"))
                        colon = self.pos - self.token_start
                        self.pos += 1
                        break
                    self.pos += 1
                    continue
                if self.pos >= self.used:
                    if self.read_in_name():
                        continue
                    if self.token_start == self.pos:
                        self.dfail(self.pos, _messages.XML_UNEXPECTED_EOF.format("Name"))
                self.colon = -1 if colon == -1 else self.token_start + colon
                return

    def read_in_name(self) -> bool:
        return self.read_data() != 0

    def scan_nmtoken(self) -> None:
        self.token_start = self.pos
        while True:
            while (is_name(self.at(self.pos)) or self.at(self.pos) == ":") and self.pos < self.used:
                self.pos += 1
            if self.pos < self.used:
                if self.pos - self.token_start == 0:
                    args = char_args(self.at(self.pos), self.at(self.pos + 1) if self.pos + 1 < self.used else NUL)
                    self.dfail(self.pos, _messages.XML_BAD_NAME_CHAR.format(*args))
                return
            if self.read_data() == 0:
                if self.pos - self.token_start > 0:
                    return
                self.dfail(self.pos, _messages.XML_UNEXPECTED_EOF.format("NmToken"))

    def name_string(self) -> str:
        return self.s[self.token_start:self.pos]

    def qualified(self, can_have_prefix: bool) -> str:
        if self.colon != -1 and not can_have_prefix:
            self.dfail(self.token_start, _messages.XML_COLON_IN_LOCAL_NAME.format(self.name_string()))
        self.atom()
        return self.name_string()

    def atom(self) -> None:
        if self.colon == -1:
            self.atoms.append(pairs(self.name_string()))
        else:
            self.atoms.append(pairs(self.s[self.colon + 1:self.pos]))
            self.atoms.append(pairs(self.s[self.token_start:self.colon]))

    def value(self) -> str:
        if not self.sb:
            return self.s[self.token_start:self.pos - 1]
        return "".join(self.sb)

    def scan_literal(self, kind: int) -> None:
        quote = self.at(self.pos)
        replace = " " if kind == ATTRIBUTE_VALUE else "\n"
        start_depth = len(self.frames)
        self.literal_line, self.literal_col = self.line, self.line_pos
        self.pos += 1
        self.token_start = self.pos
        sb: list[str] = []
        self.sb = sb
        while True:
            p = self.pos
            while is_attr(self.at(p)) and self.at(p) != "%":
                p += 1
            self.pos = p
            ch = self.at(p)
            if ch == quote and p < self.used and len(self.frames) == start_depth:
                if sb:
                    sb.append(self.s[self.token_start:p])
                self.pos = p + 1
                self.literal_quote = quote
                return
            if p > self.token_start:
                sb.append(self.s[self.token_start:p])
                self.token_start = p
            more = False
            if p >= self.used:
                more = True
            elif ch in "\"'>":
                self.pos = p + 1
                continue
            elif ch == "\n":
                self.pos = p + 1
                if self.normalize:
                    sb.append(replace)
                    self.token_start = self.pos
                self.new_line(self.pos)
                continue
            elif ch == "\r":
                if self.at(p + 1) == "\n":
                    if self.normalize:
                        sb.append(" " if kind == ATTRIBUTE_VALUE else "\n")
                        self.token_start = p + 2
                    self.pos = p + 2
                elif p + 1 == self.used:
                    more = True
                else:
                    self.pos = p + 1
                    if self.normalize:
                        sb.append(replace)
                        self.token_start = self.pos
                if not more:
                    self.new_line(self.pos)
                    continue
            elif ch == "\t":
                if kind == ATTRIBUTE_VALUE and self.normalize:
                    sb.append(" ")
                    self.token_start += 1
                self.pos = p + 1
                continue
            elif ch == "<":
                if kind == ATTRIBUTE_VALUE:
                    self.dfail(p, _messages.XML_BAD_ATTRIBUTE_CHAR.format("<", "0x3C"))
                self.pos = p + 1
                continue
            elif ch == "%":
                if kind != ENTITY_TEXT:
                    self.pos = p + 1
                    continue
                self.handle_reference(True, True, False)
                self.token_start = self.pos
                continue
            elif ch == "&":
                if kind == EXTERNAL_ID:
                    self.pos = p + 1
                    continue
                if p + 1 == self.used:
                    more = True
                elif self.at(p + 1) == "#":
                    end = self.numeric_ref()
                    sb.append(pairs_text(self.s[p:end]))
                    self.pos = end
                    self.token_start = end
                    continue
                else:
                    end = self.named_ref()
                    if kind == ATTRIBUTE_VALUE:
                        if end >= 0:
                            sb.append(_NAMED[self.s[p + 1:end - 1]])
                            self.pos = end
                            self.token_start = end
                            continue
                        self.handle_reference(False, True, True)
                        self.token_start = self.pos
                        continue
                    if end >= 0:
                        self.token_start = p
                        self.pos = end
                        continue
                    sb.append("&")
                    self.pos = p + 1
                    self.token_start = self.pos
                    name = self.scan_entity_name()
                    self.verify(name, False, False, False)
                    continue
            else:
                if is_high(ch):
                    if p + 1 >= self.used:
                        more = True
                    elif is_low(self.at(p + 1)):
                        self.pos = p + 2
                        continue
                    else:
                        self.dinvalid(p + 1)
                else:
                    self.dinvalid(p)
            if more:
                if self.eof or self.read_data() == 0:
                    if kind == EXTERNAL_ID or not self.handle_end(True):
                        self.dfail(self.pos, _messages.XML_UNCLOSED_QUOTE)
                self.token_start = self.pos

    def scan_entity_name(self) -> str:
        try:
            self.scan_qname(False)
        except _Stop as stop:
            self.dfail_at(_messages.XML_ERROR_PARSING_ENTITY_NAME, stop.error.line_number, stop.error.line_position)
        if self.at(self.pos) != ";" or self.pos >= self.used:
            self.dunexpected(self.pos, ";")
        name = self.qualified(False)
        self.pos += 1
        return name

    def handle_reference(self, param: bool, in_literal: bool, in_attribute: bool) -> bool:
        self.pos += 1
        name = self.scan_entity_name()
        start = self.pos - len(name) - 1
        if param and self.parsing_internal and not self.top_level:
            self.dfail(start, _messages.XML_INVALID_PAR_ENTITY_REF)
        entity = self.verify(name, param, True, in_attribute)
        if entity is None:
            return False
        message = _messages.XML_RECURSIVE_PAR_ENTITY if param else _messages.XML_RECURSIVE_GEN_ENTITY
        if entity.in_progress:
            self.dfail(start, message.format(pairs(name)))
        if entity.value is None:
            if self.load_external is None:
                return False
            found = self.load_external(entity.public, entity.system, entity.name, None, entity.base)
            if found is None:
                self.fail(_messages.XML_CANNOT_RESOLVE_ENTITY.format(pairs(name)))
            if any(f.entity is entity for f in self.frames):
                raise _Stop(XmlException(message.format(pairs(name)), None, self.line, self.line_pos, str(found[1])))
            text, uri, line, col = found
            self.push(text, line, col, entity, uri)
            self.external_depth += 1
        else:
            if any(f.entity is entity for f in self.frames):
                raise _Stop(XmlException(message.format(pairs(name)), None, self.line, self.line_pos, entity.declared))
            if not entity.value:
                return False
            self.push(entity.value, entity.line, entity.col, entity, None)
        if param and not in_literal and self.scanning != "ParamEntitySpace":
            self.saved_scanning = self.scanning
            self.scanning = "ParamEntitySpace"
        return True

    def handle_end(self, in_literal: bool) -> bool:
        if not self.frames:
            return False
        entity = self.pop()
        if entity is None:
            if self.scanning == "ParamEntitySpace":
                self.scanning = self.saved_scanning
            return False
        if entity.value is None:
            self.external_depth -= 1
        if not in_literal and self.scanning != "ParamEntitySpace":
            self.saved_scanning = self.scanning
            self.scanning = "ParamEntitySpace"
        return True

    def verify(self, name: str, param: bool, must: bool, in_attribute: bool) -> Entity | None:
        entity = (self.params if param else self.general).get(pairs(name))
        start = self.pos - len(name) - 1
        if entity is None:
            if not param and must and self.parsing_internal:
                self.dfail(start, _messages.XML_UNDECLARED_ENTITY.format(pairs(name)))
            return None
        if entity.ndata is not None:
            self.dfail(start, _messages.XML_UNPARSED_ENTITY_REF.format(pairs(name)))
        if in_attribute and entity.value is None:
            self.dfail(start, _messages.XML_EXTERNAL_ENTITY_IN_ATT_VALUE.format(pairs(name)))
        return entity

    def external_id(self, kind: str, decl: str) -> tuple[str | None, str | None]:
        key_line, key_col = self.line, self.line_pos - 6
        public = system = None
        if self.get_token(True) != "Literal":
            self.dunexpected(self.pos, '"', "'")
        if kind == "SYSTEM":
            system = self.value()
            if "#" in system:
                self.dfail(self.pos - len(system) - 1,
                           _messages.XML_FRAGMENT_ID.format(pairs(system[system.index("#"):]), pairs(system)))
            if decl == "DOCTYPE":
                self.doctype_attribute("SYSTEM", system, key_line, key_col)
        else:
            public = self.value()
            for i, ch in enumerate(public):
                if ch not in PUBID:
                    self.pos = self.pos - 1 - len(public) + i
                    args = char_args(ch, public[i + 1] if i + 1 < len(public) else NUL)
                    self.dfail(self.pos, _messages.XML_INVALID_CHARACTER.format(*args))
            if decl == "DOCTYPE":
                self.doctype_attribute("PUBLIC", public, key_line, key_col)
                if self.get_token(False) == "Literal":
                    if not self.ws_seen:
                        self.dfail_at(_messages.XML_EXPECTING_WHITE_SPACE.format(self.literal_quote),
                                      self.literal_line, self.literal_col)
                    system = self.value()
                    self.doctype_attribute("SYSTEM", system, key_line, key_col)
                else:
                    self.dunexpected(self.pos, '"', "'")
            elif self.get_token(False) == "Literal":
                if not self.ws_seen:
                    self.dfail_at(_messages.XML_EXPECTING_WHITE_SPACE.format(self.literal_quote),
                                  self.literal_line, self.literal_col)
                system = self.value()
            elif decl != "NOTATION":
                self.dunexpected(self.pos, '"', "'")
        if decl == "DOCTYPE":
            self.public_id = None if public is None else pairs(public)
            self.system_id = None if system is None else pairs(system)
        return public, system

    def partial_attributes(self) -> dict | None:
        if not self.doctype_attributes:
            return None
        return {"attrs": [a.name for a in self.doctype_attributes]}

    def doctype_attribute(self, name: str, value: str, line: int, col: int) -> None:
        self.doctype_attributes.append(PseudoAttribute(
            name, pairs(value), self.literal_quote, line, col, self.literal_line, self.literal_col + 1))

    def entity_decl(self) -> None:
        param = False
        token = self.get_token(True)
        if token == "Percent":
            param = True
            if self.get_token(True) != "Name":
                self.internal_error()
            token = "Name"
        if token != "Name":
            self.internal_error()
        name = pairs(self.qualified(False))
        entity = Entity(name, param)
        entity.external = not self.parsing_internal
        self.touch_base()
        entity.base = self.base
        entity.declared = self.external_base
        table = self.params if param else self.general
        if name not in table:
            table[name] = entity
        entity.in_progress = True
        token = self.get_token(True)
        if token in ("PUBLIC", "SYSTEM"):
            public, system = self.external_id(token, "EntityDecl")
            entity.system = None if system is None else pairs(system)
            entity.public = None if public is None else pairs(public)
            if self.get_token(False) == "NData":
                if param:
                    self.dunexpected(self.pos - 5, ">")
                if not self.ws_seen:
                    self.dfail(self.pos - 5, _messages.XML_EXPECTING_WHITE_SPACE.format("NDATA"))
                if self.get_token(True) != "Name":
                    self.internal_error()
                entity.ndata = pairs(self.qualified(False))
        elif token == "Literal":
            entity.value = pairs(self.value())
            entity.line = self.literal_line
            entity.col = self.literal_col + 1
        else:
            self.internal_error()
        if self.get_token(False) == "GreaterThan":
            entity.in_progress = False
            return
        self.internal_error()

    def notation_decl(self) -> None:
        if self.get_token(True) != "Name":
            self.internal_error()
        self.qualified(False)
        token = self.get_token(True)
        if token in ("SYSTEM", "PUBLIC"):
            self.external_id(token, "NOTATION")
        else:
            self.internal_error()
        if self.get_token(False) != "GreaterThan":
            self.internal_error()

    def attlist_decl(self) -> None:
        if self.get_token(True) != "QName":
            self.internal_error()
        self.atom()
        last = None
        while True:
            token = self.get_token(False)
            if token == "GreaterThan":
                if last is not None and last[0] == "xml:space" and last[1] != "LeftParen":
                    self.dfail_at(_messages.XML_ENUMERATION_REQUIRED, last[2], last[3])
                return
            if token != "QName":
                self.internal_error()
            self.atom()
            name = self.name_string()
            line, col = self.line, self.line_pos - (self.pos - self.token_start)
            last = [name, self.attlist_type(), line, col]
            self.attlist_default()

    def attlist_type(self) -> str:
        token = self.get_token(True)
        if token in ATTRIBUTE_TYPES:
            if token != "NOTATION":
                return token
            if self.get_token(True) != "LeftParen":
                self.internal_error()
            if self.get_token(False) != "Name":
                self.internal_error()
            while True:
                token = self.get_token(False)
                if token == "Or":
                    if self.get_token(False) != "Name":
                        self.internal_error()
                    continue
                if token == "RightParen":
                    return "NOTATION"
                self.internal_error()
        if token == "LeftParen":
            if self.get_token(False) != "Nmtoken":
                self.internal_error()
            while True:
                token = self.get_token(False)
                if token == "Or":
                    if self.get_token(False) != "Nmtoken":
                        self.internal_error()
                    continue
                if token == "RightParen":
                    return "LeftParen"
                self.internal_error()
        self.internal_error()

    def attlist_default(self) -> None:
        token = self.get_token(True)
        if token in ("REQUIRED", "IMPLIED"):
            return
        if token == "FIXED":
            if self.get_token(True) != "Literal":
                self.internal_error()
            return
        if token != "Literal":
            self.internal_error()

    def element_decl(self) -> None:
        if self.get_token(True) != "QName":
            self.internal_error()
        self.atom()
        token = self.get_token(True)
        if token == "LeftParen":
            token = self.get_token(False)
            if token == "PCDATA":
                self.mixed_content()
            elif token == "None":
                self.element_only_content()
            else:
                self.internal_error()
        elif token not in ("EMPTY", "ANY"):
            self.internal_error()
        if self.get_token(False) != "GreaterThan":
            self.dunexpected(self.pos, ">")

    def element_only_content(self) -> None:
        frames = [None]
        schema = ["None"]
        while True:
            token = self.get_token(False)
            if token == "QName":
                self.atom()
                self.how_many()
            elif token == "LeftParen":
                frames.append(None)
                schema.append("None")
                continue
            elif token == "GreaterThan":
                self.dfail(self.pos, _messages.XML_INVALID_CONTENT_MODEL)
            else:
                self.internal_error()
            while True:
                token = self.get_token(False)
                if token == "Comma":
                    if schema[-1] == "Or":
                        self.dfail(self.pos, _messages.XML_INVALID_CONTENT_MODEL)
                    schema[-1] = "Comma"
                    break
                if token == "Or":
                    if schema[-1] == "Comma":
                        self.dfail(self.pos, _messages.XML_INVALID_CONTENT_MODEL)
                    schema[-1] = "Or"
                    break
                if token == "RightParen":
                    self.how_many()
                    frames.pop()
                    schema.pop()
                    if not frames:
                        return
                    continue
                if token == "GreaterThan":
                    self.dfail(self.pos, _messages.XML_INVALID_CONTENT_MODEL)
                self.internal_error()

    def how_many(self) -> None:
        self.get_token(False)

    def mixed_content(self) -> None:
        names = False
        while True:
            token = self.get_token(False)
            if token == "RightParen":
                if self.get_token(False) == "Star" and names:
                    return
                if names:
                    self.dunexpected(self.pos, "*")
                return
            if token == "Or":
                names = True
                if self.get_token(False) != "QName":
                    self.internal_error()
                self.atom()
                continue
            self.internal_error()

    def cond_section(self) -> None:
        token = self.get_token(False)
        if token == "INCLUDE":
            if self.get_token(False) != "LeftBracket":
                self.internal_error()
            self.cond_depth += 1
        elif token == "IGNORE":
            if self.get_token(False) != "LeftBracket":
                self.internal_error()
            if self.get_token(False) != "CondSectionEnd":
                self.internal_error()
        else:
            self.internal_error()


_NAMED = {"amp": "&", "apos": "'", "quot": '"', "lt": "<", "gt": ">"}


def _nothing() -> str:
    return ""


def pairs_text(ref: str) -> str:
    body = ref[2:-1]
    code = int(body[1:], 16) if body[:1] == "x" else int(body)
    if code <= 0xFFFF:
        return chr(code)
    v = code - 0x10000
    return chr((0xD800 + v // 1024) & 0xFFFF) + chr((0xDC00 + v % 1024) & 0xFFFF)
