from __future__ import annotations

import re
import typing
import xml.etree.ElementTree
import xml.sax.saxutils
from typing import Any, overload
from xml.etree import ElementTree as _ET
from xml.parsers import expat as _expat

from lxml import etree as _lxml

from aspose.foundation.base import stringutil
from dotnet.encoding import Encoding, StreamWriter, StringBuilder, UTF8Encoding
from dotnet.xml import EntityHandling, NameTable, XmlNamespaceManager, XmlNodeType, XmlParserContext, XmlSpace, XmlTextReader
from dotnet.exceptions import ArgumentOutOfRangeException
from aspose.foundation.xml.ixmlupdater import IXmlUpdater
from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
from aspose.foundation.xml.xmltextreadernamespacestorage import XmlTextReaderNamespaceStorage

__regex_pattern_indexer: str = r"(\[\d+\])"
__regex_indexer: re.Pattern[str] = re.compile(__regex_pattern_indexer)
__regex_pattern_namespace: str = r"(ns\d+:)"
__regex_namespace: re.Pattern[str] = re.compile(__regex_pattern_namespace)

__xml_node_type_names = {
    0: "None",
    1: "Element",
    2: "Attribute",
    3: "Text",
    4: "CDATA",
    5: "EntityReference",
    6: "Entity",
    7: "ProcessingInstruction",
    8: "Comment",
    9: "Document",
    10: "DocumentType",
    11: "DocumentFragment",
    12: "Notation",
    13: "Whitespace",
    14: "SignificantWhitespace",
    15: "EndElement",
    16: "EndEntity",
    17: "XmlDeclaration",
}


def add_namespace(nsMgr: dict, xmlNode: _lxml._Element, nsIdx: int) -> None:
    nsUri = get_namespace_uri(xmlNode)
    if stringutil.has_chars(nsUri):
        nsPrefix = f"ns{nsIdx}"
        nsMgr[nsPrefix] = nsUri


def collect_namespaces(nsMgr: dict, element: _lxml._Element, xPath: str) -> None:
    # Index of next name space.
    nsIdx = 0

    # Add name space of the root element.
    add_namespace(nsMgr, element, nsIdx)
    nsIdx += 1

    # Remove indexers from the xPath and split it by nodes.
    pathNodes = [p for p in __regex_indexer.sub("", xPath).split("/") if p]

    for pathNode in pathNodes:
        pathNodeWithoutNamespace = __regex_namespace.sub("", pathNode)

        # Speed. Avoid to collect namespaces for xpath part without namespace specification.
        if pathNode == pathNodeWithoutNamespace:
            continue

        xmlNode = _first_element_by_tag_name(element, pathNodeWithoutNamespace)
        if xmlNode is not None:
            add_namespace(nsMgr, xmlNode, nsIdx)
            nsIdx += 1


def _first_element_by_tag_name(node: _lxml._Element | _lxml._ElementTree, name: str) -> _lxml._Element | None:
    is_document = isinstance(node, _lxml._ElementTree)
    for element in (node.getroot() if is_document else node).iter(_lxml.Element):
        if element is node and not is_document:
            continue
        if name == "*" or _qualified_name(element) == name:
            return element
    return None


def _qualified_name(element: _lxml._Element) -> str:
    tag = element.tag
    local = tag[tag.index("}") + 1:] if tag.startswith("{") else tag
    return f"{element.prefix}:{local}" if element.prefix else local


@overload
def create_xml_text_reader(stream: typing.IO[bytes], /) -> xml.etree.ElementTree.XMLPullParser: ...
@overload
def create_xml_text_reader(stream: typing.IO[bytes], resolver: Any, /) -> xml.etree.ElementTree.XMLPullParser: ...
@overload
def create_xml_text_reader(xml: str, namespaces: dict[str, str], /) -> xml.etree.ElementTree.XMLPullParser: ...
def create_xml_text_reader(stream: typing.IO[bytes] | str, resolver: Any | dict[str, str] = ..., /) -> XmlTextReader:
    if isinstance(stream, str):
        nt = NameTable()
        ns_mgr = XmlNamespaceManager(nt)
        if resolver is not ... and resolver is not None:
            for prefix, uri in resolver.items():
                ns_mgr.add_namespace(prefix, uri)
        reader = XmlTextReader(stream, XmlNodeType.Document, XmlParserContext(nt, ns_mgr, None, XmlSpace.Default))
        reader.xml_resolver = None
        return reader
    reader = XmlTextReader(stream)
    if resolver is ...:
        reader.xml_resolver = None
    else:
        reader.entity_handling = EntityHandling.ExpandEntities
        reader.xml_resolver = resolver
    return reader


_XML_NAMESPACE = "http://www.w3.org/XML/1998/namespace"
_XMLNS_NAMESPACE = "http://www.w3.org/2000/xmlns/"
# XmlNodeType numbers: the nodes that have a value, and the content nodes MoveToContent stops on.
_XML_HAS_VALUE = frozenset((2, 3, 4, 7, 8, 10, 13, 14, 17))
_XML_CONTENT = frozenset((1, 3, 4, 5, 15, 16))
_XML_BLANK = {"name": "", "prefix": "", "local": "", "ns": "", "value": ""}
_XML_WHITESPACE = " \t\n\r"


def _xml_split_name(name: str) -> tuple[str, str]:
    prefix, colon, local = name.partition(":")
    return (prefix, local) if colon else ("", name)


