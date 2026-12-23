from __future__ import annotations
import typing
import uuid
from typing import overload

from dotnet.xml import XmlTextReader
from aspose.foundation import _fast_paths
from dotnet.xml import _fast_xml
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.xml.anyxmltexthandling import AnyXmlTextHandling
    from aspose.foundation.xml.ixmlupdater import IXmlUpdater
    from aspose.foundation.xml.xmltextreadernamespacestorage import XmlTextReaderNamespaceStorage
    from aspose.foundation.common import formatterpal
    from aspose.foundation.base import stringutil
    from aspose.foundation.xml import xmlutilpal
else:
    AnyXmlTextHandling = _lazy_import(globals(), 'AnyXmlTextHandling', 'aspose.foundation.xml.anyxmltexthandling', 'AnyXmlTextHandling')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')

# System.Xml.XmlNodeType values, as the port's typemap gives them.
_ELEMENT = 1
_TEXT = 3
_CDATA = 4
_ENTITY_REFERENCE = 5
_PROCESSING_INSTRUCTION = 7
_COMMENT = 8
_WHITESPACE = 13
_SIGNIFICANT_WHITESPACE = 14
_END_ELEMENT = 15


class AnyXmlReader:
    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], moveToContent: bool, useFullElementName: bool, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], moveToContent: bool, /) -> None: ...
    @overload
    def __init__(self, xml: str, namespaces: dict[str, str], useFullElementName: bool, /) -> None: ...
    @overload
    def __init__(self, xml: str, namespaces: dict[str, str], /) -> None: ...
    def __init__(self, stream: typing.IO[bytes] | str, moveToContent: bool | dict[str, str] = ..., useFullElementName: bool = ..., /) -> None:
        if isinstance(stream, str):
            namespaces = moveToContent
            self.__reader = xmlutilpal.create_xml_text_reader(stream, namespaces)
            self.__reader.move_to_content()
            self.__use_full_element_name = False if useFullElementName is ... else useFullElementName
            self.__underlying_stream = None
            return

        move = True if moveToContent is ... else moveToContent
        self.__use_full_element_name = False if useFullElementName is ... else useFullElementName
        # Some DOCX documents read the same part twice, so the stream starts at its beginning.
        stream.seek(0)
        self.__reader = xmlutilpal.create_xml_text_reader(stream)
        if move:
            self.__reader.move_to_content()
        self.__underlying_stream = stream

    @staticmethod
    def convert_to_bool(s: str) -> bool:
        return s == "1" or s == "true" or s == "t"

    def get_name_internal(self) -> str:
        return self.name if self.__use_full_element_name else self.local_name

    def get_name_spaces_defined_locally(self) -> dict[str, str]:
        # XmlNamespaceScope.Local is 2 in .NET.
        return self.__reader.get_namespaces_in_scope(2)

    def ignore_element(self) -> None:
        # Move to element in case we are positioned on one of its attributes.
        self.__reader.move_to_element()

        # There is nothing to skip if the element is empty.
        if self.is_empty_element:
            return

        # This is the name of the element we are skipping.
        tag_name = self.get_name_internal()
        while not self.is_end_element(tag_name):
            self.__reader.read()

            # This skips child elements nicely.
            if self.__reader.node_type == _ELEMENT:
                self.__reader.skip()

    @property
    def is_empty_element(self) -> bool:
        return self.__reader.is_empty_element

    def is_end_element(self, elemName: str) -> bool:
        return (self.__reader.node_type == _END_ELEMENT) and (self.get_name_internal() == elemName)

    @property
    def local_name(self) -> str:
        return self.__reader.local_name

    def lookup_namespace(self, prefix: str) -> str:
        return self.__reader.lookup_namespace(prefix)

    def move_to_element(self) -> bool:
        return self.__reader.move_to_element()

    @overload
    def move_to_next_attribute(self) -> bool: ...
    @overload
    def move_to_next_attribute(self, ignoreXmlns: bool, /) -> bool: ...
    def move_to_next_attribute(self, ignoreXmlns: bool = ..., /) -> bool:
        if ignoreXmlns is ...:
            ignoreXmlns = True
        while self.__reader.move_to_next_attribute():
            if (self.__reader.prefix != "xmlns") or (not ignoreXmlns):
                return True
        return False

    @property
    def name(self) -> str:
        return self.__reader.name

    @property
    def namespace_uri(self) -> str:
        return self.__reader.namespace_uri

    @property
    def node_type(self) -> int:
        return self.__reader.node_type

    @property
    def prefix(self) -> str:
        return self.__reader.prefix

    def read_attribute(self, name: str, defaultValue: str) -> str:
        if _fast_paths.ENABLED:
            value = _fast_paths.read_attribute(self, name, defaultValue)
            if value is not _fast_paths.DECLINED:
                return value
        return AnyXmlReader._read_attribute_port(self, name, defaultValue)

    def _read_attribute_port(self, name: str, defaultValue: str) -> str:
        result = defaultValue

        # Attributes are looked up by local name (or full name, per the flag).
        while self.__reader.move_to_next_attribute():
            if self.get_name_internal() == name:
                result = self.__reader.value
                break

        # Reset the position so the attributes of this element can be read again.
        self.__reader.move_to_element()

        return result

    def read_bool_attribute(self, localName: str, defaultValue: bool) -> bool:
        s = self.read_attribute(localName, None)
        if s is None:
            return defaultValue
        # XML Schema Part 2: {true, false, 1, 0}; {t} is also accepted.
        return AnyXmlReader.convert_to_bool(s)

    def read_child(self, parentElement: str) -> bool:
        return self.read_child_with_text_values(parentElement, AnyXmlTextHandling.None_)

    def read_child_with_text_values(self, parentElement: str, textHandling: AnyXmlTextHandling) -> bool:
        reader = self.__reader
        if (_fast_paths.ENABLED and id(reader) in _fast_xml.GAPPY and type(reader) is XmlTextReader
                and not (int(textHandling)
                         & (int(AnyXmlTextHandling.SignificantWhitespace) | int(AnyXmlTextHandling.Whitespace)))):
            d = reader.__dict__
            previous = d.get(_fast_xml.SKIP)
            d[_fast_xml.SKIP] = True
            try:
                return self._read_child_with_text_values_port(parentElement, textHandling)
            finally:
                if previous is None:
                    d.pop(_fast_xml.SKIP, None)
                else:
                    d[_fast_xml.SKIP] = previous

        # Move to element in case we are positioned on one of its attributes.
        self.__reader.move_to_element()

        # Signal the caller to stop if we have an empty element.
        if self.is_empty_element and (self.get_name_internal() == parentElement):
            return False

        # This loop skips XML nodes that are not elements (comments etc).
        while self.__reader.read():
            node_type = self.__reader.node_type
            if node_type == _ELEMENT:
                # Found a child element, return it to the caller.
                return True
            elif node_type == _END_ELEMENT:
                # If reached the end of the parent element, signal the caller to stop.
                if self.is_end_element(parentElement):
                    return False
            elif node_type in (_CDATA, _TEXT):
                if (textHandling & AnyXmlTextHandling.Text) != 0:
                    return True
            elif node_type == _SIGNIFICANT_WHITESPACE:
                if (textHandling & AnyXmlTextHandling.SignificantWhitespace) != 0:
                    return True
            elif node_type == _WHITESPACE:
                # Ignorable whitespace can be significant in ODT.
                if (textHandling & AnyXmlTextHandling.Whitespace) != 0:
                    return True
            elif node_type == _PROCESSING_INSTRUCTION:
                # Significant for the C14 transform.
                if (textHandling & AnyXmlTextHandling.ProcessingInstruction) != 0:
                    return True
            elif node_type == _ENTITY_REFERENCE:
                # Significant for the C14 transform.
                if (textHandling & AnyXmlTextHandling.EntityReference) != 0:
                    if self.__reader.can_resolve_entity:
                        self.__reader.resolve_entity()
                    return True
            # Any other node type is skipped.

        # If reached end of file, signal the caller to stop.
        return False

    def _read_child_with_text_values_port(self, parentElement: str, textHandling: AnyXmlTextHandling) -> bool:
        # Move to element in case we are positioned on one of its attributes.
        self.__reader.move_to_element()

        # Signal the caller to stop if we have an empty element.
        if self.is_empty_element and (self.get_name_internal() == parentElement):
            return False

        # This loop skips XML nodes that are not elements (comments etc).
        while self.__reader.read():
            node_type = self.__reader.node_type
            if node_type == _ELEMENT:
                # Found a child element, return it to the caller.
                return True
            elif node_type == _END_ELEMENT:
                # If reached the end of the parent element, signal the caller to stop.
                if self.is_end_element(parentElement):
                    return False
            elif node_type in (_CDATA, _TEXT):
                if (textHandling & AnyXmlTextHandling.Text) != 0:
                    return True
            elif node_type == _SIGNIFICANT_WHITESPACE:
                if (textHandling & AnyXmlTextHandling.SignificantWhitespace) != 0:
                    return True
            elif node_type == _WHITESPACE:
                # Ignorable whitespace can be significant in ODT.
                if (textHandling & AnyXmlTextHandling.Whitespace) != 0:
                    return True
            elif node_type == _PROCESSING_INSTRUCTION:
                # Significant for the C14 transform.
                if (textHandling & AnyXmlTextHandling.ProcessingInstruction) != 0:
                    return True
            elif node_type == _ENTITY_REFERENCE:
                # Significant for the C14 transform.
                if (textHandling & AnyXmlTextHandling.EntityReference) != 0:
                    if self.__reader.can_resolve_entity:
                        self.__reader.resolve_entity()
                    return True
            # Any other node type is skipped.

        # If reached end of file, signal the caller to stop.
        return False

    def read_double_attribute(self, localName: str, defaultValue: float) -> float:
        s = self.read_attribute(localName, None)
        return formatterpal.parse_double(s) if s is not None else defaultValue

    def read_guid_attribute(self, localName: str, defaultValue: str) -> str:
        s = self.read_attribute(localName, None)
        return str(uuid.UUID(s)) if stringutil.has_chars(s) else defaultValue

    def read_int_attribute(self, localName: str, defaultValue: int) -> int:
        s = self.read_attribute(localName, None)
        return formatterpal.xml_to_int(s) if s is not None else defaultValue

    def read_long_attribute(self, localName: str, defaultValue: int) -> int:
        s = self.read_attribute(localName, None)
        return formatterpal.xml_to_long(s) if s is not None else defaultValue

    def read_next_node(self) -> None:
        # WhitespaceHandling.None is 2 in .NET.
        saved_whitespace_handling = self.__reader.whitespace_handling

        self.__reader.whitespace_handling = 2
        self.__reader.move_to_element()
        self.__reader.read()

        self.__reader.whitespace_handling = saved_whitespace_handling

    @overload
    def read_outer_xml(self) -> str: ...
    @overload
    def read_outer_xml(self, xmlUpdater: IXmlUpdater, namespaceStorage: XmlTextReaderNamespaceStorage, /) -> str: ...
    def read_outer_xml(self, xmlUpdater: IXmlUpdater = ..., namespaceStorage: XmlTextReaderNamespaceStorage = ..., /) -> str:
        if xmlUpdater is ...:
            xmlUpdater = None
        if namespaceStorage is ...:
            namespaceStorage = None

        # WORDSJAVA-944: attribute order changed when the element is read back.
        if xmlUpdater is None and namespaceStorage is None:
            result = xmlutilpal.read_outer_xml(self.__reader)
        else:
            result = xmlutilpal.read_outer_xml(self.__reader, xmlUpdater, namespaceStorage)

        # Skip the ignorable text after the end up to the next node.
        while self.__reader.node_type in (_WHITESPACE, _TEXT, _COMMENT, _SIGNIFICANT_WHITESPACE):
            self.__reader.read()

        return result

    def read_string(self) -> str:
        return self.__reader.read_string()

    def read_string_as_bool(self) -> bool:
        return formatterpal.parse_bool_true_false(self.read_string())

    def read_string_as_double(self) -> float:
        return formatterpal.parse_double(self.read_string())

    def read_string_as_int(self) -> int:
        return formatterpal.xml_to_int(self.read_string())

    def read_string_convert_special_characters(self, isLpwstr: bool) -> str:
        result = self.__reader.read_string()
        if isLpwstr:
            result = result.replace("\r", "")
        return (
            result.replace("_x000d_", "\r")
            .replace("_x000D_", "\r")
            .replace("_x000b_", "\v")
            .replace("_x000B_", "\v")
        )

    def read_u_int_attribute(self, localName: str, defaultValue: int) -> int:
        s = self.read_attribute(localName, None)
        return formatterpal.xml_to_u_int(s) if s is not None else defaultValue

    @property
    def underlying_reader(self) -> XmlTextReader:
        return self.__reader

    @property
    def underlying_stream(self) -> typing.IO[bytes]:
        return self.__underlying_stream

    @property
    def value(self) -> str:
        return self.__reader.value

    @property
    def value_as_bool(self) -> bool:
        return AnyXmlReader.convert_to_bool(self.value)

    @property
    def value_as_double(self) -> float:
        return formatterpal.parse_double(self.value)

    @property
    def value_as_int(self) -> int:
        return formatterpal.xml_to_int(self.value)

    @property
    def value_as_long(self) -> int:
        return formatterpal.xml_to_long(self.value)

    @property
    def value_as_truncated_int(self) -> int:
        # (int)(long & 0xFFFFFFFF): keep the low 32 bits, read as signed.
        masked = formatterpal.parse_int_64(self.__reader.value) & 0xFFFFFFFF
        return ((masked + 2**31) & 0xFFFFFFFF) - 2**31

    @property
    def value_as_u_int(self) -> int:
        return formatterpal.xml_to_u_int(self.value)