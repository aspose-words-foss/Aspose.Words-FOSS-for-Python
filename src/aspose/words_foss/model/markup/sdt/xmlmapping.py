from __future__ import annotations

from lxml import etree

from aspose.words_foss.model.document import document
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.markup.sdt.xmlmapping_partial_part_1 import XmlMapping_partial_part_1
from aspose.words_foss.model.markup.sdt.xmlmapping_partial_part_2 import XmlMapping_partial_part_2
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.stringtostringdictionary import StringToStringDictionary
    from aspose.foundation.opcpackaging import opccorepropertieswriter
    from aspose.foundation.xml import xmlutilpal
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.words_foss.model.properties.builtindocumentproperties import BuiltInDocumentProperties
    from aspose.words_foss.model.markup.customxmlpart import CustomXmlPart
    from aspose.words_foss.model.markup.customxmlpartcollection import CustomXmlPartCollection
    from aspose.words_foss.model.markup import customxmlutil
    from aspose.words_foss.model.properties import propertyname
    from dotnet.encoding import MemoryStream
    from dotnet.xml import XmlNodeType
    from aspose.words_foss.model.markup.sdt.xmlmappingcontext import XmlMappingContext
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringToStringDictionary = _lazy_import(globals(), 'StringToStringDictionary', 'aspose.foundation.collections.auto.stringtostringdictionary', 'StringToStringDictionary')
    opccorepropertieswriter = _lazy_import(globals(), 'opccorepropertieswriter', 'aspose.foundation.opcpackaging', 'opccorepropertieswriter')
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')
    AnyXmlBuilder = _lazy_import(globals(), 'AnyXmlBuilder', 'aspose.foundation.xml.anyxmlbuilder', 'AnyXmlBuilder')
    CustomXmlPart = _lazy_import(globals(), 'CustomXmlPart', 'aspose.words_foss.model.markup.customxmlpart', 'CustomXmlPart')
    customxmlutil = _lazy_import(globals(), 'customxmlutil', 'aspose.words_foss.model.markup', 'customxmlutil')
    propertyname = _lazy_import(globals(), 'propertyname', 'aspose.words_foss.model.properties', 'propertyname')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    XmlNodeType = _lazy_import(globals(), 'XmlNodeType', 'dotnet.xml', 'XmlNodeType')