def _xml_reader_parse(data: bytes | str, namespaces: Any) -> tuple[list[dict[str, Any]], Exception | None]:
    """The nodes .NET's XmlTextReader stops on, in document order, and the parse error that ends them."""
    root_scope = {"xml": _XML_NAMESPACE, "xmlns": _XMLNS_NAMESPACE}
    if namespaces is not None:
        pairs = namespaces.items() if hasattr(namespaces, "items") else namespaces
        for key, value in pairs:
            root_scope[key] = value
    nodes: list[dict[str, Any]] = []
    scopes: list[dict[str, str]] = [root_scope]
    spaces: list[Any] = [None]
    opened: list[dict[str, Any]] = []
    text: list[str] = []
    state = {"depth": 0, "doctype": False}
    if isinstance(data, str):
        raw = data.encode("utf-8", "surrogatepass")
        expat_parser = _expat.ParserCreate(encoding="utf-8")
    else:
        raw = data
        expat_parser = _expat.ParserCreate()
    expat_parser.ordered_attributes = True

    def plain(name: str, value: str) -> dict[str, Any]:
        return {"name": name, "prefix": "", "local": name, "ns": "", "value": value}

    def add(node_type: int, name: str = "", value: str = "", split: bool = False, attributes: Any = None) -> dict[str, Any]:
        prefix, local = _xml_split_name(name) if split else ("", name)
        node = {
            "type": node_type, "name": name, "prefix": prefix, "local": local,
            "ns": scopes[-1].get(prefix, "") if split else "", "value": value,
            "depth": state["depth"], "empty": False, "attributes": attributes or [],
            "scope": scopes[-1],
        }
        nodes.append(node)
        return node

    def flush_text(cdata: bool = False) -> None:
        if not text and not cdata:
            return
        value = "".join(text)
        text.clear()
        if cdata:
            node_type = 4
        elif value.strip(_XML_WHITESPACE):
            node_type = 3
        else:
            node_type = 14 if spaces[-1] == "preserve" else 13
        add(node_type, "", value)

    def on_start(name: str, attribute_list: list[str]) -> None:
        flush_text()
        scope = scopes[-1]
        space = spaces[-1]
        pairs = list(zip(attribute_list[0::2], attribute_list[1::2]))
        for attribute_name, attribute_value in pairs:
            if attribute_name == "xmlns" or attribute_name.startswith("xmlns:"):
                if scope is scopes[-1]:
                    scope = dict(scope)
                scope[attribute_name[6:]] = attribute_value
            elif attribute_name == "xml:space":
                space = attribute_value
        attributes = []
        for attribute_name, attribute_value in pairs:
            prefix, local = _xml_split_name(attribute_name)
            if attribute_name == "xmlns" or prefix == "xmlns":
                namespace = _XMLNS_NAMESPACE
            else:
                namespace = scope.get(prefix, "") if prefix else ""
            attributes.append({"name": attribute_name, "prefix": prefix, "local": local, "ns": namespace, "value": attribute_value})
        scopes.append(scope)
        spaces.append(space)
        opened.append(add(1, name, "", True, attributes))
        state["depth"] += 1

    def on_end(name: str) -> None:
        start = opened.pop()
        index = expat_parser.CurrentByteIndex
        tail = raw[max(0, index - 4):index]
        if nodes and nodes[-1] is start and not text and (tail.endswith(b"/>") or tail in (b"/\x00>\x00", b"\x00/\x00>")):
            # <a/> is one Element with IsEmptyElement and no EndElement.
            start["empty"] = True
            state["depth"] -= 1
        else:
            flush_text()
            state["depth"] -= 1
            add(15, name, "", True)
        scopes.pop()
        spaces.pop()

    def on_text(chunk: str) -> None:
        text.append(chunk)

    def on_default(chunk: str) -> None:
        # Whitespace before and after the root element reaches only the default handler.
        if chunk and not state["doctype"] and state["depth"] == 0 and not chunk.strip(_XML_WHITESPACE):
            text.append(chunk.replace("\r\n", "\n").replace("\r", "\n"))

    def on_cdata_start() -> None:
        flush_text()

    def on_cdata_end() -> None:
        flush_text(True)

    def on_comment(value: str) -> None:
        if not state["doctype"]:
            flush_text()
            add(8, "", value)

    def on_processing_instruction(target: str, value: str) -> None:
        if not state["doctype"]:
            flush_text()
            add(7, target, value)

    def on_declaration(version: Any, encoding: Any, standalone: int) -> None:
        attributes = [plain("version", version or "1.0")]
        if encoding:
            attributes.append(plain("encoding", encoding))
        if standalone != -1:
            attributes.append(plain("standalone", "yes" if standalone else "no"))
        head = bytes(raw[:1024]).decode("latin-1")
        if head.startswith("\xef\xbb\xbf"):
            head = head[3:]
        end = head.find("?>")
        if head.startswith("<?xml") and end > 0:
            value = head[5:end].strip()
        else:
            value = " ".join(f'{a["name"]}="{a["value"]}"' for a in attributes)
        add(17, "xml", value, attributes=attributes)

    def on_doctype_start(name: str, system_id: Any, public_id: Any, has_internal_subset: Any) -> None:
        flush_text()
        attributes = []
        if public_id:
            attributes.append(plain("PUBLIC", public_id))
        if system_id:
            attributes.append(plain("SYSTEM", system_id))
        add(10, name, "", attributes=attributes)
        state["doctype"] = True

    def on_doctype_end() -> None:
        state["doctype"] = False

    expat_parser.StartElementHandler = on_start
    expat_parser.EndElementHandler = on_end
    expat_parser.CharacterDataHandler = on_text
    expat_parser.DefaultHandlerExpand = on_default
    expat_parser.StartCdataSectionHandler = on_cdata_start
    expat_parser.EndCdataSectionHandler = on_cdata_end
    expat_parser.CommentHandler = on_comment
    expat_parser.ProcessingInstructionHandler = on_processing_instruction
    expat_parser.XmlDeclHandler = on_declaration
    expat_parser.StartDoctypeDeclHandler = on_doctype_start
    expat_parser.EndDoctypeDeclHandler = on_doctype_end
    try:
        expat_parser.Parse(raw, True)
    except _expat.ExpatError as exc:
        # .NET reads the nodes before the error and throws when Read reaches it.
        error = _ET.ParseError(str(exc))
        error.code = getattr(exc, "code", None)
        error.position = (getattr(exc, "lineno", 0), getattr(exc, "offset", 0))
        return nodes, error
    flush_text()
    return nodes, None


