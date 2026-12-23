from __future__ import annotations
import functools
import typing

from dotnet.collections import IComparer
from aspose.words_foss.rw.officecrypto.transform import Transform
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.base.stringordinalcomparer import StringOrdinalComparer
    from aspose.foundation.opcpackaging.opcrelationship import OpcRelationship
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
else:
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    StringOrdinalComparer = _lazy_import(globals(), 'StringOrdinalComparer', 'aspose.foundation.base.stringordinalcomparer', 'StringOrdinalComparer')
    OpcRelationship = _lazy_import(globals(), 'OpcRelationship', 'aspose.foundation.opcpackaging.opcrelationship', 'OpcRelationship')
    AnyXmlBuilder = _lazy_import(globals(), 'AnyXmlBuilder', 'aspose.foundation.xml.anyxmlbuilder', 'AnyXmlBuilder')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')


class RelationshipTransform(Transform, IComparer):
    Algorithm: str = "http://schemas.openxmlformats.org/package/2006/RelationshipTransform"

    def __init__(self) -> None:
        super().__init__()
        self.__relationship_references: list[str] = []
        self.__relationships_group_references: list[str] = []

    def add_relationship_reference(self, id: str) -> None:
        self.__relationship_references.append(id)

    def add_relationships_group_reference(self, type: str) -> None:
        if type not in self.__relationships_group_references:
            self.__relationships_group_references.append(type)

    def apply(self, stream: typing.IO[bytes]) -> MemoryStream:
        reader = AnyXmlReader(stream)
        relationships: list[OpcRelationship] = []

        while reader.read_child("Relationships"):
            if reader.local_name == "Relationship":
                self.read_relationship(reader, relationships)
            else:
                raise InvalidOperationException(
                    f"Unexpected element '{reader.local_name}'.")

        # Sort relationship by Id.
        relationships.sort(key=functools.cmp_to_key(self.compare))

        output = MemoryStream()
        xml_builder = AnyXmlBuilder(output, False)

        xml_builder.start_document("Relationships")
        xml_builder.write_attribute_string(
            "xmlns", "http://schemas.openxmlformats.org/package/2006/relationships")
        for rel in relationships:
            # Output relationship only if it has allowed Id or allowed Type.
            if (rel.id in self.__relationship_references
                    or rel.type_ in self.__relationships_group_references):
                xml_builder.start_element("Relationship")

                xml_builder.write_attribute_string("Id", rel.id)
                xml_builder.write_attribute_string("Type", rel.type_)
                xml_builder.write_attribute_string("Target", rel.target)
                xml_builder.write_attribute_string(
                    "TargetMode", "External" if rel.is_external else "Internal")

                xml_builder.end_element("Relationship")

        xml_builder.end_document()
        return output

    def compare(self, x: OpcRelationship, y: OpcRelationship) -> int:
        return StringOrdinalComparer.Default.compare(x.id, y.id)

    def read(self, reader: AnyXmlReader) -> None:
        while reader.read_child("Transform"):
            if reader.local_name == "RelationshipReference":
                # Collect allowed relationship references.
                self.add_relationship_reference(reader.read_attribute("SourceId", None))
            elif reader.local_name == "RelationshipsGroupReference":
                # Collect allowed relationship types.
                self.add_relationships_group_reference(reader.read_attribute("SourceType", None))

    @staticmethod
    def read_relationship(reader: AnyXmlReader, relationships: list[OpcRelationship]) -> None:
        id_ = ""
        type_ = ""
        target = ""
        is_external = False

        while reader.move_to_next_attribute():
            if reader.local_name == "Id":
                id_ = reader.value
            elif reader.local_name == "Type":
                type_ = reader.value
            elif reader.local_name == "Target":
                target = reader.value
            elif reader.local_name == "TargetMode":
                is_external = (reader.value == "External")
            else:
                # Ignore any other attributes might occur.
                pass

        relationships.append(OpcRelationship(id_, type_, target, is_external))

    def write(self, writer: AnyXmlBuilder) -> None:
        writer.start_element("Transform")
        writer.write_attribute_string("Algorithm", self.Algorithm)

        for rel in self.__relationship_references:
            writer.start_element("mdssi:RelationshipReference")
            writer.write_attribute_string("SourceId", rel)
            writer.end_element("mdssi:RelationshipReference")

        for rel_group in self.__relationships_group_references:
            writer.start_element("opc:RelationshipsGroupReference")
            writer.write_attribute_string("SourceType", rel_group)
            writer.end_element("opc:RelationshipsGroupReference")

        writer.end_element("Transform")