from __future__ import annotations
import typing
from functools import cmp_to_key

from aspose.words_foss.rw.officecrypto.transform import Transform
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.xml import anyxmltexthandlingconsts
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import StringBuilder
    from dotnet.encoding import UTF8Encoding
    from dotnet.encoding import streams
    from dotnet.xml import XmlNodeType
    from aspose.words_foss.rw.officecrypto.xmlattribute import XmlAttribute
    from aspose.words_foss.rw.officecrypto.xmlattributescomparer import XmlAttributesComparer
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    anyxmltexthandlingconsts = _lazy_import(globals(), 'anyxmltexthandlingconsts', 'aspose.foundation.xml', 'anyxmltexthandlingconsts')
    AnyXmlBuilder = _lazy_import(globals(), 'AnyXmlBuilder', 'aspose.foundation.xml.anyxmlbuilder', 'AnyXmlBuilder')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    UTF8Encoding = _lazy_import(globals(), 'UTF8Encoding', 'dotnet.encoding', 'UTF8Encoding')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    XmlNodeType = _lazy_import(globals(), 'XmlNodeType', 'dotnet.xml', 'XmlNodeType')
    XmlAttribute = _lazy_import(globals(), 'XmlAttribute', 'aspose.words_foss.rw.officecrypto.xmlattribute', 'XmlAttribute')
    XmlAttributesComparer = _lazy_import(globals(), 'XmlAttributesComparer', 'aspose.words_foss.rw.officecrypto.xmlattributescomparer', 'XmlAttributesComparer')