def _xml_reader_attach(reader: _ET.XMLPullParser, data: bytes | str, namespaces: Any) -> None:
    """Gives the parser the members of .NET's XmlTextReader, positioned before the first node."""
    nodes, error = _xml_reader_parse(data, namespaces)
    reader._xml_nodes = nodes
    reader._xml_error = error
    reader._xml_index = -1
    reader._xml_attribute = -1
    # ReadState: Initial 0, Interactive 1, Error 2, EndOfFile 3.
    reader._xml_state = 0
    reader.xml_resolver = None
    reader.read = lambda: _xml_reader_read(reader)
    reader.move_to_content = lambda: _xml_reader_move_to_content(reader)
    reader.move_to_element = lambda: _xml_reader_move_to_element(reader)
    reader.move_to_first_attribute = lambda: _xml_reader_move_to_index(reader, 0)
    reader.move_to_next_attribute = lambda: _xml_reader_move_to_index(reader, reader._xml_attribute + 1)
    reader.move_to_attribute = lambda name, namespace_uri=None: _xml_reader_move_to_attribute(reader, name, namespace_uri)
    reader.get_attribute = lambda name, namespace_uri=None: _xml_reader_get_attribute(reader, name, namespace_uri)
    reader.lookup_namespace = lambda prefix: _xml_reader_lookup_namespace(reader, prefix)
    reader.is_start_element = lambda name=None: _xml_reader_is_start_element(reader, name)
    reader.skip = lambda: _xml_reader_skip(reader)
    _xml_reader_refresh(reader)


def _xml_reader_node(reader: _ET.XMLPullParser) -> dict[str, Any] | None:
    return reader._xml_nodes[reader._xml_index] if reader._xml_state == 1 else None


def _xml_reader_refresh(reader: _ET.XMLPullParser) -> None:
    node = _xml_reader_node(reader)
    attribute = node["attributes"][reader._xml_attribute] if node is not None and reader._xml_attribute >= 0 else None
    shown = attribute if attribute is not None else (node if node is not None else _XML_BLANK)
    if node is None:
        node_type, depth, count = 0, 0, 0
    else:
        node_type = 2 if attribute is not None else node["type"]
        depth = node["depth"] + (1 if attribute is not None else 0)
        count = len(node["attributes"])
    reader.node_type = node_type
    reader.name = shown["name"]
    reader.local_name = shown["local"]
    reader.prefix = shown["prefix"]
    reader.namespace_uri = shown["ns"]
    reader.value = shown["value"]
    reader.has_value = node_type in _XML_HAS_VALUE
    reader.depth = depth
    reader.is_empty_element = node is not None and attribute is None and node["empty"]
    reader.attribute_count = count
    reader.has_attributes = count > 0
    reader.eof = reader._xml_state == 3
    reader.read_state = reader._xml_state


def _xml_reader_read(reader: _ET.XMLPullParser) -> bool:
    if reader._xml_state > 1:
        return False
    reader._xml_attribute = -1
    if reader._xml_index + 1 < len(reader._xml_nodes):
        reader._xml_index += 1
        reader._xml_state = 1
        _xml_reader_refresh(reader)
        return True
    reader._xml_index = len(reader._xml_nodes)
    error = reader._xml_error
    reader._xml_state = 3 if error is None else 2
    _xml_reader_refresh(reader)
    if error is not None:
        raise error
    return False


def _xml_reader_move_to_content(reader: _ET.XMLPullParser) -> int:
    while True:
        if reader.node_type == 2:
            _xml_reader_move_to_element(reader)
        if reader.node_type in _XML_CONTENT:
            return reader.node_type
        if not _xml_reader_read(reader):
            return reader.node_type


def _xml_reader_move_to_element(reader: _ET.XMLPullParser) -> bool:
    if reader._xml_attribute < 0:
        return False
    reader._xml_attribute = -1
    _xml_reader_refresh(reader)
    return True


def _xml_reader_move_to_index(reader: _ET.XMLPullParser, index: int) -> bool:
    node = _xml_reader_node(reader)
    if node is None or not 0 <= index < len(node["attributes"]):
        return False
    reader._xml_attribute = index
    _xml_reader_refresh(reader)
    return True


def _xml_reader_attribute_index(reader: _ET.XMLPullParser, name: str, namespace_uri: Any) -> int:
    node = _xml_reader_node(reader)
    if node is None:
        return -1
    for index, attribute in enumerate(node["attributes"]):
        if namespace_uri is None or namespace_uri is ...:
            if attribute["name"] == name:
                return index
        elif attribute["local"] == name and attribute["ns"] == namespace_uri:
            return index
    return -1


def _xml_reader_move_to_attribute(reader: _ET.XMLPullParser, name: int | str, namespace_uri: Any) -> bool:
    if isinstance(name, int):
        if not 0 <= name < reader.attribute_count:
            raise ArgumentOutOfRangeException("i")
        return _xml_reader_move_to_index(reader, name)
    return _xml_reader_move_to_index(reader, _xml_reader_attribute_index(reader, name, namespace_uri))


def _xml_reader_get_attribute(reader: _ET.XMLPullParser, name: int | str, namespace_uri: Any) -> str | None:
    node = _xml_reader_node(reader)
    if isinstance(name, int):
        if node is None or not 0 <= name < len(node["attributes"]):
            raise ArgumentOutOfRangeException("i")
        return node["attributes"][name]["value"]
    index = _xml_reader_attribute_index(reader, name, namespace_uri)
    return None if node is None or index < 0 else node["attributes"][index]["value"]


def _xml_reader_lookup_namespace(reader: _ET.XMLPullParser, prefix: str) -> str | None:
    node = _xml_reader_node(reader)
    scope = node["scope"] if node is not None else {}
    return scope.get(prefix, "" if prefix == "" else None)


