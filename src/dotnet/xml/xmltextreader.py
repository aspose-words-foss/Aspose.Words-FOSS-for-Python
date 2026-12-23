from __future__ import annotations

import io
import itertools
import re
from collections import deque

from dotnet.encoding import TextReader
from dotnet.exceptions import ArgumentException, XmlException
from dotnet.xml._chars import CHAR_DATA, NAME_CLASS, NAME_START_CLASS, PROPERTIES
from dotnet.xml._diagnose import DOCUMENT, ELEMENT, Element
from dotnet.xml._buffer import _Stop
from dotnet.xml._input import SurrogateCode, UnsupportedEbcdic
from dotnet.xml._names import NS_XML, NS_XMLNS, XML, XMLNS
from dotnet.xml.readstate import ReadState
from dotnet.xml._types import STREAM
from dotnet.xml._scanner import BAD, END, Malformed, Scanner, Undecodable
from dotnet.xml.nametable import NameTable
from dotnet.xml.xmlnodetype import XmlNodeType
from dotnet.xml.xmlreader import XmlReader
from dotnet.xml import _fast_xml
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidCastException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NullReferenceException
    from dotnet.xml import _messages
    from dotnet.xml._diagnose import Diagnoser
    from dotnet.xml._dtdparser import DtdParser
    from dotnet.xml._dtdparser import Entity
    from dotnet.xml._input import StreamInput
    from dotnet.xml._input import StringInput
    from dotnet.xml._input import TextInput
    from dotnet.xml._input import pairs as _pairs
    from dotnet.xml._scanner import advance
    from dotnet.xml._scanner import units
    from dotnet.xml.dtdprocessing import DtdProcessing
    from dotnet.xml.entityhandling import EntityHandling
    from dotnet.xml.whitespacehandling import WhitespaceHandling
    from dotnet.xml.xmlnamespacemanager import XmlNamespaceManager
    from dotnet.xml.xmlnamespacescope import XmlNamespaceScope
    from dotnet.xml.xmlnametable import XmlNameTable
    from dotnet.xml.xmlparsercontext import XmlParserContext
    from dotnet.xml.xmlresolver import XmlResolver
    from dotnet.xml.xmlspace import XmlSpace
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidCastException = _lazy_import(globals(), 'InvalidCastException', 'dotnet.exceptions', 'InvalidCastException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NullReferenceException = _lazy_import(globals(), 'NullReferenceException', 'dotnet.exceptions', 'NullReferenceException')
    _messages = _lazy_import(globals(), '_messages', 'dotnet.xml', '_messages')
    Diagnoser = _lazy_import(globals(), 'Diagnoser', 'dotnet.xml._diagnose', 'Diagnoser')
    DtdParser = _lazy_import(globals(), 'DtdParser', 'dotnet.xml._dtdparser', 'DtdParser')
    StreamInput = _lazy_import(globals(), 'StreamInput', 'dotnet.xml._input', 'StreamInput')
    StringInput = _lazy_import(globals(), 'StringInput', 'dotnet.xml._input', 'StringInput')
    TextInput = _lazy_import(globals(), 'TextInput', 'dotnet.xml._input', 'TextInput')
    _pairs = _lazy_import(globals(), '_pairs', 'dotnet.xml._input', 'pairs')
    advance = _lazy_import(globals(), 'advance', 'dotnet.xml._scanner', 'advance')
    units = _lazy_import(globals(), 'units', 'dotnet.xml._scanner', 'units')
    DtdProcessing = _lazy_import(globals(), 'DtdProcessing', 'dotnet.xml.dtdprocessing', 'DtdProcessing')
    EntityHandling = _lazy_import(globals(), 'EntityHandling', 'dotnet.xml.entityhandling', 'EntityHandling')
    WhitespaceHandling = _lazy_import(globals(), 'WhitespaceHandling', 'dotnet.xml.whitespacehandling', 'WhitespaceHandling')
    XmlNamespaceManager = _lazy_import(globals(), 'XmlNamespaceManager', 'dotnet.xml.xmlnamespacemanager', 'XmlNamespaceManager')
    XmlSpace = _lazy_import(globals(), 'XmlSpace', 'dotnet.xml.xmlspace', 'XmlSpace')

_WS = " \t\r\n"
_NAME_END = re.compile(r"[ \t\r\n/>]")
_ATTR = re.compile(r"[ \t\r\n]+([^ \t\r\n=/>]+)[ \t\r\n]*=[ \t\r\n]*([\"'])(.*?)\2", re.S)
_REF = re.compile(r"&(#x[0-9A-Fa-f]*|#[0-9]*|[^;&]*);")
_PI_TARGET = re.compile(r"[ \t\r\n?]")
_DECL_ATTR = re.compile(r"([ \t\r\n]*)([A-Za-z]+)([ \t\r\n]*=[ \t\r\n]*)(?:\"([^\"]*)\"|'([^']*)')")
_QNAME = re.compile(f"[{NAME_START_CLASS}][{NAME_CLASS}]*(?::[{NAME_START_CLASS}][{NAME_CLASS}]*)?")
_NCNAME = re.compile(f"[{NAME_START_CLASS}][{NAME_CLASS}]*")
_LOOSE = re.compile(f"[{NAME_START_CLASS}:][{NAME_CLASS}:]*")
_REF_OR_LT = re.compile(r"&(#x[0-9A-Fa-f]*|#[0-9]*|[^;&]*);|<|&")
_TEXT_DECL = re.compile(r"<\?xml[ \t\r\n](?:[^?]|\?(?!>))*\?>")
_PREDEFINED = {"lt": "<", "gt": ">", "amp": "&", "apos": "'", "quot": '"'}
_WRAP = "_x"
_WRAP_START = "<" + _WRAP + ">"
_WRAP_END = "</" + _WRAP + ">"
_END = object()
_KEEP = object()
_UNFOLLOWED = "dotnet.xml cannot read this document as .NET does."
_TAG_CACHE_SIZE = 4096
_SHARED_TAGS: dict[tuple, tuple] = {}
_SHARED_TOKEN = 1 << 12
_VALID_DECLARATIONS: set[tuple] = set()
_TAG_CACHE_TOKEN = 512


class _Raise:

    __slots__ = ("error",)

    def __init__(self, error: BaseException) -> None:
        self.error = error


class _Foreign(Exception):

    def __init__(self, error: BaseException) -> None:
        super().__init__()
        self.error = error


class _Failure(Exception):

    def __init__(self, nodes: list, error: XmlException | None, base: int = 0, partial: dict | None = None) -> None:
        super().__init__()
        self.nodes = nodes
        self.error = error
        self.base = base
        self.partial = partial


class _Attr:

    __slots__ = ("name", "local", "prefix", "ns", "value", "raw", "quote", "chunks", "_where", "_pos")

    type = XmlNodeType.Attribute
    depth = None

    def __init__(self, name: str, local: str, prefix: str, value: str, quote: str,
                 where: tuple | None = None, pos: tuple | None = None) -> None:
        self.name = name
        self.local = local
        self.prefix = prefix
        self.ns = ""
        self.value = value
        self.raw = value
        self.quote = quote
        self.chunks: list | None = None
        self._where = where
        self._pos = pos

    def _position(self) -> tuple[int, int, int, int]:
        pos = self._pos
        if pos is None:
            token, line, col, index = self._where
            m = next(itertools.islice(_ATTR.finditer(token, _NAME_END.search(token, 1).start()), index, None))
            pos = self._pos = _offset(token, line, col, m.start(1)) + _offset(token, line, col, m.start(3))
        return pos

    @property
    def line(self) -> int:
        return self._position()[0]

    @property
    def col(self) -> int:
        return self._position()[1]

    @property
    def vline(self) -> int:
        return self._position()[2]

    @property
    def vcol(self) -> int:
        return self._position()[3]


class _Chunk:

    __slots__ = ("type", "name", "local", "value", "line", "col", "depth", "entity")

    prefix = ""
    ns = ""
    quote = '"'

    def __init__(self, node_type: XmlNodeType, name: str, value: str, line: int, col: int, depth: int) -> None:
        self.type = node_type
        self.name = name
        self.local = name
        self.value = value
        self.line = line
        self.col = col
        self.depth = depth
        self.entity = None


class _Frame:

    __slots__ = ("scanner", "entity", "manual", "level", "opened", "end", "base", "text", "line", "col")

    def __init__(self, scanner: Scanner, entity: Entity | None, manual: bool, level: int, opened: int) -> None:
        self.scanner = scanner
        self.entity = entity
        self.manual = manual
        self.level = level
        self.opened = opened
        self.end = (0, 0)
        self.base = ""
        self.text = ""
        self.line = 1
        self.col = 1


class _WrappedInput:

    def __init__(self, inner) -> None:
        self.inner = inner
        self._stage = 0

    def read(self) -> str:
        if self._stage == 0:
            self._stage = 1
            return _WRAP_START
        if self._stage == 1:
            text = self.inner.read()
            if text:
                return text
            self._stage = 2
            return _WRAP_END
        return ""


class _WrappedScanner(Scanner):

    def __init__(self, source, line: int = 1, col: int = 1) -> None:
        super().__init__(source)
        self.line = line
        self.col = col

    def next(self) -> str | None:
        line, col = self.line, self.col
        token = super().next()
        if token == _WRAP_START or token == _WRAP_END:
            self.line, self.col = line, col
            return self.next()
        return token


class _EntityScanner(_WrappedScanner):

    def __init__(self, text: str, line: int, col: int) -> None:
        super().__init__(StringInput(_WRAP_START + text + _WRAP_END), line, col)


class XmlTextReader(XmlReader):

    def __init__(self, *args) -> None:
        self._nt: XmlNameTable = NameTable()
        context: XmlParserContext | None = None
        fragment = XmlNodeType.Document
        if len(args) == 3:
            source, fragment, context = args
            fragment = XmlNodeType(fragment)
            if context is not None and context._name_table is not None:
                self._nt = context._name_table
            self._input = StringInput(source) if isinstance(source, str) else StreamInput(source)
        else:
            source = args[0]
            if source is None:
                raise NullReferenceException()
            if len(args) == 2:
                self._nt = args[1]
            if isinstance(source, (TextReader, io.TextIOBase)):
                self._input = TextInput(source)
            else:
                self._input = StreamInput(source)
                try:
                    self._input.prime()
                except SurrogateCode:
                    raise XmlException(_messages.XML_INVALID_CHAR_IN_THIS_ENCODING, None, 0, 0, None) from None
                except UnsupportedEbcdic:
                    raise XmlException(_messages.XML_UNKNOWN_ENCODING.format("ebcdic"), None, 1, 1, "") from None
        self._context = context
        self._decided = False
        if fragment not in (XmlNodeType.Document, XmlNodeType.Element, XmlNodeType.Attribute):
            raise XmlException(_messages.XML_PARTIAL_CONTENT_NODE_TYPE_NOT_SUPPORTED_EX.format(fragment.name))
        self._fragment = fragment
        nt = self._nt
        nt.add("")
        self._xml = nt.add(XML)
        self._xmlns = nt.add(XMLNS)
        self._ns_xml = nt.add(NS_XML)
        self._ns_xmlns = nt.add(NS_XMLNS)
        if context is not None and context._namespace_manager is not None:
            self._nsmgr = context._namespace_manager
        else:
            self._nsmgr = XmlNamespaceManager(nt)
        space = XmlSpace.None_ if context is None else context._xml_space
        lang = "" if context is None else context._xml_lang
        self._contexts: list[tuple[XmlSpace, str]] = [(space, lang)]
        self._namespaces = True
        self._normalization = False
        self._whitespace = WhitespaceHandling.All
        self._entity_handling = EntityHandling.ExpandCharEntities
        self._dtd_processing = DtdProcessing.Parse
        self._resolver: XmlResolver | None = None
        self._dtd: DtdParser | None = None
        self._standalone = False
        self._state = ReadState.Initial
        if fragment == XmlNodeType.Element:
            scanner = _WrappedScanner(_WrappedInput(self._input))
        else:
            scanner = Scanner(self._input)
        self._frames = [_Frame(scanner, None, False, 0, 0)]
        if context is not None:
            self._frames[0].base = context._base_uri
        self._eof_position: tuple[int, int] | None = None
        self._elements: list[tuple[str, str, str, str, int, int]] = []
        self._level = 0
        self._resolve = False
        self._root_seen = False
        self._names_seen: set[str] = set()
        self._leak: list[_Attr] = []
        self._loaded: tuple | None = None
        self._base_uri = "" if context is None else context._base_uri
        self._stale: dict[int, object] = {}
        self._quotes: dict[int, str] = {}
        self._partial = None
        self._tags: dict[str, tuple] = {}
        self._held: list[str] | None = None
        self._held_line = 0
        self._held_col = 0
        self._gen = self._attribute_fragment() if fragment == XmlNodeType.Attribute else self._run()
        self._clear(XmlNodeType.None_, 0, 0)

    def _clear(self, node_type: XmlNodeType, line: int, col: int) -> None:
        self._type = node_type
        self._name = ""
        self._local = ""
        self._prefix = ""
        self._ns = ""
        self._value = ""
        self._depth = self._level
        self._empty = False
        self._line = line
        self._col = col
        self._attrs: list[_Attr] = self._leak
        self._leak = []
        self._at = -1
        self._view = None
        self._quote = '"'

    @property
    def node_type(self) -> XmlNodeType:
        view = self._view
        return self._type if view is None else view.type

    @property
    def name(self) -> str:
        view = self._view
        return self._name if view is None else self._nt.add(view.name)

    @property
    def local_name(self) -> str:
        view = self._view
        return self._local if view is None else view.local

    @property
    def prefix(self) -> str:
        view = self._view
        return self._prefix if view is None else view.prefix

    @property
    def namespace_uri(self) -> str:
        view = self._view
        return self._ns if view is None else view.ns

    @property
    def value(self) -> str:
        view = self._view
        return self._value if view is None else view.value

    @property
    def depth(self) -> int:
        view = self._view
        if view is None:
            return self._depth
        return self._depth + 1 if view.depth is None else view.depth

    @property
    def is_empty_element(self) -> bool:
        return self._empty and self._view is None

    @property
    def has_value(self) -> bool:
        return self.node_type in _HAS_VALUE

    @property
    def is_default(self) -> bool:
        return False

    @property
    def quote_char(self) -> str:
        view = self._view
        if view is None:
            return self._quote if self._type == XmlNodeType.Attribute else '"'
        return view.quote

    @property
    def xml_space(self) -> XmlSpace:
        return self._contexts[-1][0]

    @property
    def xml_lang(self) -> str:
        return self._contexts[-1][1]

    @property
    def line_number(self) -> int:
        view = self._view
        return self._line if view is None else view.line

    @property
    def line_position(self) -> int:
        view = self._view
        return self._col if view is None else view.col

    def has_line_info(self) -> bool:
        return True

    def _line_info(self) -> tuple[int, int]:
        return self.line_number, self.line_position

    def _namespaces_on(self) -> bool:
        return self._namespaces

    @property
    def attribute_count(self) -> int:
        return len(self._attrs)

    def _attribute_count(self) -> int:
        return len(self._attrs)

    @property
    def _read_state(self) -> ReadState:
        return self._state

    @property
    def read_state(self) -> ReadState:
        return self._state

    @property
    def EOF(self) -> bool:
        return self._state == ReadState.EndOfFile

    @property
    def base_uri(self) -> str:
        return self._base_uri

    @property
    def name_table(self) -> XmlNameTable:
        return self._nt

    @property
    def encoding(self):
        return self._input.encoding if self._state in (ReadState.Interactive,) else None

    @property
    def can_resolve_entity(self) -> bool:
        return True

    @property
    def namespaces(self) -> bool:
        return self._namespaces

    @namespaces.setter
    def namespaces(self, value: bool) -> None:
        if self._state != ReadState.Initial:
            raise InvalidOperationException(_messages.XML_INVALID_OPERATION)
        self._namespaces = value

    @property
    def normalization(self) -> bool:
        return self._normalization

    @normalization.setter
    def normalization(self, value: bool) -> None:
        if self._state == ReadState.Closed:
            raise InvalidOperationException(_messages.XML_INVALID_OPERATION)
        self._normalization = value

    @property
    def whitespace_handling(self) -> WhitespaceHandling:
        return self._whitespace

    @whitespace_handling.setter
    def whitespace_handling(self, value: WhitespaceHandling) -> None:
        if self._state == ReadState.Closed:
            raise InvalidOperationException(_messages.XML_INVALID_OPERATION)
        if value not in (WhitespaceHandling.All, WhitespaceHandling.Significant, WhitespaceHandling.None_):
            raise XmlException(_messages.XML_WHITESPACE_HANDLING)
        self._whitespace = WhitespaceHandling(value)

    @property
    def entity_handling(self) -> EntityHandling:
        return self._entity_handling

    @entity_handling.setter
    def entity_handling(self, value: EntityHandling) -> None:
        if value not in (EntityHandling.ExpandEntities, EntityHandling.ExpandCharEntities):
            raise XmlException(_messages.XML_ENTITY_HANDLING)
        self._entity_handling = EntityHandling(value)

    @property
    def dtd_processing(self) -> DtdProcessing:
        return self._dtd_processing

    @dtd_processing.setter
    def dtd_processing(self, value: DtdProcessing) -> None:
        unsigned = int(value) & 0xFFFFFFFF
        if unsigned > DtdProcessing.Parse:
            raise ArgumentOutOfRangeException("value", unsigned, _messages.ARGUMENT_OUT_OF_RANGE_GREATER.format(
                "value", unsigned, int(DtdProcessing.Parse)))
        self._dtd_processing = DtdProcessing(value)

    @property
    def prohibit_dtd(self) -> bool:
        return self._dtd_processing == DtdProcessing.Prohibit

    @prohibit_dtd.setter
    def prohibit_dtd(self, value: bool) -> None:
        self.dtd_processing = DtdProcessing.Prohibit if value else DtdProcessing.Parse

    def _set_resolver(self, value: XmlResolver | None) -> None:
        self._resolver = value

    xml_resolver = property(None, _set_resolver)

    def read(self) -> bool:
        if self._state in _STOPPED:
            return False
        self._state = _INTERACTIVE
        self._at = -1
        self._view = None
        try:
            raised = next(self._gen)
        except StopIteration:
            self._state = ReadState.EndOfFile
            line, col = self._eof_position or self._frames[0].scanner.end()
            self._level = 0
            self._clear(XmlNodeType.None_, line, col)
            return False
        except XmlException as e:
            self._state = ReadState.Error
            self._error_record(e)
            raise
        except _Foreign as foreign:
            raise foreign.error from None
        if raised is not None:
            raise raised.error
        return True

    def _snapshot(self) -> tuple:
        return (self._type, self._name, self._local, self._prefix, self._ns, self._value, False, self._depth, '"')

    def _record(self, record: tuple) -> None:
        (self._type, self._name, self._local, self._prefix, self._ns, self._value, self._empty, self._depth,
         self._quote) = record

    def _following(self) -> tuple:
        return self._slot(self._depth + 1)

    def _slot(self, depth: int) -> tuple:
        stale = self._stale.get(depth)
        if stale is None:
            return (XmlNodeType.None_, "", "", "", "", "", False, depth, '"')
        if isinstance(stale, _Attr):
            return (XmlNodeType.Attribute, stale.name, stale.local, stale.prefix, stale.ns, stale.value, False, depth,
                    stale.quote)
        return stale[:7] + (depth, stale[8])

    def _occupy(self, attrs: list, depth: int) -> None:
        stale = self._stale
        quotes = self._quotes
        for i, attr in enumerate(attrs, depth + 1):
            stale[i] = attr
            quotes[i] = attr.quote

    def _error_record(self, e: XmlException) -> None:
        partial, self._partial = self._partial, None
        self._view = None
        self._at = -1
        if partial is not _KEEP:
            node_type = self._type
            if node_type == XmlNodeType.Element and not self._empty:
                self._record(self._following())
            elif node_type == XmlNodeType.EntityReference and self._level > self._depth:
                self._record(self._following())
            else:
                self._empty = False
            self._attrs = []
            if partial:
                for key, value in partial.items():
                    if key == "attrs":
                        self._attrs = [_Attr(item, item, "", "", '"', pos=(0, 0, 0, 0)) if isinstance(item, str)
                                       else _Attr(item[0], self._nt.add(item[2]), self._nt.add(item[1]), _pairs(item[3]),
                                                  item[4], pos=tuple(item[5:9]))
                                       for item in value]
                    elif key == "lang":
                        self._contexts.append((self._contexts[-1][0], value))
                    elif key == "space":
                        self._contexts.append((XmlSpace(value), self._contexts[-1][1]))
                    elif key == "type":
                        self._type = XmlNodeType(value)
                    else:
                        setattr(self, "_" + key, value)
        self._line = e.line_number
        self._col = e.line_position

    def close(self) -> None:
        if self._state == ReadState.Closed:
            return
        self._state = ReadState.Closed
        self._level = 0
        self._base_uri = ""
        self._clear(XmlNodeType.None_, 0, 0)
        self._gen.close()
        self._frames[0].scanner.close()
        self._input.close()

    def move_to_element(self) -> bool:
        if self._view is None:
            return False
        self._at = -1
        self._view = None
        return True

    def move_to_first_attribute(self) -> bool:
        if not self._attrs:
            return False
        self._at = 0
        self._view = self._attrs[0]
        return True

    def move_to_next_attribute(self) -> bool:
        if self._at + 1 >= len(self._attrs):
            return False
        self._at += 1
        self._view = self._attrs[self._at]
        return True

    def _index(self, args: tuple) -> int:
        if len(args) == 2:
            local, namespace_uri = args
            namespace_uri = "" if namespace_uri is None else namespace_uri
            for i, attr in enumerate(self._attrs):
                if attr.local == local and attr.ns == namespace_uri:
                    return i
            return -1
        name = args[0]
        if name is None:
            raise NullReferenceException()
        if ":" in name:
            self._nt.add(name)
            for i, attr in enumerate(self._attrs):
                if attr.name == name:
                    return i
            return -1
        for i, attr in enumerate(self._attrs):
            if attr.local == name and not attr.prefix:
                return i
        return -1

    def _position_index(self, i: int) -> int:
        if i < 0:
            raise ArgumentOutOfRangeException("i", i, _messages.ARGUMENT_OUT_OF_RANGE_NEGATIVE.format("i", i))
        if i >= len(self._attrs):
            raise ArgumentOutOfRangeException("i", i, _messages.ARGUMENT_OUT_OF_RANGE_GREATER_EQUAL.format(
                "i", i, len(self._attrs)))
        return i

    def get_attribute(self, *args) -> str | None:
        if len(args) == 1 and isinstance(args[0], int):
            return self._attrs[self._position_index(args[0])].value
        i = self._index(args)
        return None if i < 0 else self._attrs[i].value

    def move_to_attribute(self, *args):
        if len(args) == 1 and isinstance(args[0], int):
            self._at = self._position_index(args[0])
            self._view = self._attrs[self._at]
            return None
        i = self._index(args)
        if i < 0:
            return False
        self._at = i
        self._view = self._attrs[i]
        return True

    def read_attribute_value(self) -> bool:
        view = self._view
        if view is None or self._state != ReadState.Interactive:
            return False
        if isinstance(view, _Attr):
            self._chunks = self._value_chunks(view)
            self._chunk_at = 0
            self._view = self._chunks[0]
            return True
        if view.type == XmlNodeType.EntityReference and view.entity is not None:
            entity, view.entity = view.entity, None
            inner = self._entity_chunks(entity, view.depth + 1)
            end = _Chunk(XmlNodeType.EndEntity, view.name, "", view.line, view.col + units(view.name), view.depth)
            self._chunks[self._chunk_at + 1:self._chunk_at + 1] = inner + [end]
        if self._chunk_at + 1 >= len(self._chunks):
            return False
        self._chunk_at += 1
        self._view = self._chunks[self._chunk_at]
        return True

    def _value_chunks(self, attr: _Attr, depth: int | None = None) -> list[_Chunk]:
        if depth is None:
            depth = self._depth + 2
        if attr.chunks is None or self._entity_handling == EntityHandling.ExpandEntities:
            return [_Chunk(XmlNodeType.Text, "", attr.value, attr.vline, attr.vcol, depth)]
        chunks = []
        line, col = attr.vline, attr.vcol
        for kind, text, offset in attr.chunks:
            cline, ccol = _offset(attr.raw, line, col, offset)
            if kind:
                chunks.append(_Chunk(XmlNodeType.EntityReference, self._nt.add(text), "", cline, ccol + 1, depth))
            else:
                chunks.append(_Chunk(XmlNodeType.Text, "", text, cline, ccol, depth))
        return chunks

    def _entity_chunks(self, entity: Entity, depth: int) -> list[_Chunk]:
        text = entity.value or ""
        chunks = []
        at = 0
        parts = []
        start = 0
        for m in _REF_OR_LT.finditer(text):
            if m.group(0) == "<":
                self._fail(_messages.XML_BAD_ATTRIBUTE_CHAR.format("<", "0x3C"),
                           *_offset(text, entity.line, entity.col, m.start()))
            if m.group(0) == "&":
                continue
            body = m.group(1)
            parts.append(text[at:m.start()])
            at = m.end()
            if body[:1] == "#":
                parts.append(_char_ref(body))
            elif body in _PREDEFINED:
                parts.append(_PREDEFINED[body])
            else:
                if any(parts):
                    chunks.append(_Chunk(XmlNodeType.Text, "", "".join(parts),
                                         *_offset(text, entity.line, entity.col, start), depth))
                rline, rcol = _offset(text, entity.line, entity.col, m.start() + 1)
                chunks.append(_Chunk(XmlNodeType.EntityReference, self._nt.add(body), "", rline, rcol, depth))
                parts = []
                start = at
        parts.append(text[at:])
        if any(parts) or not chunks:
            chunks.append(_Chunk(XmlNodeType.Text, "", "".join(parts),
                                 *_offset(text, entity.line, entity.col, start), depth))
        return chunks

    def lookup_namespace(self, prefix: str) -> str | None:
        if not self._namespaces:
            return None
        return self._nsmgr._lookup_namespace(prefix) or None

    def get_namespaces_in_scope(self, scope: XmlNamespaceScope) -> dict[str, str] | None:
        if not self._namespaces:
            return None
        return self._nsmgr._get_namespaces_in_scope(scope)

    def resolve_entity(self) -> None:
        if self.node_type != XmlNodeType.EntityReference:
            raise InvalidOperationException(_messages.XML_INVALID_OPERATION)
        view = self._view
        if view is not None:
            view.entity = self._lookup(view.name, view.line, view.col)
            return
        try:
            entity = self._lookup(self._local, self._line, self._col)
            if entity.ndata is not None:
                self._fail(_messages.XML_UNPARSED_ENTITY_REF.format(self._local), self._line, self._col)
            if self._standalone and entity.external:
                self._fail(_messages.XML_EXTERNAL_ENTITY_IN_STAND_ALONE_DOCUMENT.format(self._local), self._line,
                           self._col)
            if entity.value is None and self._resolver is not None:
                loaded = self._load_external(entity.public, entity.system, entity.name,
                                             (self._line, self._col + units(self._local) + 1), entity.base)
                if self._resolve:
                    self._fail(_messages.XML_RECURSIVE_GEN_ENTITY.format(self._local), 1, 1)
                self._loaded = loaded
            elif self._resolve:
                line, col = (1, 1) if self._state == ReadState.Error else (entity.line, entity.col)
                self._fail(_messages.XML_RECURSIVE_GEN_ENTITY.format(self._local), line, col)
            if any(frame.entity is entity for frame in self._frames):
                self._fail(_messages.XML_RECURSIVE_GEN_ENTITY.format(self._local), self._line,
                           self._col + units(self._local) + 1)
        except XmlException as e:
            self._state = ReadState.Error
            self._line, self._col = e.line_number, e.line_position
            raise
        except _Foreign as foreign:
            raise foreign.error from None
        self._resolve = True

    def skip(self) -> None:
        if self._state != ReadState.Interactive:
            return
        attribute = isinstance(self._view, _Attr)
        self.move_to_element()
        if self.node_type == XmlNodeType.Element and not self.is_empty_element or attribute and \
                self.node_type != XmlNodeType.Element:
            depth = self.depth
            while self.read() and self.depth > depth:
                pass
        self.read()

    def read_string(self) -> str:
        if self._type == XmlNodeType.EntityReference and self._resolve and self._view is None:
            if not self.read():
                raise InvalidOperationException(_messages.XML_INVALID_OPERATION)
        return super().read_string()

    def _fail(self, message: str, line: int, col: int) -> None:
        raise XmlException(message, None, line, col, self._frames[-1].base)

    def _take(self):
        frame = self._frames[-1]
        try:
            token = frame.scanner.next()
        except (Malformed, Undecodable) as e:
            raise self._unreadable(e, frame)
        if token is None and len(self._frames) > 1:
            return _END
        return token

    def _unreadable(self, e: Exception, frame: _Frame) -> Exception:
        if isinstance(e, Malformed):
            return self._malformed(e, frame)
        if e.positionless:
            error = XmlException(_messages.XML_INVALID_CHAR_IN_THIS_ENCODING, None, 0, 0, "")
            error.__suppress_context__ = True
            return error
        return self._malformed(Malformed(0, 0, 0, frame.scanner.tail), frame)

    def _malformed(self, e: Malformed, frame: _Frame) -> XmlException:
        scanner = frame.scanner
        if len(self._frames) > 1:
            return self._entity_failure(frame)
        if self._held is not None:
            text = "".join(self._held) + e.tail
            line, col = self._held_line, self._held_col
            start = self._held_offset if self._held_frame == 1 else None
        else:
            text = e.tail
            line, col = scanner.line, scanner.col
            start = scanner.consumed
        if self._fragment == XmlNodeType.Element and text.endswith(_WRAP_END):
            text = text[:-len(_WRAP_END)]
        pieces = [text] if start is None else scanner.split(text, start)
        queue = deque(pieces[1:])
        read = self._input.read

        def more() -> str:
            return queue.popleft() if queue else read()

        at_start = self._held is None and scanner.at_start
        return self._diagnose(text, more, line, col, False, at_start, pieces[0])

    def _entity_failure(self, frame: _Frame) -> _Failure:
        text = frame.text
        prefix = None
        if self._held is not None and self._held_frame == len(self._frames):
            skip = max(0, self._held_offset - len(_WRAP_START))
        elif self._held is not None:
            skip = 0
            prefix = self._held_prefix()
        else:
            skip = max(0, frame.scanner.consumed - len(_WRAP_START))
        opened = [Element(q, p, loc, ln, c) for q, loc, p, _, ln, c in self._elements[:frame.opened]]
        diagnoser = self._diagnoser(text, _no_more, frame.line, frame.col, False, False, [],
                                    [] if frame.manual else opened, units(text[:skip]))
        diagnoser.open_names = opened
        diagnoser.source = frame.base
        found = diagnoser.run()
        if found is None:
            found = XmlException(_UNFOLLOWED, None, frame.line, frame.col, "")
        nodes = diagnoser.nodes
        if prefix is not None:
            value, line, col = prefix
            if nodes and nodes[0][0] == "text" and (nodes[0][2], nodes[0][3]) == (frame.line, frame.col):
                nodes[0] = ("text", value + nodes[0][1], line, col, nodes[0][4])
            elif value:
                nodes.insert(0, ("text", value, line, col, 0))
            elif nodes and nodes[0][0] == "text":
                nodes[0] = ("text", nodes[0][1], line, col, nodes[0][4])
        return _Failure(nodes, found, frame.level, diagnoser.partial)

    def _held_prefix(self) -> tuple[str, int, int]:
        parts = []
        for token in self._held:
            if token[0] == "&" and token[1] != "#" and token[1:-1] not in _PREDEFINED:
                break
            parts.append(token)
        return "".join(parts), self._held_line, self._held_col

    def _invalid(self, text: str, line: int, col: int) -> _Failure:
        return self._diagnose(text, lambda: "", line, col, True)

    def _diagnose(self, text: str, more, line: int, col: int, single: bool, at_start: bool = False,
                  first: str | None = None) -> _Failure:
        elements = [Element(q, p, loc, ln, c) for q, loc, p, _, ln, c in self._elements]
        diagnoser = self._diagnoser(text if first is None else first, more, line, col, single, at_start, elements,
                                    None, 0)
        found = diagnoser.run()
        if found is None and (single or "<" in text):
            found = XmlException(_UNFOLLOWED, None, line, col, "")
        failure = _Failure(diagnoser.nodes, found, self._level - len(self._elements), diagnoser.partial)
        failure.end = (diagnoser.line, diagnoser.line_pos)
        return failure

    def _diagnoser(self, text: str, more, line: int, col: int, single: bool, at_start: bool,
                   elements: list[Element], outer: list[Element] | None, skip: int) -> Diagnoser:
        return Diagnoser(
            text, more, line, col, single=single,
            fragment=DOCUMENT if self._fragment == XmlNodeType.Document else ELEMENT,
            root_parsed=self._root_seen, elements=elements, namespaces=self._namespaces,
            normalize=self._normalization, expand_entities=self._entity_handling == EntityHandling.ExpandEntities,
            has_dtd=self._dtd is not None, entities=None if self._dtd is None else self._dtd.general,
            lookup=self._nsmgr._lookup_namespace, at_start=at_start,
            check_encoding=self._input.check, entity_outer=outer, skip_until=skip)

    def _tag_valid(self, qname: str, items: list) -> bool:
        pattern = _QNAME if self._namespaces else _LOOSE
        if not self._valid(qname, pattern):
            return False
        loose = _NCNAME if self._namespaces else _LOOSE
        for name, _, value in items:
            if not self._valid(name, pattern):
                return False
            if "&" in value:
                for ref in _REF.finditer(value):
                    body = ref.group(1)
                    if body[:1] == "#":
                        if not _char_fits(body) or (self._normalization and not _char_ok(body)):
                            return False
                    elif body not in _PREDEFINED and not self._valid(body, loose):
                        return False
        return True

    def _valid(self, name: str, pattern: re.Pattern) -> bool:
        if name in self._names_seen:
            return True
        if pattern.fullmatch(name) is None:
            return False
        self._names_seen.add(name)
        return True

    def _hold(self, token: str, line: int, col: int) -> list[str]:
        scanner = self._frames[-1].scanner
        self._held_frame = len(self._frames)
        self._held_offset = scanner.consumed - len(token)
        self._held = [token]
        self._held_line = line
        self._held_col = col
        return self._held

    def _lookup(self, name: str, line: int, col: int) -> Entity | None:
        if self._dtd is None:
            self._context_dtd()
        found = None if self._dtd is None else self._dtd.general.get(name)
        if found is None:
            self._fail(_messages.XML_UNDECLARED_ENTITY.format(name), line, col)
        return found

    def _context_dtd(self) -> None:
        context = self._context
        if context is None or self._dtd_processing != DtdProcessing.Parse:
            return
        if not (context._internal_subset or context._public_id or context._system_id):
            return
        if not context._doc_type_name:
            raise ArgumentException(_messages.ARGUMENT_EMPTY_STRING, "docTypeName")
        resolver = self._resolver
        parser = DtdParser("", _no_more, 1, 1, namespaces=self._namespaces, normalize=self._normalization,
                           load_external=None if resolver is None else self._load_external,
                           resolve_base=None if resolver is None else resolver.resolve_uri)
        try:
            parser.parse_free_floating(context._base_uri, context._doc_type_name, context._public_id,
                                       context._system_id, context._internal_subset)
        except _Stop as stop:
            raise stop.error from None
        self._dtd = parser
        for name in parser.atoms:
            self._nt.add(name)

    def _whitespace_type(self) -> XmlNodeType | None:
        if self._whitespace == WhitespaceHandling.None_:
            return None
        if self._contexts[-1][0] == XmlSpace.Preserve:
            return XmlNodeType.SignificantWhitespace
        if self._whitespace == WhitespaceHandling.All:
            return XmlNodeType.Whitespace
        return None

    def _eol(self, text: str) -> str:
        if self._normalization and "\r" in text:
            return text.replace("\r\n", "\n").replace("\r", "\n")
        return text

    def _attribute_fragment(self):
        text = "".join(iter(self._input.read, ""))
        diagnoser = self._diagnoser(text, _no_more, 1, 1, True, False, [], None, 0)
        found = diagnoser.fragment_attribute()
        if found is not None:
            raise found
        line, col, _ = advance(1, 1, False, text)
        self._eof_position = (line, col + 1)
        attr = _Attr("", "", "", text, " ", pos=(0, 0, 1, 1))
        attr.value = self._attribute_value(text, attr)
        if attr.chunks is None:
            attr._pos = (0, 0, 0, 0)
        for chunk in self._value_chunks(attr, 1):
            self._clear(chunk.type, chunk.line, chunk.col)
            self._depth = chunk.depth
            self._name = self._local = chunk.name
            self._value = chunk.value
            yield

    def _run(self):
        try:
            yield from self._body()
        except _Failure as failure:
            self._held = None
            offset = failure.base
            for kind, raw, line, col, depth in failure.nodes:
                if kind == "end":
                    qname, local, prefix, ns, _, _ = self._elements.pop()
                    offset -= 1
                    self._level = depth + offset
                    self._clear(XmlNodeType.EndElement, line, col)
                    self._name, self._local, self._prefix, self._ns = qname, local, prefix, ns
                    yield
                    continue
                if kind == "ref":
                    self._level = depth + offset
                    self._clear(XmlNodeType.EntityReference, line, col)
                    self._name = self._local = self._nt.add(raw)
                    yield
                    continue
                value, blank = self._text_value(raw)
                node_type = self._whitespace_type() if blank else XmlNodeType.Text
                if node_type is None or not raw:
                    continue
                self._level = depth + offset
                self._clear(node_type, line, col)
                self._value = value
                yield
            if failure.error is None:
                self._eof_position = failure.end
                return
            self._partial = failure.partial
            raise failure.error

    def _text_value(self, raw: str) -> tuple[str, bool]:
        blank = not raw.strip(_WS)
        if "&" in raw:
            def ref(m: re.Match) -> str:
                body = m.group(1)
                if body[:1] == "#":
                    return _char_ref(body)
                return _PREDEFINED.get(body, m.group(0))
            blank = all(not m.group(1).startswith("#") or (m.group(1)[1:2] in "xX" and _char_ref(m.group(1)) in _WS)
                        for m in _REF.finditer(raw)) and not _REF.sub("", raw).strip(_WS)
            raw = _REF.sub(ref, raw)
        return self._eol(raw), blank

    def _body(self):
        pending = None
        frames = self._frames
        while True:
            if pending is not None:
                token, pending = pending, None
            else:
                frame = frames[-1]
                try:
                    token = frame.scanner.next()
                except (Malformed, Undecodable) as e:
                    raise self._unreadable(e, frame)
                if token is None and len(frames) > 1:
                    token = _END
            if token is None:
                self._at_eof()
                return
            if token is _END:
                frame = self._frames.pop()
                self._base_uri = self._frames[-1].base
                if frame.manual:
                    if self._depth == self._level:
                        self._stale[self._level] = self._snapshot()
                    self._level -= 1
                    scanner = self._frames[-1].scanner
                    self._clear(XmlNodeType.EndEntity, scanner.line, scanner.col)
                    self._name = self._local = self._nt.add(frame.entity.name)
                    self._line, self._col = frame.end
                    yield
                continue
            scanner = self._frames[-1].scanner
            line, col = scanner.start_line, scanner.start_col
            first = token[0]
            if first == "<":
                second = token[1]
                if second == "/":
                    yield from self._end_element(token, line, col)
                elif second == "?":
                    yield from self._processing_instruction(token, line, col)
                elif second == "!":
                    if token.startswith("<!--"):
                        self._clear(XmlNodeType.Comment, line, col + 4)
                        self._value = self._eol(token[4:-3])
                        yield
                    elif token.startswith("<![CDATA["):
                        yield from self._cdata(line, col)
                    else:
                        yield from self._doctype(token, line, col)
                else:
                    yield from self._start_element(token, line, col)
            elif first == "&" and token[1] != "#" and token[1:-1] not in _PREDEFINED:
                if self._entity_handling == EntityHandling.ExpandEntities and not self._decided:
                    pending = yield from self._text(token, line, col)
                else:
                    self._decided = False
                    yield from self._reference(token, line, col)
            else:
                if _fast_xml.skip_whitespace_run(self, token):
                    continue
                pending = yield from self._text(token, line, col)

    def _body_port(self):
        pending = None
        frames = self._frames
        while True:
            if pending is not None:
                token, pending = pending, None
            else:
                frame = frames[-1]
                try:
                    token = frame.scanner.next()
                except (Malformed, Undecodable) as e:
                    raise self._unreadable(e, frame)
                if token is None and len(frames) > 1:
                    token = _END
            if token is None:
                self._at_eof()
                return
            if token is _END:
                frame = self._frames.pop()
                self._base_uri = self._frames[-1].base
                if frame.manual:
                    if self._depth == self._level:
                        self._stale[self._level] = self._snapshot()
                    self._level -= 1
                    scanner = self._frames[-1].scanner
                    self._clear(XmlNodeType.EndEntity, scanner.line, scanner.col)
                    self._name = self._local = self._nt.add(frame.entity.name)
                    self._line, self._col = frame.end
                    yield
                continue
            scanner = self._frames[-1].scanner
            line, col = scanner.start_line, scanner.start_col
            first = token[0]
            if first == "<":
                second = token[1]
                if second == "/":
                    yield from self._end_element(token, line, col)
                elif second == "?":
                    yield from self._processing_instruction(token, line, col)
                elif second == "!":
                    if token.startswith("<!--"):
                        self._clear(XmlNodeType.Comment, line, col + 4)
                        self._value = self._eol(token[4:-3])
                        yield
                    elif token.startswith("<![CDATA["):
                        yield from self._cdata(line, col)
                    else:
                        yield from self._doctype(token, line, col)
                else:
                    yield from self._start_element(token, line, col)
            elif first == "&" and token[1] != "#" and token[1:-1] not in _PREDEFINED:
                if self._entity_handling == EntityHandling.ExpandEntities and not self._decided:
                    pending = yield from self._text(token, line, col)
                else:
                    self._decided = False
                    yield from self._reference(token, line, col)
            else:
                pending = yield from self._text(token, line, col)

    def _at_eof(self) -> None:
        pass

    def _reference(self, token: str, line: int, col: int):
        name = token[1:-1]
        if not self._valid(name, _NCNAME if self._namespaces else _LOOSE):
            raise self._invalid(token, line, col)
        self._clear(XmlNodeType.EntityReference, line, col + 1)
        self._name = self._local = self._nt.add(name)
        self._resolve = False
        yield
        if not self._resolve:
            return
        self._resolve = False
        entity = self._lookup(name, line, col + 1)
        external = entity.value is None and self._resolver is not None
        if external:
            (text, uri, eline, ecol), self._loaded = self._loaded, None
        elif entity.value is None:
            text, eline, ecol = "", 1, 1
            uri = entity.system
        else:
            text, eline, ecol = entity.value, entity.line, entity.col
        self._level += 1
        frame = _Frame(_EntityScanner(text, eline, ecol), entity, True, self._level, len(self._elements))
        frame.text, frame.line, frame.col = text, eline, ecol
        frame.end = (line, col + 1 + units(name))
        frame.base = str(uri) if entity.value is None else entity.declared
        self._frames.append(frame)
        self._base_uri = frame.base
        if not text and not external:
            self._clear(XmlNodeType.Text, eline, ecol)
            yield

    def _load_external(self, public: str | None, system: str, name: str | None,
                       where: tuple[int, int] | None = (0, 0), base_text: str = "") -> tuple | None:
        resolver = self._resolver
        try:
            base = resolver.resolve_uri(None, base_text) if base_text else None
            found = None
            if public:
                try:
                    found = self._open(resolver.resolve_uri(base, public))
                except Exception:
                    found = None
            if found is None:
                found = self._open(resolver.resolve_uri(base, system))
        except Exception as error:
            raise _Foreign(error) from None
        if found is None:
            if name is None:
                raise XmlException(_messages.XML_CANNOT_RESOLVE_EXTERNAL_SUBSET.format(public or "", system), None, 0, 0, "")
            if where is None:
                return None
            message = _messages.XML_CANNOT_RESOLVE_ENTITY_DTD_IGNORED if self._dtd_processing == DtdProcessing.Ignore \
                else _messages.XML_CANNOT_RESOLVE_ENTITY
            self._fail(message.format(name), *where)
        return self._text_declaration(*found)

    def _open(self, uri) -> tuple | None:
        resolver = self._resolver
        if resolver.supports_type(uri, TextReader):
            source = resolver.get_entity(uri, None, TextReader)
            if source is None:
                return None
            return TextInput(_cast(source, TextReader)), uri
        source = resolver.get_entity(uri, None, STREAM)
        if source is None:
            return None
        return StreamInput(_cast(source, STREAM)), uri

    def _text_declaration(self, reader, uri) -> tuple:
        text = "".join(iter(reader.read, ""))
        diagnoser = self._diagnoser(text, _no_more, 1, 1, True, False, [], None, 0)
        diagnoser.check_encoding = reader.check
        diagnoser.source = str(uri)
        at = len(text) - len(text.lstrip(_WS))
        if diagnoser.text_declaration():
            end = _TEXT_DECL.match(text, at).end()
            line, col, _ = advance(1, 1, False, text[:end])
            return text[end:], uri, line, col
        line, _, _ = advance(1, 1, False, text[:at])
        after = max(text.rfind("\n", 0, at), text.rfind("\r", 0, at)) + 1
        return text, uri, line, 1 - after if after else 1

    def _expand(self, token: str, line: int, col: int) -> None:
        name = token[1:-1]
        entity = self._lookup(name, line, col + 1)
        if entity.ndata is not None:
            self._fail(_messages.XML_UNPARSED_ENTITY_REF.format(name), line, col + 1)
        if self._standalone and entity.external:
            self._fail(_messages.XML_EXTERNAL_ENTITY_IN_STAND_ALONE_DOCUMENT.format(name), line, col + 1)
        external = entity.value is None and self._resolver is not None
        if external:
            text, uri, eline, ecol = self._load_external(entity.public, entity.system, name, (line, col + units(token)),
                                                         entity.base)
            base = str(uri)
        for frame in self._frames:
            if frame.entity is entity:
                self._fail(_messages.XML_RECURSIVE_GEN_ENTITY.format(name), line, col + units(token))
        if not external:
            text, eline, ecol = ("" if entity.value is None else entity.value), entity.line, entity.col
            base = entity.declared
        frame = _Frame(_EntityScanner(text, eline, ecol), entity, False, self._level, len(self._elements))
        frame.text, frame.line, frame.col = text, eline, ecol
        frame.base = base
        self._frames.append(frame)
        self._base_uri = base

    def _text(self, token, line: int, col: int):
        parts: list[str] = []
        held = self._hold(token, line, col)
        blank = True
        refs_high = False
        expand = self._entity_handling == EntityHandling.ExpandEntities
        fixed: list[int] | None = [] if self._normalization else None
        while True:
            if token is None:
                break
            if token is _END:
                if self._frames[-1].manual:
                    break
                self._frames.pop()
                self._base_uri = self._frames[-1].base
                token = self._take()
                continue
            first = token[0]
            if first == "<":
                break
            if first == "&":
                body = token[1:-1]
                if body[0] == "#":
                    if not _char_fits(body) or (self._normalization and not _char_ok(body)):
                        raise self._invalid("".join(held), line, col)
                    ch = _char_ref(body)
                    if fixed is not None:
                        fixed.append(len(parts))
                    parts.append(ch)
                    if ch >= "\ud800":
                        refs_high = True
                    if blank and (body[1] not in "xX" or ch not in _WS):
                        blank = False
                elif body in _PREDEFINED:
                    parts.append(_PREDEFINED[body])
                    blank = False
                elif not self._valid(body, _NCNAME if self._namespaces else _LOOSE):
                    raise self._invalid("".join(held), line, col)
                elif expand:
                    scanner = self._frames[-1].scanner
                    try:
                        self._expand(token, scanner.start_line, scanner.start_col)
                    except _Foreign:
                        self._held = None
                        self._record(self._slot(self._level))
                        self._line, self._col = line, col
                        self._attrs = []
                        raise
                else:
                    self._decided = True
                    break
            else:
                if fixed is not None:
                    entity = self._frames[-1].entity
                    if entity is not None and entity.value is not None:
                        fixed.append(len(parts))
                parts.append(token)
                if blank and token.strip(_WS):
                    blank = False
            token = self._take()
            if isinstance(token, str):
                held.append(token)
        self._held = None
        value = "".join(parts) if fixed is None else _normalized(parts, fixed)
        if refs_high:
            value = _pairs(value)
        if not value:
            return token
        if blank:
            node_type = self._whitespace_type()
            if node_type is None:
                return token
        else:
            node_type = XmlNodeType.Text
        self._clear(node_type, line, col)
        self._value = value
        yield
        return token

    def _cdata(self, line: int, col: int):
        parts = []
        held = self._hold("<![CDATA[", line, col)
        while True:
            token = self._take()
            if token == "]]>":
                break
            parts.append(token)
            held.append(token)
        self._held = None
        self._clear(XmlNodeType.CDATA, line, col + 9)
        self._value = self._eol("".join(parts))
        yield

    def _processing_instruction(self, token: str, line: int, col: int):
        body = token[2:-2]
        end = _PI_TARGET.search(body)
        target = body if end is None else body[:end.start()]
        if target == "xml":
            yield from self._declaration(token, line, col)
            return
        if not self._valid(target, _NCNAME if self._namespaces else _LOOSE):
            raise self._invalid(token, line, col)
        data = "" if end is None else body[end.start():].lstrip(_WS)
        self._clear(XmlNodeType.ProcessingInstruction, line, col + 2)
        self._name = self._local = self._nt.add(target)
        self._value = self._eol(data)
        yield

    def _declaration(self, token: str, line: int, col: int):
        detected = getattr(self._input, "detected", None)
        key = (token, type(self._input), None if detected is None else detected.web_name,
               self._namespaces, self._normalization)
        if key not in _VALID_DECLARATIONS:
            diagnoser = self._diagnoser(token, _no_more, line, col, True, True, [], None, 0)
            found = diagnoser.declaration_error()
            if found is not None:
                raise _Failure([], found, self._level, diagnoser.partial)
            if len(_VALID_DECLARATIONS) >= _TAG_CACHE_SIZE:
                _VALID_DECLARATIONS.clear()
            _VALID_DECLARATIONS.add(key)
        self._clear(XmlNodeType.XmlDeclaration, line, col + 2)
        self._name = self._local = self._xml
        attrs = self._attrs
        for m in _DECL_ATTR.finditer(token, 5):
            name = m.group(2)
            if m.group(4) is not None:
                value, quote = m.group(4), '"'
            else:
                value, quote = m.group(5), "'"
            if name == "version":
                name = self._nt.add(name)
            elif name == "standalone":
                self._standalone = value == "yes"
            positions = _offset(token, line, col, m.start(2)) + _offset(token, line, col, m.end(3) + 1)
            attrs.append(_Attr(name, name, "", value, quote, pos=positions))
        self._value = token[5:-2].strip(_WS)
        self._occupy(attrs, self._depth)
        yield

    def _doctype(self, token: str, line: int, col: int):
        tokens = self._hold(token, line, col)
        depth = 0
        while True:
            token = self._take()
            if token is None or token is _END:
                break
            tokens.append(token)
            if depth == 0:
                if token == "[":
                    depth = 1
                elif token == ">":
                    break
            elif token == "]" and not self._frames[-1].scanner.restored:
                depth = 0
        self._held = None
        if self._dtd_processing == DtdProcessing.Prohibit:
            raise XmlException(_messages.XML_DTD_IS_PROHIBITED, None, 0, 0, "")
        if self._dtd_processing == DtdProcessing.Ignore:
            return
        load = self._load_external if self._resolver is not None else None
        resolve_base = self._resolver.resolve_uri if self._resolver is not None else None
        parser = DtdParser("".join(tokens), _once(self._frames[-1].scanner.peek), line, col,
                           namespaces=self._namespaces, normalize=self._normalization, load_external=load,
                           resolve_base=resolve_base)
        parser.pos = 2
        try:
            parser.doctype()
        except _Stop as stop:
            raise _Failure([], stop.error, self._level, parser.partial_attributes())
        except XmlException as error:
            raise _Failure([], error, self._level, parser.partial_attributes())
        except Exception as error:
            if isinstance(error, _Foreign):
                error = error.error
            self._line, self._col = parser.doctype_line, parser.doctype_col
            leaked = [_Attr(a.name, a.name, "", a.value, '"', pos=(a.line, a.col, a.vline, a.vcol))
                      for a in parser.doctype_attributes]
            self._attrs = leaked
            self._leak = leaked
            yield _Raise(error)
            return
        self._dtd = parser
        for name in parser.atoms:
            self._nt.add(name)
        nline, ncol = parser.doctype_line, parser.doctype_col
        if parser.doctype_pi is not None:
            nline, ncol = parser.doctype_pi
        self._clear(XmlNodeType.DocumentType, nline, ncol)
        self._name = self._local = self._nt.add(parser.doc_name)
        self._value = self._eol(parser.subset or "")
        self._attrs = [_Attr(a.name, a.name, "", a.value, self._quotes.get(i, "\0"), pos=(a.line, a.col, a.vline, a.vcol))
                       for i, a in enumerate(parser.doctype_attributes, self._depth + 1)]
        self._occupy(self._attrs, self._depth)
        yield

    def _start_element(self, token: str, line: int, col: int):
        if len(token) == 3 and not self._elements and len(self._frames) == 1:
            following = self._frames[0].scanner.following()
            if following == END:
                self._fail(_messages.XML_INVALID_ROOT_DATA, line, col)
            if following == BAD:
                self._fail(_messages.XML_INVALID_CHAR_IN_THIS_ENCODING, line, col + 3)
        tag = self._tags.get(token)
        if tag is None:
            tag = self._parse_tag(token, line, col)
        self._root_seen = True
        qname, prefix, local, empty, specs, special, dups = tag
        self._clear(XmlNodeType.Element, line, col + 1)
        self._partial = _KEEP
        self._name = qname
        self._prefix = prefix
        self._local = local
        namespaces = self._namespaces
        if namespaces:
            self._nsmgr._push_scope()
        self._contexts.append(self._contexts[-1])
        attrs = self._attrs
        if specs:
            normalize = self._normalization
            for index, (aname, aprefix, alocal, raw, quote, amp) in enumerate(specs):
                attr = _Attr(aname, alocal, aprefix, raw, quote, (token, line, col, index))
                attrs.append(attr)
                if amp or normalize:
                    attr.value = self._attribute_value(raw, attr)
                if special and namespaces:
                    self._special(attr)
        self._empty = empty
        if namespaces:
            lookup = self._nsmgr._lookup_namespace
            ns = lookup(prefix)
            if ns is None:
                self._fail(_messages.XML_UNKNOWN_NS.format(prefix), line, col + 1)
            self._ns = ns
            if attrs:
                xmlns = self._xmlns
                resolved = {xmlns: self._ns_xmlns}
                for attr in attrs:
                    aprefix = attr.prefix
                    if aprefix:
                        found = resolved.get(aprefix)
                        if found is None:
                            found = lookup(aprefix)
                            if found is None:
                                self._fail(_messages.XML_UNKNOWN_NS.format(aprefix), attr.line, attr.col)
                            resolved[aprefix] = found
                        attr.ns = found
                    elif attr.local == xmlns:
                        attr.ns = self._ns_xmlns
            if len(attrs) > 1 and (dups or len(attrs) != len(specs)):
                seen = set()
                for attr in attrs:
                    key = (attr.local, attr.ns)
                    if key in seen:
                        self._fail(_messages.XML_DUP_ATTRIBUTE_NAME.format(attr.name), attr.line, attr.col)
                    seen.add(key)
        depth = self._level
        self._depth = depth
        self._partial = None
        if attrs:
            self._occupy(attrs, depth)
        if not empty:
            self._elements.append((qname, local, prefix, self._ns, line, col + 1))
            self._level = depth + 1
            yield
            return
        yield
        self._contexts.pop()
        if namespaces:
            self._nsmgr._pop_scope()

    def _parse_tag(self, token: str, line: int, col: int) -> tuple:
        if _fast_xml.enabled():
            return _fast_xml.parse_tag(self, token, line, col)
        return self._parse_tag_port(token, line, col)

    def _parse_tag_port(self, token: str, line: int, col: int) -> tuple:
        own = type(self._nt) is NameTable and len(token) <= _SHARED_TOKEN
        if own:
            key = (token, self._namespaces, self._normalization)
            shared = _SHARED_TAGS.get(key)
            if shared is not None:
                tag, names = shared
                entries = self._nt._entries
                if all([entries.setdefault(n, n) is n for n in names]):
                    if len(token) <= _TAG_CACHE_TOKEN:
                        if len(self._tags) >= _TAG_CACHE_SIZE:
                            self._tags.clear()
                        self._tags[token] = tag
                    return tag
        tag = self._build_tag(token, line, col)
        if own:
            if len(_SHARED_TAGS) >= _TAG_CACHE_SIZE:
                _SHARED_TAGS.clear()
            _SHARED_TAGS[key] = (tag, self._atoms(tag))
        return tag

    def _atoms(self, tag: tuple) -> tuple:
        qname, prefix, local, _, specs, _, _ = tag
        names = [qname]
        if self._namespaces and ":" in qname:
            names += [prefix, local]
        for aname, aprefix, alocal, _, _, _ in specs:
            if self._namespaces and ":" in aname:
                names += [aprefix, alocal]
            else:
                names.append(aname)
        return tuple(names)

    def _build_tag(self, token: str, line: int, col: int) -> tuple:
        end = _NAME_END.search(token, 1).start()
        items = _ATTR.findall(token, end) if "=" in token else []
        if not self._tag_valid(token[1:end], items):
            raise self._invalid(token, line, col)
        nt = self._nt
        qname = nt.add(token[1:end])
        prefix, local = self._split(qname)
        specs = []
        special = False
        for name, quote, raw in items:
            aname = name if self._namespaces and ":" in name else nt.add(name)
            aprefix, alocal = self._split(aname)
            if aprefix in (XMLNS, XML) or (not aprefix and alocal == XMLNS):
                special = True
            specs.append((aname, aprefix, alocal, raw, quote, "&" in raw))
        dups = len({spec[2] for spec in specs}) < len(specs)
        tag = (qname, prefix, local, token.endswith("/>"), tuple(specs), special, dups)
        if len(token) <= _TAG_CACHE_TOKEN:
            if len(self._tags) >= _TAG_CACHE_SIZE:
                self._tags.clear()
            self._tags[token] = tag
        return tag

    def _split(self, qname: str) -> tuple[str, str]:
        if not self._namespaces:
            return "", qname
        i = qname.find(":")
        if i < 0:
            return "", qname
        return self._nt.add(qname[:i]), self._nt.add(qname[i + 1:])

    def _special(self, attr: _Attr) -> None:
        if not attr.prefix:
            if attr.local == self._xmlns:
                uri = self._nt.add(attr.value)
                attr.ns = self._ns_xmlns
                self._add_namespace("", uri, attr)
        elif attr.prefix == self._xmlns:
            uri = self._nt.add(attr.value)
            if not uri:
                self._fail(_messages.XML_BAD_NAMESPACE_DECL, attr.vline, attr.vcol - 1)
            self._add_namespace(attr.local, uri, attr)
        elif attr.prefix == self._xml:
            if attr.local == "space":
                value = attr.value.strip(_WS)
                if value == "preserve":
                    space = XmlSpace.Preserve
                elif value == "default":
                    space = XmlSpace.Default
                else:
                    self._fail(_messages.XML_INVALID_XML_SPACE.format(attr.value), attr.line, attr.col)
                self._contexts[-1] = (space, self._contexts[-1][1])
            elif attr.local == "lang":
                self._contexts[-1] = (self._contexts[-1][0], attr.value)

    def _add_namespace(self, prefix: str, uri: str, attr: _Attr) -> None:
        if uri == NS_XMLNS:
            if prefix == self._xmlns:
                self._fail(_messages.XML_XMLNS_PREFIX, attr.vline, attr.vcol)
            self._fail(_messages.XML_NAMESPACE_DECL_XML_XMLNS.format(prefix), attr.vline, attr.vcol)
        if not uri and prefix:
            self._fail(_messages.XML_BAD_NAMESPACE_DECL, attr.line, attr.col)
        try:
            self._nsmgr.add_namespace(prefix, uri)
        except ArgumentException as e:
            self._fail(str(e), attr.line, attr.col)

    def _attribute_value(self, raw: str, attr: _Attr) -> str:
        original = raw
        if self._normalization:
            raw = _normalize_attribute(raw)
        if "&" not in raw:
            return raw
        expand = self._entity_handling == EntityHandling.ExpandEntities
        out = []
        chunks = []
        chunk_start = 0
        chunk_at = 0
        at = 0
        for m in _REF.finditer(raw):
            out.append(raw[at:m.start()])
            body = m.group(1)
            if body[:1] == "#":
                out.append(_char_ref(body))
            elif body in _PREDEFINED:
                out.append(_PREDEFINED[body])
            elif expand:
                line, col = attr.vline, attr.vcol
                rline, rcol = _offset(original, line, col, m.start() + 1)
                after = _offset(original, line, col, m.end())
                out.append(self._entity_in_attribute(body, rline, rcol, after, ()))
            else:
                text = "".join(out[chunk_at:])
                if text:
                    chunks.append((False, _pairs(text), chunk_start))
                chunks.append((True, body, m.start()))
                out.append(m.group(0))
                chunk_at = len(out)
                chunk_start = m.end()
            at = m.end()
        out.append(raw[at:])
        if chunks:
            text = "".join(out[chunk_at:])
            if text:
                chunks.append((False, _pairs(text), chunk_start))
            attr.chunks = chunks
        return _pairs("".join(out))

    def _entity_in_attribute(self, name: str, line: int, col: int, after: tuple[int, int], active: tuple) -> str:
        entity = self._lookup(name, line, col)
        if entity in active:
            self._fail(_messages.XML_RECURSIVE_GEN_ENTITY.format(name), *after)
        if entity.ndata is not None:
            self._fail(_messages.XML_UNPARSED_ENTITY_REF.format(name), line, col)
        if entity.value is None:
            self._fail(_messages.XML_EXTERNAL_ENTITY_IN_ATT_VALUE.format(name), line, col)
        text = entity.value
        if self._normalization:
            text = _normalize_attribute(text)
        if "&" not in text and "<" not in text:
            return text
        out = []
        at = 0
        for m in _REF_OR_LT.finditer(text):
            out.append(text[at:m.start()])
            at = m.end()
            if m.group(0) == "<":
                self._fail(_messages.XML_BAD_ATTRIBUTE_CHAR.format("<", "0x3C"),
                           *_offset(text, entity.line, entity.col, m.start()))
            if m.group(0) == "&":
                self._fail(_messages.XML_ERROR_PARSING_ENTITY_NAME, *_offset(text, entity.line, entity.col, m.start() + 1))
            body = m.group(1)
            if body[:1] == "#":
                out.append(_char_ref(body))
            elif body in _PREDEFINED:
                out.append(_PREDEFINED[body])
            else:
                rline, rcol = _offset(text, entity.line, entity.col, m.start() + 1)
                end = _offset(text, entity.line, entity.col, m.end())
                out.append(self._entity_in_attribute(body, rline, rcol, end, active + (entity,)))
        out.append(text[at:])
        return "".join(out)

    def _end_element(self, token: str, line: int, col: int):
        qname, local, prefix, ns, sline, scol = self._elements.pop()
        if self._depth == self._level:
            self._stale[self._level] = self._snapshot()
        self._level -= 1
        self._clear(XmlNodeType.EndElement, line, col + 2)
        self._name = qname
        self._local = local
        self._prefix = prefix
        self._ns = ns
        yield
        self._contexts.pop()
        if self._namespaces:
            self._nsmgr._pop_scope()


_STOPPED = frozenset((ReadState.EndOfFile, ReadState.Closed, ReadState.Error))
_INTERACTIVE = ReadState.Interactive
_HAS_VALUE = frozenset((
    XmlNodeType.Attribute, XmlNodeType.Text, XmlNodeType.CDATA, XmlNodeType.ProcessingInstruction,
    XmlNodeType.Comment, XmlNodeType.DocumentType, XmlNodeType.Whitespace,
    XmlNodeType.SignificantWhitespace, XmlNodeType.XmlDeclaration,
))


def _no_more() -> str:
    return ""


def _cast(value, kind):
    if kind is STREAM:
        if hasattr(value, "read") and not isinstance(value, (str, TextReader, io.TextIOBase)):
            return value
        target = "System.IO.Stream"
    else:
        if isinstance(value, (TextReader, io.TextIOBase)):
            return value
        target = "System.IO.TextReader"
    raise InvalidCastException(_messages.INVALID_CAST_FROM_TO.format(_dotnet_type(value), target))


def _dotnet_type(value) -> str:
    if isinstance(value, str):
        return "System.String"
    if isinstance(value, (bytes, bytearray)):
        return "System.Byte[]"
    return getattr(value, "dotnet_name", "System.Object")


def _once(source):
    state = [source]

    def more() -> str:
        if state[0] is None:
            return ""
        text = state[0]()
        state[0] = None
        return text
    return more


def _normalized(parts: list[str], fixed: list[int]) -> str:
    out = []
    start = 0
    for i in fixed + [len(parts)]:
        out.append("".join(parts[start:i]).replace("\r\n", "\n").replace("\r", "\n"))
        if i < len(parts):
            out.append(parts[i])
        start = i + 1
    return "".join(out)


def _offset(token: str, line: int, col: int, offset: int) -> tuple[int, int]:
    line, col, _ = advance(line, col, False, token[:offset])
    return line, col


def _char_fits(body: str) -> bool:
    return (int(body[2:], 16) if body[1] in "xX" else int(body[1:])) <= 0x7FFFFFFF


def _char_ok(body: str) -> bool:
    code = int(body[2:], 16) if body[1] in "xX" else int(body[1:])
    if code > 0xFFFF:
        return code <= 0x10FFFF
    return bool(PROPERTIES[code] & CHAR_DATA)


def _char_ref(body: str) -> str:
    code = int(body[2:], 16) if body[1] in "xX" else int(body[1:])
    if code <= 0x10FFFF:
        return chr(code)
    v = code - 0x10000
    return chr((0xD800 + v // 1024) & 0xFFFF) + chr((0xDC00 + v % 1024) & 0xFFFF)


def _normalize_attribute(text: str) -> str:
    return text.replace("\r\n", " ").replace("\r", " ").replace("\n", " ").replace("\t", " ")