class C14Transform(Transform):
    Algorithm: str = "http://www.w3.org/TR/2001/REC-xml-c14n-20010315"

    def __init__(self) -> None:
        super().__init__()
        self.__prev_node_type: XmlNodeType = XmlNodeType.Document
        self.__propagating_namespace: str = None

    def apply(self, xml: typing.IO[bytes]) -> MemoryStream:
        stream = MemoryStream()
        if streams.length(xml) == 0:
            return stream

        builder = AnyXmlBuilder(stream, UTF8Encoding(False), False)
        reader = AnyXmlReader(xml, False)
        cur_node_name = reader.local_name
        while reader.read_child_with_text_values(cur_node_name, anyxmltexthandlingconsts.All):
            self.process_node(reader, builder, None)

        builder.flush()
        return stream

    @staticmethod
    def canonicalize_text(text: str) -> str:
        sb = StringBuilder()
        for i in range(len(text)):
            c = text[i]
            if c == "&":
                sb.append("&amp;")
            elif c == "<":
                sb.append("&lt;")
            elif c == ">":
                sb.append("&gt;")
            elif c == "\r":
                # Convert "\r\n" to "\n".
                if (i + 1) == len(text) or text[i + 1] != "\n":
                    sb.append(c)
            else:
                sb.append(c)

        return sb.to_string()

    def process_attributes(self, reader: AnyXmlReader, builder: AnyXmlBuilder, parentNamespaces: list[XmlAttribute]) -> list[XmlAttribute]:
        # Collect attributes and namespaces separately to order them according to spec - 2.2 Document Order.
        namespaces: list[XmlAttribute] = []
        attributes: list[XmlAttribute] = []

        empty_namespace = None
        while reader.move_to_next_attribute(False):
            xml_attribute = XmlAttribute(reader)
            if xml_attribute.is_namespace:
                # Word removes empty xmlns="" only in a specific case: when such a namespace is the
                # single namespace of the element, it is preserved.
                if xml_attribute.value:
                    namespaces.append(xml_attribute)
                else:
                    empty_namespace = xml_attribute
            else:
                attributes.append(xml_attribute)

        # Add propagated namespace to the topmost element nodes, if specified.
        if self.__propagating_namespace is not None and parentNamespaces is None:
            propagated_namespace = XmlAttribute("xmlns", self.__propagating_namespace)
            if not propagated_namespace.exists(namespaces):
                namespaces.append(propagated_namespace)

        # See 2.3 Processing Model - Namespace Nodes.
        self.remove_inherited_namespaces(namespaces, parentNamespaces)

        # See explanation above.
        if empty_namespace is not None and len(namespaces) == 0:
            namespaces.append(empty_namespace)

        comparer = XmlAttributesComparer()
        namespaces.sort(key=cmp_to_key(comparer.compare))
        self.write_attributes(namespaces, builder)

        attributes.sort(key=cmp_to_key(comparer.compare))
        self.write_attributes(attributes, builder)

        return namespaces

    def process_c_data_node(self, reader: AnyXmlReader, builder: AnyXmlBuilder) -> bool:

        text = self.canonicalize_text(reader.value)
        if len(text) > 0:
            if self.__prev_node_type == XmlNodeType.ProcessingInstruction:
                builder.write_raw("\n")

            builder.write_raw(text)
            return True

        return False

    def process_element_node(self, reader: AnyXmlReader, builder: AnyXmlBuilder, parentNamespaces: list[XmlAttribute]) -> None:

        if self.__prev_node_type == XmlNodeType.ProcessingInstruction:
            builder.write_raw("\n")

        element_name = reader.name
        builder.start_element(element_name)

        element_local_name = reader.local_name

        # Process attributes (namespaces and regular attributes).
        namespaces = self.process_attributes(reader, builder, parentNamespaces)

        # We need all namespaces starting from the root node up to the current node.
        if parentNamespaces is not None:
            namespaces.extend(parentNamespaces)

        # Process nested element nodes.
        while reader.read_child_with_text_values(element_local_name, anyxmltexthandlingconsts.All):
            self.process_node(reader, builder, namespaces)

        builder.full_end_element(element_name)

    def process_entity_reference_node(self, reader: AnyXmlReader, builder: AnyXmlBuilder, parentNamespaces: list[XmlAttribute]) -> bool:

        value = reader.value
        if value is not None:
            builder.write_raw(value)
            return True

        entity_name = reader.local_name
        is_empty = True
        while reader.read_child_with_text_values(entity_name, anyxmltexthandlingconsts.All):
            if self.process_node(reader, builder, parentNamespaces):
                is_empty = False

        return is_empty

    def process_node(self, reader: AnyXmlReader, builder: AnyXmlBuilder, parentNamespaces: list[XmlAttribute]) -> bool:
        has_data = True
        node_type = reader.node_type
        if node_type == XmlNodeType.Element:
            self.process_element_node(reader, builder, parentNamespaces)
        elif node_type == XmlNodeType.Text:
            has_data = self.process_text_node(reader, builder)
        elif node_type in (XmlNodeType.SignificantWhitespace, XmlNodeType.Whitespace):
            has_data = self.process_whitespace_node(reader, builder)
        elif node_type == XmlNodeType.ProcessingInstruction:
            self.process_pi_node(reader, builder)
        elif node_type == XmlNodeType.CDATA:
            has_data = self.process_c_data_node(reader, builder)
        elif node_type == XmlNodeType.EntityReference:
            has_data = self.process_entity_reference_node(reader, builder, parentNamespaces)

        # Set the type of previously processed node, which has non-zero data length.
        if has_data:
            self.__prev_node_type = node_type

        return has_data

    def process_pi_node(self, reader: AnyXmlReader, builder: AnyXmlBuilder) -> None:

        if self.__prev_node_type != XmlNodeType.Document:
            builder.write_raw("\n")

        # An empty data writes an extra space before '?>', so the instruction name is written raw instead.
        data = self.canonicalize_text(reader.value)
        if stringutil.has_chars(data):
            builder.write_processing_instruction(reader.local_name, data)
        else:
            builder.write_raw(f"<?{reader.local_name}?>")

    @staticmethod
    def process_text_node(reader: AnyXmlReader, builder: AnyXmlBuilder) -> bool:

        return C14Transform.write_filtered_string(builder, reader.value)

    def process_whitespace_node(self, reader: AnyXmlReader, builder: AnyXmlBuilder) -> bool:

        if reader.underlying_reader.depth == 0:
            return False

        if self.__prev_node_type == XmlNodeType.ProcessingInstruction:
            builder.write_raw("\n")

        return C14Transform.write_filtered_string(builder, reader.value)

    def propagate_namespace(self, ns: str) -> None:
        self.__propagating_namespace = ns

    def read(self, reader: AnyXmlReader) -> None:
        # Nothing to read
        pass

    @staticmethod
    def remove_equal_namespaces(referenceNamespace: XmlAttribute, namespaces: list[XmlAttribute]) -> None:

        for i in range(len(namespaces) - 1, -1, -1):
            cur_namespace = namespaces[i]
            if cur_namespace.equals(referenceNamespace):
                del namespaces[i]

    @staticmethod
    def remove_inherited_namespaces(namespaces: list[XmlAttribute], parentNamespaces: list[XmlAttribute]) -> None:
        if parentNamespaces is None:
            return

        for parent_namespace in parentNamespaces:
            C14Transform.remove_equal_namespaces(parent_namespace, namespaces)

            if len(namespaces) == 0:
                break

    def write(self, writer: AnyXmlBuilder) -> None:
        writer.start_element("Transform")
        writer.write_attribute_string("Algorithm", self.Algorithm)
        writer.end_element("Transform")

    @staticmethod
    def write_attributes(attributes: list[XmlAttribute], builder: AnyXmlBuilder) -> None:
        for attribute in attributes:
            builder.write_attribute_string(attribute.name, attribute.value)

    @staticmethod
    def write_filtered_string(builder: AnyXmlBuilder, value: str) -> bool:
        text = builder.filter_invalid_xml_chars(value.replace("\r\n", "\n"))
        builder.write_string(text)

        return len(text) > 0