def _xml_reader_is_start_element(reader: _ET.XMLPullParser, name: Any) -> bool:
    return _xml_reader_move_to_content(reader) == 1 and (name is None or name is ... or reader.name == name)


def _xml_reader_skip(reader: _ET.XMLPullParser) -> None:
    if reader._xml_state != 1:
        return
    _xml_reader_move_to_element(reader)
    if reader.node_type == 1 and not reader.is_empty_element:
        depth = reader.depth
        while _xml_reader_read(reader) and not (reader.node_type == 15 and reader.depth == depth):
            pass
    _xml_reader_read(reader)


def create_xml_text_writer(stream: typing.IO[bytes], encoding: Encoding) -> xml.sax.saxutils.XMLGenerator:
    # Create XmlTextWriter such way in order to explicitly set newline characters for Mono.
    sw = StreamWriter(stream, encoding)
    sw.new_line = "\r\n"
    writer = xml.sax.saxutils.XMLGenerator(out=sw, encoding="utf-8")
    writer._write = sw.write
    writer._flush = sw.flush
    return writer


def escape_attribute_value(value: str) -> str:
    sb = StringBuilder()
    for c in value:
        if c == "&":
            sb.append("&amp;")
        elif c == "<":
            sb.append("&lt;")
        elif c == ">":
            sb.append("&gt;")
        elif c == "'":
            sb.append("&apos;")
        elif c == '"':
            sb.append("&quot;")
        elif c == "\r":
            sb.append("&#xD;")
        elif c == "\n":
            sb.append("&#xA;")
        else:
            sb.append(c)
    return sb.to_string()


_XML_SPACE = "{" + _XML_NAMESPACE + "}space"
_TEXT_ESCAPES = str.maketrans({"&": "&amp;", "<": "&lt;", ">": "&gt;"})
_ATTRIBUTE_ESCAPES = str.maketrans({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "\r": "&#xD;", "\n": "&#xA;"})


def get_namespace_uri(xmlNode: _lxml._Element) -> str:
    if _node_type(xmlNode) != 1:
        return None
    for prefix, uri in _own_namespaces(xmlNode):
        if not prefix:
            return uri
    return None


def _own_namespaces(element: _lxml._Element) -> list[tuple[str, str]]:
    namespaces = []
    for event, data in _lxml.iterwalk(element, events=("start-ns", "start")):
        if event == "start":
            break
        namespaces.append(data)
    return namespaces


@overload
def get_outer_xml(doc: _lxml._ElementTree, /) -> str: ...
@overload
def get_outer_xml(node: _lxml._Element, /) -> str: ...
def get_outer_xml(doc: _lxml._ElementTree | _lxml._Element, /) -> str:
    return _Writer(False).write(doc)


def is_node_type(node: _lxml._Element, xmlNodeType: int) -> bool:
    return _node_type(node) == xmlNodeType


def _node_type(node: Any) -> int:
    if isinstance(node, _lxml._ElementTree):
        return 9
    if isinstance(node, _lxml._ElementUnicodeResult):
        if node.is_attribute:
            return 2
        return _text_node_type(node)
    if isinstance(node, _lxml._Comment):
        return 8
    if isinstance(node, _lxml._ProcessingInstruction):
        return 7
    if isinstance(node, _lxml._Entity):
        return 5
    if isinstance(node, _lxml._Element):
        return 1
    return getattr(node, "node_type", 1)


def _text_node_type(node: _lxml._ElementUnicodeResult) -> int:
    if str(node).strip(_XML_WHITESPACE):
        return 3
    container = node.getparent()
    if node.is_tail and container is not None:
        container = container.getparent()
    if container is None:
        return 13
    scope = container.xpath("string(ancestor-or-self::*[@xml:space='preserve' or @xml:space='default'][1]/@xml:space)")
    return 14 if scope == "preserve" else 13


class _Document(_lxml.XMLParser):
    def __init__(self, encoding: str | None, preserveWhitespace: bool, recover: bool = False) -> None:
        super().__init__(encoding=encoding, strip_cdata=False, huge_tree=True, recover=recover)
        self.preserve_whitespace = preserveWhitespace
        self.declaration: tuple[str, str | None, str | None] | None = None
        self.gaps: list[str] | None = None
        self.orders: dict[tuple, str] = {}


class _Scan:
    def __init__(self, data: bytes, encoding: str | None) -> None:
        self.declaration: tuple[str, str | None, str | None] | None = None
        self.doctype = False
        self.gaps: list[str] = [""]
        self.long_forms: list[bool] = []
        self.orders: dict[tuple, str] = {}
        self.__data = data
        self.__stack: list[list] = []
        self.__parser = _expat.ParserCreate(encoding)
        self.__parser.ordered_attributes = True
        self.__parser.StartElementHandler = self.__start
        self.__parser.EndElementHandler = self.__end
        self.__parser.CharacterDataHandler = self.__touch
        self.__parser.CommentHandler = self.__touch
        self.__parser.ProcessingInstructionHandler = self.__touch
        self.__parser.StartCdataSectionHandler = self.__touch
        self.__parser.XmlDeclHandler = self.__declare
        self.__parser.StartDoctypeDeclHandler = self.__doctype
        self.__parser.DefaultHandler = self.__default
        self.__parser.Parse(data, True)

    def __touch(self, *_: Any) -> None:
        if self.__stack:
            self.__stack[-1][1] = True
        else:
            self.gaps.append("")

    def __default(self, data: str) -> None:
        if self.__stack:
            self.__stack[-1][1] = True
        elif not data.strip(_XML_WHITESPACE):
            self.gaps[-1] += data

    def __doctype(self, *_: Any) -> None:
        self.doctype = True

    def __declare(self, version: str, encoding: str | None, standalone: int) -> None:
        self.declaration = (version, encoding, {1: "yes", 0: "no"}.get(standalone))

    def __start(self, name: str, attributes: list[str]) -> None:
        self.__touch()
        self.__stack.append([len(self.long_forms), False])
        self.long_forms.append(False)
        names = attributes[0::2]
        flags = [n == "xmlns" or n.startswith("xmlns:") for n in names]
        pattern = "".join("n" if flag else "a" for flag in flags)
        if "an" in pattern:
            key = (
                tuple(n.partition(":")[2] for n, flag in zip(names, flags) if flag),
                tuple(n.rpartition(":")[2] for n, flag in zip(names, flags) if not flag),
            )
            self.orders.setdefault(key, pattern)

    def __end(self, name: str) -> None:
        index, touched = self.__stack.pop()
        at = self.__parser.CurrentByteIndex
        self.long_forms[index] = touched or self.__data[at - 2:at] != b"/>"


