from __future__ import annotations

from abc import ABC, abstractmethod

from dotnet.xml.xmlnodetype import XmlNodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import XmlException
    from dotnet.xml import _messages
    from dotnet.xml._writer import Writer
    from dotnet.xml._writer import write_subtree
    from dotnet.xml.readstate import ReadState
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    XmlException = _lazy_import(globals(), 'XmlException', 'dotnet.exceptions', 'XmlException')
    _messages = _lazy_import(globals(), '_messages', 'dotnet.xml', '_messages')
    Writer = _lazy_import(globals(), 'Writer', 'dotnet.xml._writer', 'Writer')
    write_subtree = _lazy_import(globals(), 'write_subtree', 'dotnet.xml._writer', 'write_subtree')
    ReadState = _lazy_import(globals(), 'ReadState', 'dotnet.xml.readstate', 'ReadState')

_TEXTUAL = (
    XmlNodeType.Text,
    XmlNodeType.CDATA,
    XmlNodeType.Whitespace,
    XmlNodeType.SignificantWhitespace,
)

_CONTENT = (
    XmlNodeType.Element,
    XmlNodeType.EndElement,
    XmlNodeType.CDATA,
    XmlNodeType.Text,
    XmlNodeType.EntityReference,
    XmlNodeType.EndEntity,
)


class XmlReader(ABC):

    @property
    @abstractmethod
    def node_type(self) -> XmlNodeType:
        raise NotImplementedError

    @property
    @abstractmethod
    def local_name(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def namespace_uri(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def prefix(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def value(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def depth(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_empty_element(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def _read_state(self) -> ReadState:
        raise NotImplementedError

    @abstractmethod
    def _attribute_count(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def read(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def move_to_element(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def move_to_first_attribute(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def move_to_next_attribute(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def lookup_namespace(self, prefix: str) -> str | None:
        raise NotImplementedError

    @abstractmethod
    def resolve_entity(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def read_attribute_value(self) -> bool:
        raise NotImplementedError

    def _line_info(self) -> tuple[int, int]:
        return 0, 0

    def _namespaces_on(self) -> bool:
        return True

    def _error(self, message: str) -> XmlException:
        line, position = self._line_info()
        return XmlException(message, None, line, position, None)

    def _invalid_node_type(self) -> XmlException:
        return self._error(_messages.XML_INVALID_NODE_TYPE.format(_type_name(self.node_type)))

    @property
    def name(self) -> str:
        if not self.prefix:
            return self.local_name
        return f"{self.prefix}:{self.local_name}"

    @property
    def can_resolve_entity(self) -> bool:
        return False

    @property
    def has_attributes(self) -> bool:
        return self._attribute_count() > 0

    def close(self) -> None:
        pass

    def skip(self) -> None:
        if self._read_state != ReadState.Interactive:
            return
        self.move_to_element()
        if self.node_type == XmlNodeType.Element and not self.is_empty_element:
            depth = self.depth
            while self.read() and depth < self.depth:
                pass
            if self.node_type == XmlNodeType.EndElement:
                self.read()
        else:
            self.read()

    def read_string(self) -> str:
        if self._read_state != ReadState.Interactive:
            return ""
        self.move_to_element()
        if self.node_type == XmlNodeType.Element:
            if self.is_empty_element:
                return ""
            if not self.read():
                raise InvalidOperationException(_messages.XML_INVALID_OPERATION)
            if self.node_type == XmlNodeType.EndElement:
                return ""
        result = ""
        while self.node_type in _TEXTUAL:
            result += self.value
            if not self.read():
                break
        return result

    def move_to_content(self) -> XmlNodeType:
        while True:
            node_type = self.node_type
            if node_type == XmlNodeType.Attribute:
                self.move_to_element()
                return self.node_type
            if node_type in _CONTENT:
                return node_type
            if not self.read():
                return self.node_type

    def is_start_element(self, *args) -> bool:
        if self.move_to_content() != XmlNodeType.Element:
            return False
        if len(args) == 1:
            return self.name == args[0]
        if len(args) == 2:
            return self.local_name == args[0] and self.namespace_uri == args[1]
        return True

    def _check_element(self, args: tuple) -> None:
        if self.move_to_content() != XmlNodeType.Element:
            raise self._invalid_node_type()
        if len(args) == 1 and self.name != args[0]:
            raise self._error(_messages.XML_ELEMENT_NOT_FOUND.format(args[0]))
        if len(args) == 2 and (self.local_name != args[0] or self.namespace_uri != args[1]):
            raise self._error(_messages.XML_ELEMENT_NOT_FOUND_NS.format(args[0], args[1]))

    def read_start_element(self, *args) -> None:
        self._check_element(args)
        self.read()

    def read_end_element(self) -> None:
        if self.move_to_content() != XmlNodeType.EndElement:
            raise self._invalid_node_type()
        self.read()

    def read_element_string(self, *args) -> str:
        self._check_element(args)
        result = ""
        if not self.is_empty_element:
            if not args:
                self.read()
            result = self.read_string()
            if self.node_type != XmlNodeType.EndElement:
                if args:
                    raise self._invalid_node_type()
                raise self._error(_messages.XML_UNEXPECTED_NODE_IN_SIMPLE_CONTENT.format(
                    _type_name(self.node_type), "ReadElementString"))
        self.read()
        return result

    def read_inner_xml(self) -> str:
        if self._read_state != ReadState.Interactive:
            return ""
        node_type = self.node_type
        if node_type not in (XmlNodeType.Attribute, XmlNodeType.Element):
            self.read()
            return ""
        writer = Writer(self._namespaces_on())
        if node_type == XmlNodeType.Attribute:
            writer.quote = self.quote_char
            if writer.quote not in "\"'":
                raise ArgumentException(_messages.XML_INVALID_QUOTE)
            name = self.name
            while self.read_attribute_value():
                if self.node_type == XmlNodeType.EntityReference:
                    writer.entity_ref(self.name)
                else:
                    writer.string_in_attribute(self.value)
            self.move_to_attribute(name)
        else:
            write_subtree(writer, self, False)
        return writer.text()

    def read_outer_xml(self) -> str:
        if self._read_state != ReadState.Interactive:
            return ""
        node_type = self.node_type
        if node_type not in (XmlNodeType.Attribute, XmlNodeType.Element):
            self.read()
            return ""
        writer = Writer(self._namespaces_on())
        if node_type == XmlNodeType.Attribute:
            prefix, local, ns, name = self.prefix, self.local_name, self.namespace_uri, self.name
            chunks = []
            while self.read_attribute_value():
                if self.node_type == XmlNodeType.EntityReference:
                    chunks.append((True, self.name))
                else:
                    chunks.append((False, self.value))
            self.move_to_attribute(name)
            writer.attribute(prefix, local, ns, chunks)
            return writer.text().lstrip(" ")
        write_subtree(writer, self, True)
        return writer.text()

    def __getitem__(self, key):
        return self.get_attribute(*key) if isinstance(key, tuple) else self.get_attribute(key)

    def dispose(self) -> None:
        if self._read_state != ReadState.Closed:
            self.close()

    def __enter__(self) -> XmlReader:
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.dispose()


def _type_name(node_type: XmlNodeType) -> str:
    return node_type.name.rstrip("_")
