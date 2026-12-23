from __future__ import annotations

import re
from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.markup.sdt.sdtcontrolproperties import SdtControlProperties
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import CompareOptions
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    CompareOptions = _lazy_import(globals(), 'CompareOptions', 'dotnet.globalization', 'CompareOptions')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')


def _node_list(nodes) -> list:
    return [nodes[k] for k in range(nodes.count)]


class SdtRepeatingSection(SdtControlProperties):
    __index_regex: re.Pattern[str] = re.compile(r"^\[\d+\]")

    class SdtRepeatingSectionContext:
        def __init__(self, rootXPath: str) -> None:
            self.__updated_sections: HashSetGeneric[SdtRepeatingSection] = HashSetGeneric()
            self.__current_data_item_index: int = 0
            self.__root_x_path: str = rootXPath

        @property
        def current_data_item_index(self) -> int:
            return self.__current_data_item_index

        @current_data_item_index.setter
        def current_data_item_index(self, value: int) -> None:
            self.__current_data_item_index = value

        @property
        def root_x_path(self) -> str:
            return self.__root_x_path

        @property
        def updated_sections(self) -> HashSetGeneric[SdtRepeatingSection]:
            return self.__updated_sections

    def __init__(self) -> None:
        super().__init__()
        self.__section_title: str = None
        self.__do_not_allow_insert_delete_section: bool = False

    @staticmethod
    def calc_child_repeating_section_items(repeatingSection: StructuredDocumentTag) -> int:
        count = 0
        for sdt in _node_list(repeatingSection.get_child_nodes(NodeType.StructuredDocumentTag, False)):
            if sdt.is_repeating_section_item:
                count += 1
        return count

    @property
    def do_not_allow_insert_delete_section(self) -> bool:
        return self.__do_not_allow_insert_delete_section

    @do_not_allow_insert_delete_section.setter
    def do_not_allow_insert_delete_section(self, value: bool) -> None:
        self.__do_not_allow_insert_delete_section = value

    @staticmethod
    def extract_repeating_section_items(repeatingSection: StructuredDocumentTag) -> None:
        # There can be some other types of SDTs inside repeating section,
        # than repeating items. See for example TestSdt.TestJira8888().
        # So, we should calculate repeating items actual count.
        data_item_count = 0 if repeatingSection.xml_mapping.is_empty else repeatingSection.xml_mapping.mapped_nodes_count

        # WORDSNET-16155 AW must not remove repeating sections, when document contains invalid XPath in SDT.
        # Don't analyze nested sections, at this case order of sections can be wrong (see TestJira16155).
        if data_item_count == 0:
            return

        parent_node = repeatingSection

        # WORDSNET-24905 RepeatingSectionItem is not immediate child of RepeatingSection.
        first_child = repeatingSection.first_child
        if first_child is not None and first_child.node_type == NodeType.Table:
            parent_node = first_child

        repeating_section_children = parent_node.get_child_nodes(NodeType.StructuredDocumentTag, False)

        items_to_remove: list[StructuredDocumentTag] = []
        template_item = None

        # Go throughout the all children SDT to find nested repeating sections to update them recursively.
        repeating_items_count = 0
        i = 0
        while i < repeating_section_children.count:
            repeating_section_child = repeating_section_children[i]
            child_sdts = repeating_section_child.get_child_nodes(NodeType.StructuredDocumentTag, False)

            j = 0
            while j < child_sdts.count:
                child_sdt = child_sdts[j]

                # MS Word moves a repeating section with data binding inside the first repeating item up to
                # the level of a parent repeating section at some cases. See TestSdt.TestNestedRepeatingSection().
                if (repeating_section_child.is_repeating_section_item
                        and child_sdt.is_repeating_section
                        and parent_node.node_type == NodeType.StructuredDocumentTag):
                    SdtRepeatingSection.move_nested_repeating_section_if_needed(child_sdt, parent_node)
                j += 1

            # Count repeating section items and remember last of them
            # to use as the template for all missed repeating items.
            if repeating_section_child.is_repeating_section_item:
                repeating_item = repeating_section_child

                if repeating_item.has_child_nodes and repeating_items_count < data_item_count:
                    repeating_items_count += 1
                    template_item = repeating_section_child

                    SdtRepeatingSection.update_nested_x_path(repeatingSection, repeating_item, i)
                else:
                    if repeating_item not in items_to_remove:
                        items_to_remove.append(repeating_item)
            i += 1

        # Remove superfluous repeating section items.
        for item in items_to_remove:
            item.remove()

        if template_item is None:
            return

        # Create missed repeating items.
        for i in range(repeating_items_count, data_item_count):
            new_repeating_item = template_item.clone(True)

            SdtRepeatingSection.update_nested_x_path(repeatingSection, new_repeating_item, i)

            parent_node.insert_after(new_repeating_item, template_item)

    @staticmethod
    def fill_with_data(sdt: StructuredDocumentTag, context: SdtRepeatingSection.SdtRepeatingSectionContext) -> None:
        child_tags = sdt.get_child_nodes(NodeType.StructuredDocumentTag, True)
        for child_tag in _node_list(child_tags):
            SdtRepeatingSection.fill_with_data_core(sdt, child_tag, context)

    @staticmethod
    def fill_with_data_core(parentSdt: StructuredDocumentTag, sdt: StructuredDocumentTag, context: SdtRepeatingSection.SdtRepeatingSectionContext) -> None:
        root_x_path = context.root_x_path
        regex = re.compile(re.escape(root_x_path) + r"\[(\d+)\].*", re.IGNORECASE)

        if not sdt.xml_mapping.is_empty and sdt.xml_mapping.is_valid:
            child_x_path = sdt.xml_mapping.x_path
            new_data_index = str(context.current_data_item_index + 1)

            # Update XPath using rootXPath as 'key'.
            match = regex.search(child_x_path)
            if match is not None:
                sdt.xml_mapping.set_x_path(SdtRepeatingSection.replace_index(match, new_data_index))

                # Recursively update SDT data bound content.
                parentSdt.xml_mapping.update_content()
            else:
                # WORDSNET-12206 If XPath has no node index, add it
                root_length = len(root_x_path)
                if (len(child_x_path) >= root_length
                        and stringutil.equals_ignore_case(child_x_path[0:root_length], root_x_path)
                        and (len(child_x_path) == root_length or child_x_path[root_length] == '/')):
                    sdt.xml_mapping.set_x_path(
                        child_x_path[:root_length] + "[" + new_data_index + "]" + child_x_path[root_length:])

                    # Recursively update SDT data bound content.
                    parentSdt.xml_mapping.update_content()

    @staticmethod
    def is_relative_x_path(xPath: str) -> bool:
        return xPath.startswith("//")

    @staticmethod
    def move_nested_repeating_section_if_needed(childRepeatingSection: StructuredDocumentTag, parentRepeatingSection: StructuredDocumentTag) -> None:
        if childRepeatingSection.xml_mapping.is_empty or parentRepeatingSection.xml_mapping.is_empty:
            return

        child_record_count = childRepeatingSection.xml_mapping.mapped_nodes_count
        child_repeating_item_count = SdtRepeatingSection.calc_child_repeating_section_items(childRepeatingSection)

        if child_record_count == 0 or child_repeating_item_count >= child_record_count:
            return

        parent_repeating_item_count = SdtRepeatingSection.calc_child_repeating_section_items(parentRepeatingSection)
        if parent_repeating_item_count == 1:
            # If childRepeatingItemCount > 1 here, MS Word exchanges parent and child repeating sections.
            # Postponed for now (WORDSNET-18023).
            return

        parentRepeatingSection.insert_before(childRepeatingSection, childRepeatingSection.parent_node)

    @staticmethod
    def replace_index(m: re.Match[str], newIndex: str) -> str:
        capture = m.group(0)
        index = m.start(1)
        count = m.end(1) - m.start(1)
        if index < 0 or count < 0 or index + count > len(capture):
            raise ArgumentOutOfRangeException("startIndex")
        capture = capture[:index] + capture[index + count:]
        if index > len(capture):
            raise ArgumentOutOfRangeException("startIndex")
        capture = capture[:index] + newIndex + capture[index:]
        return capture

    @property
    def section_title(self) -> str:
        return self.__section_title

    @section_title.setter
    def section_title(self, value: str) -> None:
        self.__section_title = value

    @property
    def type_(self) -> SdtType:
        return SdtType.RepeatingSection

    @staticmethod
    def update_nested_x_path(rs: StructuredDocumentTag, rsItem: StructuredDocumentTag, index: int) -> None:
        for child_tag in _node_list(rsItem.get_child_nodes(NodeType.StructuredDocumentTag, True)):
            if child_tag.xml_mapping.is_mapped:
                parent_path = rs.xml_mapping.x_path
                child_path = child_tag.xml_mapping.x_path

                if not SdtRepeatingSection.is_relative_x_path(child_path):
                    # Try to convert absolute XPath to relative.
                    if CultureInfo.invariant_culture.compare_info.is_prefix(child_path, parent_path, CompareOptions.None_):
                        child_path = child_path[len(parent_path):]
                        child_path = SdtRepeatingSection.__index_regex.sub("/", child_path, count=1)

                if SdtRepeatingSection.is_relative_x_path(child_path):
                    new_path = f"{parent_path}[{index + 1}]/{child_path.lstrip('/')}"

                    child_tag.xml_mapping.set_x_path(new_path)

    @overload
    @staticmethod
    def update_repeating_section(sdt: StructuredDocumentTag, /) -> bool: ...
    @overload
    @staticmethod
    def update_repeating_section(sdt: StructuredDocumentTag, context: SdtRepeatingSection.SdtRepeatingSectionContext, /) -> bool: ...
    @staticmethod
    def update_repeating_section(sdt: StructuredDocumentTag, context: SdtRepeatingSection.SdtRepeatingSectionContext = ..., /) -> bool:
        if context is ...:
            if sdt.xml_mapping.is_empty:
                return True

            if not sdt.xml_mapping.is_valid:
                return False

            SdtRepeatingSection.extract_repeating_section_items(sdt)

            context = SdtRepeatingSection.SdtRepeatingSectionContext(sdt.xml_mapping.x_path)
            if sdt.is_showing_placeholder_text and sdt.placeholder is None:
                sdt.is_showing_placeholder_text = False

            return SdtRepeatingSection.update_repeating_section(sdt, context)

        repeating_section = sdt.control_properties

        if context.updated_sections.contains(repeating_section):
            return True

        child_sdt_items = sdt.get_child_nodes(NodeType.StructuredDocumentTag, False)

        for child_sdt_item in _node_list(child_sdt_items):
            if child_sdt_item.is_repeating_section_item:
                SdtRepeatingSection.update_repeating_section_item(child_sdt_item, context)
            else:
                child_sdt_item.xml_mapping.update_content()

        # Set flag which indicates that this RepeatingSection is updated.
        # We need this to avoid updating the same RepeatingSection more then one time, in case of nested RepeatingSection.
        context.updated_sections.add(repeating_section)

        return True

    @staticmethod
    def update_repeating_section_item(sdt: StructuredDocumentTag, context: SdtRepeatingSection.SdtRepeatingSectionContext) -> None:
        # The repeatingSectionItem must be either Block-Level, Row-Level, or Cell-Level.
        level = sdt.level
        if level == MarkupLevel.Row or level == MarkupLevel.Block:
            SdtRepeatingSection.fill_with_data(sdt, context)
        elif level == MarkupLevel.Cell:
            # Cannot create such document in MS Word.
            pass
        else:
            raise InvalidOperationException("Unexpected SDT level.")

        context.current_data_item_index += 1