def _drop_whitespace(root: _lxml._Element) -> None:
    stack = [(root, False)]
    while stack:
        element, inherited = stack.pop()
        space = element.get(_XML_SPACE)
        preserve = inherited if space not in ("preserve", "default") else space == "preserve"
        if not preserve:
            if element.text and not element.text.strip(_XML_WHITESPACE):
                element.text = "" if len(element) == 0 else None
            for child in element:
                if child.tail is not None and not child.tail.strip(_XML_WHITESPACE):
                    child.tail = None
        for child in element.iterchildren(_lxml.Element):
            stack.append((child, preserve))


@overload
def load_xml(xml: str, preserveWhitespace: bool, /) -> _lxml._ElementTree: ...
@overload
def load_xml(stream: typing.IO[bytes], preserveWhitespace: bool, /) -> _lxml._ElementTree: ...
def load_xml(xml: str | typing.IO[bytes], preserveWhitespace: bool, /) -> _lxml._ElementTree:
    if isinstance(xml, str):
        data = _keep_attribute_whitespace(_keep_carriage_returns(xml)).encode("utf-8", "surrogatepass")
        encoding = "utf-8"
    else:
        data = bytes(xml.read())
        if data.startswith((b"\xff\xfe", b"\xfe\xff")):
            data = _keep_attribute_whitespace(_keep_carriage_returns(data.decode("utf-16"))).encode("utf-8", "surrogatepass")
            encoding = "utf-8"
        else:
            data = _keep_attribute_whitespace(_keep_carriage_returns(data))
            encoding = None
    document = _Document(encoding, preserveWhitespace)
    _lxml.clear_error_log()
    try:
        root = _lxml.fromstring(data, document)
    except _lxml.XMLSyntaxError as error:
        if any(entry.level_name != "WARNING" and entry.type_name != "WAR_NS_URI" for entry in error.error_log):
            raise
        document = _Document(encoding, preserveWhitespace, True)
        root = _lxml.fromstring(data, document)
    try:
        scan = _Scan(data, encoding)
    except _expat.ExpatError:
        return root.getroottree()
    elements = list(root.iter(_lxml.Element))
    if len(elements) == len(scan.long_forms):
        for element, long_form in zip(elements, scan.long_forms):
            if long_form and element.text is None and len(element) == 0:
                element.text = ""
    if not preserveWhitespace:
        _drop_whitespace(root)
    document.declaration = scan.declaration
    document.orders = scan.orders
    if preserveWhitespace and not scan.doctype:
        nodes = len(list(root.itersiblings(preceding=True))) + 1 + len(list(root.itersiblings()))
        if len(scan.gaps) == nodes + 1:
            document.gaps = scan.gaps
    return root.getroottree()


_MARKUP = re.compile(r"(<!\[CDATA\[.*?\]\]>|<!--.*?-->|<\?.*?\?>|<[^>]*>)", re.S)
_MARKUP_BYTES = re.compile(_MARKUP.pattern.encode(), re.S)
_ATTRIBUTE_VALUE = re.compile(r'"[^"]*"|\'[^\']*\'')
_ATTRIBUTE_VALUE_BYTES = re.compile(_ATTRIBUTE_VALUE.pattern.encode())
_ATTRIBUTE_REFERENCES = {"\r": "&#13;", "\n": "&#10;", "\t": "&#9;"}


def _keep_carriage_returns(text):
    binary = not isinstance(text, str)
    cr, ref = (b"\r", b"&#13;") if binary else ("\r", "&#13;")
    if cr not in text:
        return text
    parts = (_MARKUP_BYTES if binary else _MARKUP).split(bytes(text) if binary else text)
    depth = 0
    for i in range(len(parts)):
        part = parts[i]
        if i % 2 == 0:
            if depth > 0:
                parts[i] = part.replace(cr, ref)
        elif part[1:2] in (b"/", "/"):
            depth -= 1
        elif part[1:2] not in (b"!", b"?", "!", "?") and part[-2:-1] not in (b"/", "/"):
            depth += 1
    return (b"" if binary else "").join(parts)


def _keep_attribute_whitespace(text):
    binary = not isinstance(text, str)
    if binary:
        values, references = _ATTRIBUTE_VALUE_BYTES, {k.encode(): v.encode() for k, v in _ATTRIBUTE_REFERENCES.items()}
        markup = _MARKUP_BYTES
    else:
        values, references = _ATTRIBUTE_VALUE, _ATTRIBUTE_REFERENCES
        markup = _MARKUP
    if not any(white in text for white in references):
        return text

    def value(match):
        result = match.group()
        for white, reference in references.items():
            result = result.replace(white, reference)
        return result

    parts = markup.split(bytes(text) if binary else text)
    for i in range(1, len(parts), 2):
        if parts[i][1:2] not in (b"!", b"?", "!", "?"):
            parts[i] = values.sub(value, parts[i])
    return (b"" if binary else "").join(parts)


