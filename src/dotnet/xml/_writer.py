from __future__ import annotations

from dotnet.xml._names import XMLNS
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.xml.xmlnodetype import XmlNodeType
else:
    XmlNodeType = _lazy_import(globals(), 'XmlNodeType', 'dotnet.xml.xmlnodetype', 'XmlNodeType')

_TEXT = {"&": "&amp;", "<": "&lt;", ">": "&gt;"}


def _escape(text: str, quote: str | None) -> str:
    out = []
    for ch in text:
        if ch in _TEXT:
            out.append(_TEXT[ch])
        elif quote is not None and ch == quote:
            out.append("&quot;" if ch == '"' else "&apos;")
        elif quote is not None and ch in "\n\r":
            out.append(f"&#x{ord(ch):X};")
        elif ch < " " and ch not in "\n\r\t" or "\ud800" <= ch <= "\udfff" or ch in "\ufffe\uffff":
            out.append(f"&#x{ord(ch):X};")
        else:
            out.append(ch)
    return "".join(out)


class _Scope:

    __slots__ = ("prefix", "local", "default", "default_state", "start")

    def __init__(self, default: str, start: int) -> None:
        self.prefix = ""
        self.local = ""
        self.default = default
        self.default_state = 0
        self.start = start


class Writer:

    def __init__(self, namespaces: bool) -> None:
        self.parts: list[str] = []
        self.namespaces = namespaces
        self.scopes = [_Scope("", 0)]
        self.bindings: list[list] = []
        self.open_tag = False
        self.quote = '"'

    def _lookup(self, prefix: str) -> int:
        for i in range(len(self.bindings) - 1, -1, -1):
            if self.bindings[i][0] == prefix:
                return i
        return -1

    def _find_prefix(self, ns: str) -> str | None:
        for i in range(len(self.bindings) - 1, -1, -1):
            if self.bindings[i][1] == ns and self._lookup(self.bindings[i][0]) == i:
                return self.bindings[i][0]
        return None

    def _push(self, prefix: str | None, ns: str, declared: bool) -> None:
        scope = self.scopes[-1]
        if prefix is None:
            if scope.default_state == 2:
                scope.default_state = 3
            else:
                scope.default = ns
                scope.default_state = 3 if declared else 2
            return
        index = self._lookup(prefix)
        if index != -1 and self.bindings[index][1] == ns:
            if declared:
                self.bindings[index][2] = True
            return
        self.bindings.append([prefix, ns, declared])

    def _close_start(self) -> None:
        if not self.open_tag:
            return
        self._declarations()
        self.parts.append(">")
        self.open_tag = False

    def _declarations(self) -> None:
        scope = self.scopes[-1]
        for binding in self.bindings[scope.start:]:
            if not binding[2]:
                self.parts.append(f" xmlns:{binding[0]}={self.quote}{_escape(binding[1], self.quote)}{self.quote}")
                binding[2] = True
        if scope.default_state == 2:
            parent = self.scopes[-2].default if len(self.scopes) > 1 else ""
            if scope.default != parent:
                self.parts.append(f" xmlns={self.quote}{_escape(scope.default, self.quote)}{self.quote}")
            scope.default_state = 3

    def start_element(self, prefix: str, local: str, ns: str) -> None:
        self._close_start()
        scope = _Scope(self.scopes[-1].default, len(self.bindings))
        self.scopes.append(scope)
        self.parts.append("<")
        if self.namespaces:
            if not prefix:
                if ns != scope.default:
                    self._push(None, ns, False)
            else:
                if not ns:
                    prefix = ""
                else:
                    self._push(prefix, ns, False)
            if prefix:
                scope.prefix = prefix
                self.parts.append(prefix + ":")
        elif prefix:
            scope.prefix = prefix
            self.parts.append(prefix + ":")
        scope.local = local
        self.parts.append(local)
        self.open_tag = True

    def attribute(self, prefix: str, local: str, ns: str, chunks: list[tuple[bool, str]]) -> None:
        special = None
        if self.namespaces:
            if prefix == XMLNS:
                special = local
            elif not prefix and local == XMLNS:
                special = ""
            elif ns:
                defined = self._find_prefix(ns)
                if defined is not None and (not prefix or prefix == defined):
                    prefix = defined
                else:
                    self._push(prefix, ns, False)
        value = []
        for is_ref, text in chunks:
            value.append(f"&{text};" if is_ref else _escape(text, self.quote))
        name = f"{prefix}:{local}" if prefix else local
        self.parts.append(f" {name}={self.quote}{''.join(value)}{self.quote}")
        if special is not None:
            uri = "".join(text for _, text in chunks)
            self._push(special or None, uri, True)

    def end_element(self) -> None:
        if self.open_tag:
            self._declarations()
            self.parts.append(" />")
            self.open_tag = False
            self._pop()
            return
        self.full_end_element()

    def full_end_element(self) -> None:
        self._close_start()
        scope = self.scopes[-1]
        name = f"{scope.prefix}:{scope.local}" if scope.prefix else scope.local
        self.parts.append(f"</{name}>")
        self._pop()

    def _pop(self) -> None:
        scope = self.scopes.pop()
        del self.bindings[scope.start:]

    def string(self, text: str) -> None:
        self._close_start()
        self.parts.append(_escape(text, None))

    def string_in_attribute(self, text: str) -> None:
        self.parts.append(_escape(text, self.quote))

    def raw(self, text: str) -> None:
        self._close_start()
        self.parts.append(text)

    def cdata(self, text: str) -> None:
        self._close_start()
        self.parts.append("<![CDATA[" + text.replace("]]>", "]]]]><![CDATA[>") + "]]>")

    def entity_ref(self, name: str) -> None:
        self._close_start()
        self.parts.append(f"&{name};")

    def pi(self, name: str, text: str) -> None:
        self._close_start()
        self.parts.append(f"<?{name} {text}?>" if text else f"<?{name}?>")

    def comment(self, text: str) -> None:
        self._close_start()
        self.parts.append(f"<!--{text}-->")

    def doctype(self, name: str, public: str | None, system: str | None, subset: str) -> None:
        self._close_start()
        text = "<!DOCTYPE " + name
        if public is not None:
            text += f' PUBLIC "{public}" "{system or ""}"'
        elif system is not None:
            text += f' SYSTEM "{system}"'
        if subset:
            text += f"[{subset}]"
        self.parts.append(text + ">")

    def text(self) -> str:
        self._close_start()
        return "".join(self.parts)