class XmlMapping(XmlMapping_partial_part_1, XmlMapping_partial_part_2):
    __core_properties_store_item_id: str = "{6C3C8BC8-F283-45AE-878A-BAB7291924A1}"
    __extended_properties_store_item_id: str = "{6668398D-A668-4E3E-A5EB-62B293D839F1}"
    __default_core_props_prefix_mapping: str = (
        "xmlns:ns0='http://purl.org/dc/elements/1.1/' "
        "xmlns:ns1='http://schemas.openxmlformats.org/package/2006/metadata/core-properties'"
    )
    __path_to_property_name: StringToStringDictionary

    @classmethod
    def _static_init(cls) -> None:
        cls.__path_to_property_name = StringToStringDictionary(False)
        cls.__path_to_property_name.add("title", propertyname.Title)
        cls.__path_to_property_name.add("subject", propertyname.Subject)
        cls.__path_to_property_name.add("creator", propertyname.Author)
        cls.__path_to_property_name.add("keywords", propertyname.Keywords)
        cls.__path_to_property_name.add("description", propertyname.Comments)
        cls.__path_to_property_name.add("category", propertyname.Category)
        cls.__path_to_property_name.add("contentStatus", propertyname.ContentStatus)

    def __init__(self, sdt: StructuredDocumentTag) -> None:
        self.__x_path: str = ""
        self.__prefix_mappings: str = ""
        self.__store_item_id: str = None
        self.__custom_xml_part: CustomXmlPart = None
        self.__store_item_checksum: str = None
        self.__sdt: StructuredDocumentTag = sdt

    def checksum_not_equal(self, context: XmlMappingContext) -> bool:
        if self.is_empty:
            return False

        if not stringutil.has_chars(self.store_item_checksum):
            return True

        # WORDSNET-22189 Do not update SDT content when XML part checksum equal to saved in the SDT.
        actual_checksum = context.get_store_item_checksum(self)

        return actual_checksum != self.store_item_checksum

    def clone(self, parentSdt: StructuredDocumentTag) -> XmlMapping:
        # On cloning a document, parentSdt has still source document as parent here, so custom XML part has to
        # be resolved later in the ResolveCustomXmlPart method.
        lhs = object.__new__(type(self))
        lhs.__dict__.update(self.__dict__)
        lhs.__sdt = parentSdt

        # On cloning from one document to another, mCustomXmlPart refers to an XML part of another document:
        # need to reassign reference using mStoreItemId to be resolved to correct XML part in CustomXmlPart
        # property getter on accessing.
        if self.__custom_xml_part is not None:
            self.__store_item_id = self.__custom_xml_part.id
            self.__custom_xml_part = None

        return lhs

    @staticmethod
    def create_core_properties_xml(props: BuiltInDocumentProperties) -> list[int]:
        stream = MemoryStream()
        xml_builder = AnyXmlBuilder(stream, True)

        # AM. This code slightly duplicates DocxWriter.WriteCoreProperties
        # but I think links to DocxWriter from here is worse.
        opccorepropertieswriter.write(
            xml_builder,
            props.title,
            props.subject,
            props.author,
            props.keywords,
            props.comments,
            props.last_saved_by,
            str(props.revision_number),
            props.last_printed,
            props.created_time,
            props.last_saved_time,
            props.category,
            props.content_status,
            "",
            "",
        )

        return stream.to_array()

    @staticmethod
    def create_extended_properties_xml(props: BuiltInDocumentProperties) -> list[int]:
        stream = MemoryStream()
        xml_builder = AnyXmlBuilder(stream, True)

        # This code slightly duplicates DocxExtendedPropertiesWriter.Write,
        # but probably reference to DocxExtendedPropertiesWriter from here is worse.
        xml_builder.start_document("Properties")

        xml_builder.write_attribute_string(
            "xmlns",
            "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        )
        xml_builder.write_attribute_string(
            "xmlns:vt",
            "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
        )

        # Only two properties are allowed in MS Word.
        xml_builder.write_optional_element("Manager", props.manager)
        xml_builder.write_element("Company", props.company)

        xml_builder.end_document()

        return stream.to_array()

    @property
    def custom_xml_part(self) -> CustomXmlPart:
        if self.is_core_properties and self.__custom_xml_part is None:
            # WORDSNET-27328 Create runtime CustomXmlPart for core properties mapping.
            doc = self.__sdt.document

            if isinstance(doc, document.Document):
                self.__custom_xml_part = CustomXmlPart()
                self.__custom_xml_part.id = self.__core_properties_store_item_id
                self.__custom_xml_part.data = self.create_core_properties_xml(
                    doc.built_in_document_properties
                )
                self.__custom_xml_part.schemas.add(
                    "http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
                )
                self.__custom_xml_part.schemas.add("http://purl.org/dc/elements/1.1/")

        if self.__custom_xml_part is None and stringutil.has_chars(self.__store_item_id):
            self.__custom_xml_part = self.get_custom_xml_part_by_id(self.__store_item_id)
            # Store either custom XML part or store item ID.
            if self.__custom_xml_part is not None:
                self.__store_item_id = None

        return self.__custom_xml_part

    def get_bound_xml_nodes(self, ctx: XmlMappingContext) -> list[etree._Element]:
        doc = self.__sdt.fetch_document()

        xml_nodes = []

        if self.is_core_properties:
            core_props_xml = self.create_core_properties_xml(doc.built_in_document_properties)

            # WORDSNET-25289 Use default prefix mapping for core properties.
            prefix_mapping = (
                self.prefix_mappings
                if stringutil.has_chars(self.prefix_mappings)
                else self.__default_core_props_prefix_mapping
            )

            xml_nodes = customxmlutil.extract_xml_nodes(
                core_props_xml,
                self.x_path,
                prefix_mapping,
                self.store_item_id,
                ctx,
            )
        elif self.is_extended_properties:
            xml_nodes = customxmlutil.extract_xml_nodes(
                self.create_extended_properties_xml(doc.built_in_document_properties),
                self.x_path,
                self.prefix_mappings,
                self.store_item_id,
                ctx,
            )
        else:
            part = doc.custom_xml_parts.get_by_id(self.store_item_id)

            if part is None:
                # StoreItemId is specified but corresponding custom XML part is missed.

                # WARN. Unable to find custom XML part with given ID.

                # WORDSNET-21591 Seems that Word does not update content of inner SDT in case of missing custom XML part.
                update_missing = ctx is None or self.__sdt not in ctx.inner_tags

                if update_missing:
                    # AM. Part not found but for TestJira3913.docx Word gets data somehow. I think it tries every part.
                    part = self.try_find_missing_part(
                        doc.custom_xml_parts,
                        self.x_path,
                        self.prefix_mappings,
                        self.store_item_id,
                    )

            if part is not None:
                # Seems MS Word updates StoreItemId with part identifier if missing but lets postpone.

                # Part is found, get node.
                xml_nodes = customxmlutil.extract_xml_nodes(
                    part.data,
                    self.x_path,
                    self.prefix_mappings,
                    part.id,
                    ctx,
                )

        return xml_nodes

    def get_custom_xml_part_by_id(self, partId: str) -> CustomXmlPart:
        doc = self.__sdt.document
        if isinstance(doc, document.Document):
            return doc.custom_xml_parts.get_by_id(partId)
        return None

    def get_property_name(self) -> str:
        if not self.is_core_properties and not self.is_extended_properties:
            return None

        xpath = self.__x_path
        if (
            xpath is None
            or (self.is_core_properties and "COREPROPERTIES" not in xpath.upper())
            or (self.is_extended_properties and "PROPERTIES" not in xpath.upper())
        ):
            return None

        before_index = xpath.rfind("/")
        if before_index < 0:
            before_index = xpath.rfind("\\")
        if before_index < 0:
            return None

        after_index = xpath.rfind("[")
        if after_index < 0 or after_index < before_index:
            after_index = len(xpath)

        node_name = xpath[before_index + 1:after_index]

        prefix_index = node_name.find(":")
        if prefix_index >= 0:
            node_name = node_name[prefix_index + 1:]

        if self.is_core_properties:
            if self.__path_to_property_name.contains_key(node_name):
                return self.__path_to_property_name[node_name]
            return None
        else:
            return node_name

    @staticmethod
    def has_child_element_node(xmlNode: etree._Element) -> bool:
        node_list = [] if isinstance(xmlNode, str) else xmlNode.xpath("node()")
        for i in range(len(node_list)):
            if xmlutilpal.is_node_type(node_list[i], XmlNodeType.Element):
                return True

        return False

    @property
    def is_core_properties(self) -> bool:
        return self.store_item_id == self.__core_properties_store_item_id

    @property
    def is_empty(self) -> bool:
        return (
            not stringutil.has_chars(self.__x_path)
            and not stringutil.has_chars(self.__prefix_mappings)
            and not stringutil.has_chars(self.__store_item_id)
            and self.__custom_xml_part is None
        )

    @property
    def is_extended_properties(self) -> bool:
        return self.store_item_id == self.__extended_properties_store_item_id

    @property
    def is_mapped(self) -> bool:
        if not self.is_valid:
            return False

        return self.mapped_nodes_count > 0

    @property
    def is_valid(self) -> bool:
        return stringutil.has_chars(self.x_path)

    @property
    def mapped_nodes_count(self) -> int:
        return len(self.get_bound_xml_nodes(None))

    @property
    def prefix_mappings(self) -> str:
        return self.__prefix_mappings

    @property
    def store_item_checksum(self) -> str:
        return self.__store_item_checksum

    @store_item_checksum.setter
    def store_item_checksum(self, value: str) -> None:
        self.__store_item_checksum = value

    @property
    def store_item_id(self) -> str:
        if self.__custom_xml_part is not None:
            return self.__custom_xml_part.id
        return self.__store_item_id if stringutil.has_chars(self.__store_item_id) else ""

    @store_item_id.setter
    def store_item_id(self, value: str) -> None:
        self.__custom_xml_part = self.get_custom_xml_part_by_id(value)
        # Store either custom XML part or store item ID.
        self.__store_item_id = value if self.__custom_xml_part is None else ""

    @staticmethod
    def try_find_missing_part(
        customXmlParts: CustomXmlPartCollection,
        xPath: str,
        prefixMappings: str,
        storeItemId: str,
    ) -> CustomXmlPart:
        for customXmlPart in customXmlParts:
            # Note this operation should not be cached as we actually accessed data incorrectly.
            xml_nodes = customxmlutil.extract_xml_nodes(
                customXmlPart.data, xPath, prefixMappings, storeItemId, None
            )
            if len(xml_nodes) > 0:
                return customXmlPart

        return None

    @property
    def x_path(self) -> str:
        return self.__x_path

    xpath = x_path


XmlMapping._static_init()