@overload
def read_outer_xml(reader: xml.etree.ElementTree.XMLPullParser, /) -> str: ...
@overload
def read_outer_xml(reader: xml.etree.ElementTree.XMLPullParser, xmlUpdater: IXmlUpdater, namespaceStorage: XmlTextReaderNamespaceStorage, /) -> str: ...
@overload
def read_outer_xml(reader: xml.etree.ElementTree.XMLPullParser, builder: StringBuilder, xmlUpdater: IXmlUpdater, namespaceStorage: XmlTextReaderNamespaceStorage, /) -> None: ...
def read_outer_xml(reader: xml.etree.ElementTree.XMLPullParser, xmlUpdater: IXmlUpdater | StringBuilder = ..., namespaceStorage: XmlTextReaderNamespaceStorage | IXmlUpdater = ..., namespaceStorage_4: XmlTextReaderNamespaceStorage = ..., /) -> str | None:
    if namespaceStorage_4 is not ...:
        # The builder form: ReadOuterXml(reader, builder, xmlUpdater, namespaceStorage),
        # the private recursive one of the C# code.
        builder = xmlUpdater
        upd = namespaceStorage
        storage = namespaceStorage_4
        read_start_element(reader, builder, storage, upd)
        if reader.is_empty_element:
            return None
        while True:
            reader.read()
            node_type = reader.node_type
            if node_type == 1:
                # Element: calls himself recursively.
                read_outer_xml(reader, builder, upd, XmlTextReaderNamespaceStorage(storage))
            elif node_type == 15:
                # EndElement
                builder.append("</").append(reader.name).append(">")
                return None
            elif node_type in (13, 14):
                # Whitespace, SignificantWhitespace
                builder.append(reader.value)
            elif node_type == 3:
                # Text: SecurityElement.Escape
                text = reader.value or ""
                text = (
                    text.replace("&", "&amp;")
                    .replace("<", "&lt;")
                    .replace(">", "&gt;")
                    .replace('"', "&quot;")
                    .replace("'", "&apos;")
                )
                builder.append(text)
            elif node_type == 8:
                # Comment: do nothing
                pass
            elif node_type == 4:
                # CDATA
                builder.append("<![CDATA[").append(reader.value).append("]]>")
            else:
                raise ArgumentOutOfRangeException(
                    None,
                    "Unexpected XML node type: " + __xml_node_type_names.get(node_type, str(node_type)),
                )

    # The string forms: ReadOuterXml(reader) and ReadOuterXml(reader, xmlUpdater, namespaceStorage).
    if xmlUpdater is ...:
        upd = None
        storage = None
    else:
        upd = xmlUpdater
        storage = namespaceStorage

    # XmlNodeType.Element is 1.
    if reader.node_type != 1:
        return ""

    if storage is None:
        storage = XmlTextReaderNamespaceStorage(None)

    builder = StringBuilder()
    read_outer_xml(reader, builder, upd, storage)
    reader.read()
    return builder.to_string()


def read_start_element(reader: xml.etree.ElementTree.XMLPullParser, builder: StringBuilder, storage: XmlTextReaderNamespaceStorage, xmlUpdater: IXmlUpdater) -> None:
    builder.append("<")
    builder.append(reader.name)

    # ordinary attributes
    attributes = SortedStringListGeneric()

    # overridden prefixes are not supported at the moment
    # check prefix of element itself, if it is defined
    if reader.prefix and not storage.is_prefix_defined(reader.prefix):
        storage.namespaces.add(reader.prefix, reader.namespace_uri)

    if reader.move_to_first_attribute():
        while True:
            if reader.prefix == "xmlns":
                # define a local namespace
                if not storage.is_prefix_defined(reader.local_name):
                    storage.namespaces.add(reader.local_name, reader.value)
            elif reader.name == "xmlns" and not storage.is_prefix_defined(""):
                # default namespace
                storage.namespaces.add("", reader.value)
            else:
                attributes.add(reader.name, reader.value)
                if reader.prefix and not storage.is_prefix_defined(reader.prefix):
                    storage.namespaces.add(reader.prefix, reader.namespace_uri)
            if not reader.move_to_next_attribute():
                break

    if attributes.count > 0:
        for e in attributes:
            builder.append_format(' {0}="{1}"', e.key, escape_attribute_value(e.value))

    if storage.namespaces.count > 0:
        for e in storage.namespaces:
            namespace_url = xmlUpdater.replace_namespace(e.value) if xmlUpdater is not None else e.value
            if not e.key:
                builder.append_format(' xmlns="{0}"', escape_attribute_value(namespace_url))
            else:
                builder.append_format(' xmlns:{0}="{1}"', e.key, escape_attribute_value(namespace_url))

    reader.move_to_element()
    if reader.is_empty_element:
        builder.append(" />")
    else:
        builder.append(">")


def _split_name(tag: str) -> tuple[str, str]:
    if tag.startswith("{"):
        uri, _, local = tag[1:].partition("}")
        return uri, local
    return "", tag


def _tree(node: Any) -> _lxml._ElementTree | None:
    if isinstance(node, _lxml._ElementTree):
        return node
    if isinstance(node, _lxml._ElementUnicodeResult):
        node = node.getparent()
        if node is None:
            return None
    return node.getroottree()


def _carrier(node: Any) -> _Document | None:
    tree = _tree(node)
    parser = None if tree is None else tree.parser
    return parser if isinstance(parser, _Document) else None


def _attribute_names(element: _lxml._Element) -> list[str]:
    keys = list(element.attrib)
    if not any(key.startswith("{") for key in keys):
        return keys
    prefixes: dict[str, list[str]] = {}
    for prefix, uri in element.nsmap.items():
        if prefix is not None:
            prefixes.setdefault(uri, []).append(prefix)
    names = []
    for index, key in enumerate(keys, 1):
        uri, local = _split_name(key)
        if not uri:
            names.append(key)
        elif uri == _XML_NAMESPACE:
            names.append("xml:" + local)
        elif len(prefixes.get(uri, ())) == 1:
            names.append(f"{prefixes[uri][0]}:{local}")
        else:
            names.append(str(element.xpath(f"name(@*[{index}])")))
    return names