def write_attributes(writer: Writer, reader) -> None:
    if not reader.move_to_first_attribute():
        return
    while True:
        prefix, local, ns = reader.prefix, reader.local_name, reader.namespace_uri
        name = reader.name
        chunks = []
        while reader.read_attribute_value():
            if reader.node_type == XmlNodeType.EntityReference:
                chunks.append((True, reader.name))
            else:
                chunks.append((False, reader.value))
        reader.move_to_attribute(name)
        writer.attribute(prefix, local, ns, chunks)
        if not reader.move_to_next_attribute():
            break
    reader.move_to_element()


def write_node(writer: Writer, reader) -> None:
    node_type = reader.node_type
    if node_type == XmlNodeType.Element:
        writer.start_element(reader.prefix, reader.local_name, reader.namespace_uri)
        write_attributes(writer, reader)
        if reader.is_empty_element:
            writer.end_element()
    elif node_type == XmlNodeType.Text:
        writer.string(reader.value)
    elif node_type in (XmlNodeType.Whitespace, XmlNodeType.SignificantWhitespace):
        writer.raw(reader.value)
    elif node_type == XmlNodeType.CDATA:
        writer.cdata(reader.value)
    elif node_type == XmlNodeType.EntityReference:
        writer.entity_ref(reader.name)
    elif node_type in (XmlNodeType.XmlDeclaration, XmlNodeType.ProcessingInstruction):
        writer.pi(reader.name, reader.value)
    elif node_type == XmlNodeType.DocumentType:
        writer.doctype(reader.name, reader.get_attribute("PUBLIC"), reader.get_attribute("SYSTEM"), reader.value)
    elif node_type == XmlNodeType.Comment:
        writer.comment(reader.value)
    elif node_type == XmlNodeType.EndElement:
        writer.full_end_element()


def write_subtree(writer: Writer, reader, include_start: bool) -> None:
    depth = -1 if reader.node_type == XmlNodeType.None_ else reader.depth
    if include_start:
        write_node(writer, reader)
        if reader.node_type != XmlNodeType.Element or reader.is_empty_element:
            reader.read()
            return
    while reader.read() and depth < reader.depth:
        write_node(writer, reader)
    if depth == reader.depth and reader.node_type == XmlNodeType.EndElement:
        if include_start:
            writer.full_end_element()
        reader.read()
