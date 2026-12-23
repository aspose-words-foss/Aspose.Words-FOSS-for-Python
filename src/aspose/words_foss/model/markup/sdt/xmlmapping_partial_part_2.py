from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.xml import xmlutilpal
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')

if TYPE_CHECKING:
    from aspose.words_foss.model.markup.customxmlpart import CustomXmlPart
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
    from aspose.words_foss.model.markup.sdt.xmlmappingcontext import XmlMappingContext


def _inner_text(node) -> str:
    """The C# InnerText of a node: the text of all its descendants."""
    if isinstance(node, str):
        return str(node)
    if not isinstance(node.tag, str):
        return node.text or ""
    return "".join(node.itertext())


def _set_inner_text(node, value) -> None:
    """The C# InnerText setter: drop the children, then add one text node."""
    value = "" if value is None else value
    if isinstance(node, str):
        parent = node.getparent()
        if node.is_attribute:
            parent.set(node.attrname, value)
        elif node.is_tail:
            parent.tail = value
        else:
            parent.text = value
    elif not isinstance(node.tag, str):
        node.text = value
    else:
        for child in list(node):
            node.remove(child)
        node.text = value


class XmlMapping_partial_part_2:
    @staticmethod
    def are_same_visible_content(sdt: StructuredDocumentTag, newContent: str) -> bool:
        # WORDSNET-21506 / 23777 / 24529 / 28344: only these SDT types are compared.
        sdt_type = sdt.sdt_type
        if sdt_type != SdtType.PlainText and sdt_type != SdtType.RichText and sdt_type != SdtType.DropDownList:
            return False

        if not stringutil.has_chars(sdt.get_text()):
            return False

        if sdt_type == SdtType.PlainText:
            # WORDSNET-28036 Avoid unwanted update on SDT removal.
            newContent = newContent.rstrip(controlchar.ParagraphBreakChar)
        elif sdt_type == SdtType.DropDownList:
            # WORDSNET-28443 Check DropDownList content by item value.
            item_index = sdt.list_items.index_of_item_value(newContent)
            if item_index >= 0:
                newContent = sdt.list_items[item_index].display_text

        return sdt.visible_text == newContent

    def delete(self) -> None:
        self._XmlMapping__prefix_mappings = ""
        self._XmlMapping__x_path = ""
        self._XmlMapping__store_item_id = ""
        self._XmlMapping__custom_xml_part = None

    def get_value(self) -> str:
        if not self.is_empty:
            xml_nodes = self.get_bound_xml_nodes(None)
            if len(xml_nodes) > 0:
                return _inner_text(xml_nodes[0])
        return None

    @property
    def is_docx_15_extension(self) -> bool:
        sdt = self._XmlMapping__sdt
        return (not self.is_empty) and (
            (sdt.sdt_type == SdtType.RichText)
            or (sdt.sdt_type == SdtType.BuildingBlockGallery)
            or (sdt.sdt_type == SdtType.DocPartObj)
            or (sdt.sdt_type == SdtType.Citation)
            or (sdt.sdt_type == SdtType.Checkbox)
            or sdt.is_repeating_section
            or sdt.is_repeating_section_item
        )

    def resolve_custom_xml_part(self) -> None:
        self._XmlMapping__custom_xml_part = self.get_custom_xml_part_by_id(self.store_item_id)

    @overload
    def set_mapping(self, customXmlPart: CustomXmlPart, xPath: str, prefixMapping: str, /) -> bool: ...
    @overload
    def set_mapping(self, storeItemId: str, xPath: str, prefixMapping: str, /) -> None: ...
    def set_mapping(self, customXmlPart: CustomXmlPart | str, xPath: str, prefixMapping: str, /) -> bool | None:
        if isinstance(customXmlPart, str):
            # Internal SetMapping(string storeItemId, string xPath, string prefixMapping).
            store_item_id = customXmlPart
            self._XmlMapping__prefix_mappings = prefixMapping
            self._XmlMapping__x_path = xPath
            if stringutil.has_chars(store_item_id):
                self._XmlMapping__custom_xml_part = self.get_custom_xml_part_by_id(store_item_id)
            else:
                self._XmlMapping__custom_xml_part = None
            # Store either custom XML part or its ID.
            self._XmlMapping__store_item_id = (
                "" if self._XmlMapping__custom_xml_part is not None else store_item_id
            )
            return None

        argumentutil.check_has_chars(xPath, "xPath")
        argumentutil.check_not_null(customXmlPart, "customXmlPart")

        # The following SDT types cannot be mapped to XML.
        sdt_type = self._XmlMapping__sdt.sdt_type
        if sdt_type in (SdtType.BuildingBlockGallery, SdtType.DocPartObj, SdtType.Citation):
            raise InvalidOperationException("Cannot map a structured document tag of this type to XML data.")

        self.set_mapping("", xPath, prefixMapping)
        self._XmlMapping__custom_xml_part = customXmlPart

        return self.is_mapped

    def set_value(self, value: str) -> None:
        values = [value]
        self.set_values(values)

    def set_values(self, values: list[str]) -> None:
        from aspose.words_foss.model.markup.customxmlutil import create_mapped_xml_node, extract_xml_nodes, is_partner_controls_namespace

        if self.is_empty:
            raise InvalidOperationException("XML mapping is not defined.")

        doc = self._XmlMapping__sdt.fetch_document()
        if self.is_core_properties or self.is_extended_properties:
            # Cover page properties are stored in a special custom XML part by the standard way.
            property_name = self.get_property_name()
            if not stringutil.has_chars(property_name):
                raise InvalidOperationException("Cannot find document property.")

            doc.built_in_document_properties[property_name].value = values[0]
        else:
            xml_part = doc.custom_xml_parts.get_by_id(self.store_item_id)

            if xml_part is None:
                # WORDSNET-28368 Try to find missing part.
                xml_part = self.try_find_missing_part(
                    doc.custom_xml_parts, self.x_path, self.prefix_mappings, self.store_item_id
                )

                if xml_part is None:
                    raise InvalidOperationException("Custom XML part is not found.")

            xml_nodes = extract_xml_nodes(
                xml_part.data, self.x_path, self.prefix_mappings, self.store_item_id, None
            )

            # WORDSNET-28668 Create empty mapped XML node if missing.
            if len(xml_nodes) == 0:
                xml_nodes = create_mapped_xml_node(self.x_path, self.prefix_mappings)

            if len(xml_nodes) != len(values):
                raise InvalidOperationException("Incorrect XML nodes count.")

            if is_partner_controls_namespace(xml_nodes):
                for i in range(len(xml_nodes)):
                    _set_inner_text(xml_nodes[i], values[i])
            else:
                _set_inner_text(xml_nodes[0], values[0])

            memory_stream = MemoryStream()
            xmlutilpal.save_xml(xmlutilpal.owner_document(xml_nodes[0]), memory_stream)
            xml_part.data = memory_stream.to_array()

    def set_x_path(self, value: str) -> None:
        self._XmlMapping__x_path = value

    @staticmethod
    def update_checkbox(sdt: StructuredDocumentTag, value: str) -> bool:
        new_checked = (value == "1") or (value == "true")

        # WORDSNET-24036 Word updates checkbox content only when value is changed.
        if sdt.checked != new_checked:
            sdt.checked = new_checked

        return True

    @overload
    def update_content(self) -> bool: ...
    @overload
    def update_content(self, ctx: XmlMappingContext, /) -> bool: ...
    def update_content(self, ctx: XmlMappingContext = ..., /) -> bool:
        from aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument import SuspendMappedCustomXmlUpdateDocument
        from aspose.words_foss.model.markup.sdt.xmlmappingcontext import XmlMappingContext

        if ctx is ...:
            ctx = XmlMappingContext()

        with SuspendMappedCustomXmlUpdateDocument(self._XmlMapping__sdt.document):
            return XmlMapping_partial_part_2.update_data_bound_content(self._XmlMapping__sdt, ctx)

    @staticmethod
    def update_data_bound_content(sdt: StructuredDocumentTag, ctx: XmlMappingContext) -> bool:
        from aspose.words_foss.model.markup.customxmlutil import get_overall_inner_text
        from aspose.words_foss.model.markup.sdt.sdtcontenthelper import get_sdt_date_display_value, insert_default_content, replace_content_with_placeholder, set_display_text
        from aspose.words_foss.model.markup.sdt.sdtrepeatingsection import SdtRepeatingSection
        from aspose.words_foss.model.markup.sdt.xmlmapping import XmlMapping

        if not sdt.can_be_updated:
            return True

        # No data binding - treat update as successful.
        if sdt.xml_mapping.is_empty:
            return True

        if not sdt.xml_mapping.is_valid:
            return False

        # WORDSNET-16888 Break cyclic reference for nested SDT.
        if sdt.parent_node.node_type == NodeType.StructuredDocumentTag:
            parent_sdt = sdt.parent_node
            if (sdt.xml_mapping.x_path == parent_sdt.xml_mapping.x_path
                    and sdt.xml_mapping.prefix_mappings == parent_sdt.xml_mapping.prefix_mappings):
                return True

        if not sdt.is_updateable:
            return False

        if sdt.is_repeating_section:
            return SdtRepeatingSection.update_repeating_section(sdt)

        xml_nodes = sdt.xml_mapping.get_bound_xml_nodes(ctx)

        if len(xml_nodes) > 0:
            new_content = get_overall_inner_text(xml_nodes)

            # WORDSNET-28846 Update if IsShowingPlaceholder is set, regardless of equal content.
            if (XmlMapping_partial_part_2.are_same_visible_content(sdt, new_content)
                    and not sdt.is_showing_placeholder_text):
                return False

            if stringutil.has_chars(new_content):
                sdt_type = sdt.sdt_type

                if sdt_type == SdtType.PlainText:
                    # WORDSNET-20331 Word does not update PlainText content if bound node has child node.
                    if XmlMapping.has_child_element_node(xml_nodes[0]):
                        return False

                    return XmlMapping.update_textbox_sdt(sdt, new_content, ctx)

                if sdt_type == SdtType.RichText:
                    return XmlMapping.update_textbox_sdt(sdt, new_content, ctx)

                if sdt_type in (SdtType.ComboBox, SdtType.DropDownList):
                    # See ISO 29500, 17.5.2.5, 15 for getting display value of SDT bound to XML.
                    drop_down_list_props = sdt.control_properties
                    list_items = drop_down_list_props.list_items

                    # Searching for the value in list items.
                    item_index = list_items.index_of_item_value(new_content)
                    if item_index >= 0:
                        set_display_text(sdt, list_items[item_index].display_text)
                        list_items.selected_value = list_items[item_index]
                        list_items.last_item_value = None  # if the last value is different, clear it
                        return True

                    # If the XML node value equals the last value, current display text is retained.
                    retain_cur_display_text = (
                        (list_items.last_item_value == new_content)
                        and (sdt.get_child_nodes(NodeType.Any, False).count > 0)
                    )
                    if not retain_cur_display_text:
                        set_display_text(sdt, new_content)

                    return True

                if sdt_type == SdtType.Date:
                    sdt_date_display_value = get_sdt_date_display_value(sdt, new_content, ctx)

                    if sdt.visible_text != sdt_date_display_value:
                        set_display_text(sdt, sdt_date_display_value)

                    # WORDSNET-24530 Return false only in a case of issues while updating.
                    return True

                if sdt_type == SdtType.Picture:
                    return XmlMapping.update_picture(sdt, new_content)

                if sdt_type == SdtType.Checkbox:
                    return XmlMapping_partial_part_2.update_checkbox(sdt, new_content)
            else:
                # WORDSNET-21979 Update SDT with the default content when mapped value is empty.
                if not sdt.is_showing_placeholder_text:
                    insert_default_content(sdt, True)

                return True
        else:
            if sdt.xml_mapping.is_core_properties:
                # Content bound to empty core property should be replaced with placeholder.
                replace_content_with_placeholder(sdt)

                # Lets think that it is successful update.
                return True

        # Data binding is failed.
        return False


from inspect import getattr_static as _static

XmlMapping_partial_part_2.set_mapping = _api.keywords(_static(XmlMapping_partial_part_2, 'set_mapping'), False, [['customXmlPart', 'xPath', 'prefixMapping'], ['storeItemId', 'xPath', 'prefixMapping']])