def _cdata_slots(element: _lxml._Element) -> list[list[tuple[bool, str]]] | None:
    text = _lxml.tostring(element, encoding="unicode", with_tail=False)
    if "<![CDATA[" not in text:
        return None
    slots: list[list[tuple[bool, str]]] = []
    state = {"depth": 0, "cdata": False}

    def add(data: str) -> None:
        pieces = slots[-1]
        if pieces and pieces[-1][0] == state["cdata"]:
            pieces[-1] = (state["cdata"], pieces[-1][1] + data)
        else:
            pieces.append((state["cdata"], data))

    def start(name: str, attributes: dict[str, str]) -> None:
        state["depth"] += 1
        slots.append([])

    def end(name: str) -> None:
        state["depth"] -= 1
        if state["depth"] > 0:
            slots.append([])

    def other(*_: Any) -> None:
        slots.append([])

    def start_cdata() -> None:
        state["cdata"] = True
        slots[-1].append((True, ""))

    def end_cdata() -> None:
        state["cdata"] = False

    parser = _expat.ParserCreate()
    parser.StartElementHandler = start
    parser.EndElementHandler = end
    parser.CharacterDataHandler = add
    parser.CommentHandler = other
    parser.ProcessingInstructionHandler = other
    parser.StartCdataSectionHandler = start_cdata
    parser.EndCdataSectionHandler = end_cdata
    parser.Parse(text.encode("utf-8", "surrogatepass"), True)
    return slots


def _escape_text(value: str) -> str:
    return value.translate(_TEXT_ESCAPES)


def _escape_attribute(value: str) -> str:
    return value.translate(_ATTRIBUTE_ESCAPES)


class _Frame:
    __slots__ = ("name", "default", "pending", "prev_len", "mixed", "empty", "open")

    def __init__(self, name: str, default: str, prev_len: int, mixed: bool, empty: bool) -> None:
        self.name = name
        self.default = default
        self.pending = False
        self.prev_len = prev_len
        self.mixed = mixed
        self.empty = empty
        self.open = True


class _Writer:
    def __init__(self, indent: bool) -> None:
        self.__indent = indent
        self.__orders: dict[tuple, str] = {}
        self.__out: list[str] = []
        self.__scope: list[list] = [["xml", _XML_NAMESPACE, True]]
        self.__frames: list[_Frame] = []
        self.__slots: list[list[tuple[bool, str]]] | None = None
        self.__next_slot = 0

    def write(self, node: Any) -> str:
        carrier = _carrier(node)
        if carrier is not None:
            self.__orders = carrier.orders
        if isinstance(node, _lxml._ElementTree):
            self.__document(node, carrier)
        elif isinstance(node, _lxml._ElementUnicodeResult):
            self.__result(node)
        else:
            self.__node(node)
        return "".join(self.__out)

    def __document(self, tree: _lxml._ElementTree, carrier: _Document | None) -> None:
        root = tree.getroot()
        if carrier is not None and carrier.declaration is not None:
            version, encoding, standalone = carrier.declaration
            self.__out.append(f'<?xml version="{version}"')
            if encoding:
                self.__out.append(f' encoding="{encoding}"')
            if standalone:
                self.__out.append(f' standalone="{standalone}"')
            self.__out.append("?>")
        nodes = [*reversed(list(root.itersiblings(preceding=True))), root, *root.itersiblings()]
        gaps = None
        if carrier is not None and carrier.preserve_whitespace and carrier.gaps is not None and len(carrier.gaps) == len(nodes) + 1:
            gaps = carrier.gaps
        for index, node in enumerate(nodes):
            if gaps is not None:
                self.__out.append(gaps[index])
            self.__node(node)
        if gaps is not None:
            self.__out.append(gaps[-1])

    def __node(self, node: _lxml._Element) -> None:
        if isinstance(node, _lxml._Comment):
            self.__comment(node)
        elif isinstance(node, _lxml._ProcessingInstruction):
            self.__processing_instruction(node)
        elif isinstance(node, _lxml._Entity):
            self.__out.append(f"&{node.name};")
        else:
            self.__element(node)

    def __result(self, node: _lxml._ElementUnicodeResult) -> None:
        if node.is_attribute:
            parent = node.getparent()
            name = _attribute_names(parent)[list(parent.attrib).index(node.attrname)]
            self.__out.append(f'{name}="{_escape_attribute(str(node))}"')
        else:
            self.__out.append(_escape_text(str(node)))

    def __element(self, root: _lxml._Element) -> None:
        self.__slots = _cdata_slots(root)
        self.__next_slot = 0
        namespaces: list[tuple[str, str]] = []
        for event, data in _lxml.iterwalk(root, events=("start-ns", "start", "end", "comment", "pi")):
            if event == "start-ns":
                namespaces.append(data)
            elif event == "start":
                self.__start(data, namespaces)
                namespaces = []
                self.__content(data.text)
            elif event == "end":
                self.__end(data)
            elif event == "comment":
                self.__comment(data)
                self.__content(data.tail)
            else:
                self.__processing_instruction(data)
                self.__content(data.tail)
        self.__slots = None

    def __break(self, depth: int, mixed: bool) -> None:
        if self.__indent and self.__out and not mixed:
            self.__out.append("\n" + "  " * depth)

    def __push(self, prefix: str, uri: str, declared: bool) -> None:
        index = self.__lookup(prefix)
        if index != -1 and self.__scope[index][1] == uri:
            if declared:
                self.__scope[index][2] = True
        else:
            self.__scope.append([prefix, uri, declared])

    def __lookup(self, prefix: str) -> int:
        for index in range(len(self.__scope) - 1, -1, -1):
            if self.__scope[index][0] == prefix:
                return index
        return -1

    def __find_prefix(self, uri: str) -> str | None:
        for index in range(len(self.__scope) - 1, -1, -1):
            entry = self.__scope[index]
            if entry[1] == uri and self.__lookup(entry[0]) == index:
                return entry[0]
        return None

    def __start(self, element: _lxml._Element, namespaces: list[tuple[str, str]]) -> None:
        self.__close()
        parent = self.__frames[-1] if self.__frames else None
        self.__break(len(self.__frames), parent is not None and parent.mixed)
        uri, local = _split_name(element.tag)
        prefix = element.prefix or ""
        frame = _Frame(
            f"{prefix}:{local}" if prefix else local,
            parent.default if parent is not None else "",
            len(self.__scope),
            parent is not None and parent.mixed,
            len(element) == 0 and element.text is None,
        )
        self.__frames.append(frame)
        self.__out.append("<" + frame.name)
        if prefix:
            self.__push(prefix, uri, False)
        else:
            frame.default = uri
            frame.pending = True
        attributes = list(element.attrib.items())
        names = _attribute_names(element)
        pattern = self.__orders.get((
            tuple(p for p, _ in namespaces),
            tuple(key.rpartition("}")[2] for key, _ in attributes),
        ))
        if pattern is None or len(pattern) != len(namespaces) + len(attributes):
            pattern = "n" * len(namespaces) + "a" * len(attributes)
        declarations = iter(namespaces)
        index = 0
        for flag in pattern:
            if flag == "n":
                declared_prefix, declared_uri = next(declarations)
                if declared_prefix:
                    self.__out.append(f' xmlns:{declared_prefix}="{_escape_attribute(declared_uri)}"')
                    self.__push(declared_prefix, declared_uri, True)
                else:
                    self.__out.append(f' xmlns="{_escape_attribute(declared_uri)}"')
                    frame.default = declared_uri
                    frame.pending = False
            else:
                key, value = attributes[index]
                name = names[index]
                index += 1
                attribute_uri, attribute_local = _split_name(key)
                if attribute_uri and attribute_uri != _XML_NAMESPACE:
                    attribute_prefix = name.partition(":")[0]
                    self.__push(attribute_prefix, attribute_uri, False)
                    if not self.__scope[self.__lookup(attribute_prefix)][2]:
                        name = f"{self.__find_prefix(attribute_uri)}:{attribute_local}"
                self.__out.append(f' {name}="{_escape_attribute(value)}"')

    def __close(self) -> None:
        if not self.__frames or not self.__frames[-1].open:
            return
        frame = self.__frames[-1]
        frame.open = False
        for prefix, uri, declared in reversed(self.__scope[frame.prev_len:]):
            if not declared:
                self.__out.append(f' xmlns:{prefix}="{uri}"')
        if frame.pending:
            outer = self.__frames[-2].default if len(self.__frames) > 1 else ""
            if frame.default != outer:
                self.__out.append(f' xmlns="{_escape_attribute(frame.default)}"')
        self.__out.append(" />" if frame.empty else ">")

    def __end(self, element: _lxml._Element) -> None:
        self.__close()
        frame = self.__frames[-1]
        if not frame.empty:
            self.__break(len(self.__frames) - 1, frame.mixed)
            self.__out.append(f"</{frame.name}>")
        self.__frames.pop()
        del self.__scope[frame.prev_len:]
        if self.__frames:
            self.__content(element.tail)

    def __take(self) -> list[tuple[bool, str]] | None:
        if self.__slots is None or self.__next_slot >= len(self.__slots):
            return None
        pieces = self.__slots[self.__next_slot]
        self.__next_slot += 1
        return pieces

    def __content(self, text: str | None) -> None:
        pieces = self.__take()
        if pieces and "".join(piece for _, piece in pieces) == (text or ""):
            self.__close()
            for cdata, piece in pieces:
                self.__out.append(f"<![CDATA[{piece}]]>" if cdata else _escape_text(piece))
            self.__frames[-1].mixed = True
        elif text:
            self.__close()
            self.__out.append(_escape_text(text))
            self.__frames[-1].mixed = True

    def __comment(self, node: _lxml._Comment) -> None:
        self.__close()
        self.__break(len(self.__frames), bool(self.__frames) and self.__frames[-1].mixed)
        self.__out.append(f"<!--{node.text or ''}-->")

    def __processing_instruction(self, node: _lxml._ProcessingInstruction) -> None:
        self.__close()
        self.__break(len(self.__frames), bool(self.__frames) and self.__frames[-1].mixed)
        self.__out.append(f"<?{node.target} {node.text or ''}?>")


def save_xml(doc: _lxml._ElementTree, stream: typing.IO[bytes]) -> None:
    carrier = _carrier(doc)
    text = _Writer(carrier is None or not carrier.preserve_whitespace).write(doc)
    declared = None if carrier is None or carrier.declaration is None else carrier.declaration[1]
    writer = StreamWriter(stream, Encoding.get_encoding(declared) if declared else UTF8Encoding(False))
    writer.write(text)
    writer.flush()


@overload
def select_nodes(element: _lxml._Element, xPath: str, namespaces: dict[str, str], /) -> list[_lxml._Element]: ...
@overload
def select_nodes(node: _lxml._Element, xPath: str, /) -> list[_lxml._Element]: ...
def select_nodes(element: _lxml._Element, xPath: str, namespaces: dict[str, str] = ..., /) -> list[_lxml._Element]:
    if namespaces is ...:
        return _select(element, xPath, {})

    ns_mgr: dict = {}
    if namespaces is not None:
        for key, value in namespaces.items():
            ns_mgr[key] = value
    else:
        collect_namespaces(ns_mgr, element, xPath)

    return _select(element, xPath, ns_mgr)


def select_single_node(element: _lxml._Element, xPath: str, namespaces: dict[str, str]) -> _lxml._Element:

    nodes = select_nodes(element, xPath, namespaces if namespaces is not None else {})
    return nodes[0] if nodes else None


def owner_document(node: Any) -> _lxml._ElementTree | None:
    return None if isinstance(node, _lxml._ElementTree) else _tree(node)


def _select(element: _lxml._Element, xPath: str, namespaces: dict) -> list:
    found = element.xpath(xPath, namespaces={prefix: uri for prefix, uri in namespaces.items() if prefix})
    if not isinstance(found, list):
        raise ValueError("Expression must evaluate to a node-set.")
    return found
