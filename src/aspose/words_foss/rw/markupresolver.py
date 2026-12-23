from __future__ import annotations

from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections import stackextension
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.markup.imarkupnode import IMarkupNode
    from aspose.words_foss.rw.inlinemarkupresolver import InlineMarkupResolver
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.settings.mswordversion import MsWordVersion
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.sections.story import Story
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangeend import StructuredDocumentTagRangeEnd
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    CompositeNode = _lazy_import(globals(), 'CompositeNode', 'aspose.words_foss.model.nodes.compositenode', 'CompositeNode')
    InlineMarkupResolver = _lazy_import(globals(), 'InlineMarkupResolver', 'aspose.words_foss.rw.inlinemarkupresolver', 'InlineMarkupResolver')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    MsWordVersion = _lazy_import(globals(), 'MsWordVersion', 'aspose.words_foss.model.settings.mswordversion', 'MsWordVersion')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    Story = _lazy_import(globals(), 'Story', 'aspose.words_foss.model.sections.story', 'Story')
    StructuredDocumentTagRangeEnd = _lazy_import(globals(), 'StructuredDocumentTagRangeEnd', 'aspose.words_foss.model.markup.sdt.structureddocumenttagrangeend', 'StructuredDocumentTagRangeEnd')
    StructuredDocumentTagRangeStart = _lazy_import(globals(), 'StructuredDocumentTagRangeStart', 'aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart', 'StructuredDocumentTagRangeStart')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class MarkupResolver:

    def __init__(self, loadOptions: LoadOptions, warningSource: WarningSource) -> None:
        self.__markup_start_stack: list[IMarkupNode] = []
        self.__markup_ready_stack: list[IMarkupNode] = []
        self.__markup_starts_table: dict[IMarkupNode, Node] = {}
        self.__markup_ends_table: dict[IMarkupNode, Node] = {}
        self.__pending_starts: list[IMarkupNode] = []
        self.__empty_sdt_list: list[IMarkupNode] = []
        self.__load_options: LoadOptions = loadOptions
        self.__warning_source: WarningSource = warningSource
        self.__inline_resolver: InlineMarkupResolver = InlineMarkupResolver(self.__markup_starts_table)

    @staticmethod
    def add_resiliency_paragraph(firstNode: Node) -> Paragraph:
        para = Paragraph(firstNode.document)

        # If next sibling is table, markup is moved into first table cell.
        # It seems Word does not flush before tables.
        table = firstNode.next_non_annotation_sibling
        if not isinstance(table, Table):
            table = None

        if table is not None and table.first_row is not None and table.first_row.first_cell is not None:
            table.first_row.first_cell.insert_after(para, None)
        elif firstNode.node_type == NodeType.Cell:
            firstNode.paragraphs.add(para)
        elif isinstance(firstNode, Story):
            # WORDSNET-27397 Insert empty paragraph as first child of header/footer.
            firstNode.insert_after(para, None)
        else:
            firstNode.insert_next(para)

        return para

    @staticmethod
    def can_insert_range(parentNode: CompositeNode, range: list[Node]) -> bool:
        for node in range:
            if not parentNode.can_insert(node):
                return False

        return True

    @staticmethod
    def common_parent_range(node1: Node, node2: Node) -> list[Node]:
        node_depth1 = nodeutil.get_depth(node1)
        node_depth2 = nodeutil.get_depth(node2)

        node_depth = min(node_depth1, node_depth2)

        # Sync node levels
        node1 = nodeutil.get_nth_parent(node1, node_depth1 - node_depth)
        node2 = nodeutil.get_nth_parent(node2, node_depth2 - node_depth)

        # Node levels are the same so we can climb while common parent for nodes not found.
        while node1 is not None and node2 is not None and node1.parent_node is not node2.parent_node:
            node1 = node1.parent_node
            node2 = node2.parent_node

        if node1 is not None and node2 is not None:
            # Found not null nodes with common parent, build range
            range_: list[Node] = []

            # andrnosk: WORDSNET-5422 Check if node is not null.
            while node1 is not None and node1 is not node2:
                range_.append(node1)
                node1 = node1.next_sibling

            range_.append(node2)
            return range_

        return None

    @property
    def end_node_of_last_markup(self) -> Node:
        if len(self.__markup_ready_stack) == 0:
            return None

        last_markup = self.__markup_ready_stack[-1]
        return self.__markup_ends_table[last_markup]

    def flush_pending_starts(self, node: Node) -> None:
        for markup in self.__pending_starts:
            self.process_start(markup, node)

        self.__pending_starts.clear()

    @staticmethod
    def get_actual_range_end_node(node: Node) -> Node:
        current_node = node
        while current_node.parent_node is not None:
            if current_node.parent_node.node_type == NodeType.Body:
                return current_node

            current_node = current_node.parent_node

        return node

    def get_read_markup_range(self, markupNode: IMarkupNode) -> list[Node]:
        node1 = dictionaryextension.get_value_or_null(self.__markup_starts_table, markupNode)
        node2 = dictionaryextension.get_value_or_null(self.__markup_ends_table, markupNode)

        return self.common_parent_range(node1, node2)

    def handle_empty_content(self, sdt: StructuredDocumentTag, firstNode: Node) -> bool:
        is_mapped = sdt.xml_mapping.is_mapped

        if self.__load_options.msw_version <= MsWordVersion.Word2013:
            para = firstNode.next_pre_order_of_type(firstNode.document, NodeType.Paragraph)

            # Logic is different depending on SDT is mapped. See Test23828_1 for example.
            if para is not None and is_mapped:
                # Very strange behavior in Word 2013. Probably this is a bug fixed in latest MS Word versions.
                # Move SDT as inline into following appropriate paragraph.
                sdt.set_level(MarkupLevel.Inline)

                para.insert_after(sdt, None)
                return True

            # Unable to find following appropriate paragraph.
            if para is None:
                # Word inserts extra paragraph and uses it as SDT content.
                para = Paragraph(firstNode.document)
                firstNode.insert_next(para)

            # Resolve SDT content with following appropriate (maybe newly created) paragraph.
            self.__markup_starts_table[sdt] = para
            self.__markup_ends_table[sdt] = para
        else:
            # MS Word 2019 logic is much simpler.
            node = None
            if not is_mapped:
                candidate = firstNode.next_non_annotation_sibling
                node = candidate if isinstance(candidate, Paragraph) else None

            # WORDSNET-26378 MS Word moves the SDT with empty sdtContent located at the row level inside the
            # first cell encountered. This cell's Paragraph becomes the SDT content. If there is no paragraph
            # inside the cell, then a new empty paragraph is created.
            if sdt.level == MarkupLevel.Row and firstNode.node_type == NodeType.Table:
                table = firstNode
                if table.first_row is not None and table.first_row.first_cell is not None:
                    cell = table.first_row.first_cell
                    if cell.first_paragraph is None:
                        node = Paragraph(firstNode.document)
                        cell.paragraphs.add(node)

                    node = cell.first_paragraph
                else:
                    sibling = table.next_non_annotation_sibling
                    if isinstance(sibling, CompositeNode):
                        node = sibling
                    else:
                        node = Paragraph(firstNode.document)
                        table.insert_next(node)

                # The SDT becomes Block level after these updates.
                sdt.set_level(MarkupLevel.Block)

            if node is None:
                node = self.add_resiliency_paragraph(firstNode)

            # Resolve SDT content with newly created paragraph.
            self.__markup_starts_table[sdt] = node
            self.__markup_ends_table[sdt] = node

        return False

    def has_mapped_data_repeating_sdt(self, tag: StructuredDocumentTag, repeatingSection: StructuredDocumentTag) -> bool:
        if not tag.xml_mapping.is_empty:
            return True

        if tag.sdt_type != SdtType.RepeatingSectionItem or repeatingSection is None:
            return False

        # Here we check that the current RepeatingSectionItem is a potential
        # child sdt for the previous RepeatingSection.
        return (self.__markup_starts_table[tag] is self.__markup_starts_table[repeatingSection]
                and self.__markup_ends_table[tag] is self.__markup_ends_table[repeatingSection]
                and not repeatingSection.xml_mapping.is_empty)

    @property
    def inline_resolver(self) -> InlineMarkupResolver:
        return self.__inline_resolver

    @staticmethod
    def insert_as_parent(markup: CompositeNode, range: list[Node]) -> None:
        first_in_range = range[0]

        # Insert custom XML node before first node in range.
        first_in_range.insert_previous(markup)

        # Move all nodes from range to custom XML.
        for n in range:
            markup.append_child(n)

    @staticmethod
    def insert_as_ranged_sdt(cxm: IMarkupNode, firstNode: Node, lastNode: Node) -> None:
        doc = firstNode.document

        sdt: StructuredDocumentTag = cxm
        sdt.update_id()
        sdt_id = sdt.id

        range_start = StructuredDocumentTagRangeStart(doc, sdt)

        range_end = StructuredDocumentTagRangeEnd(doc, sdt_id)

        firstNode.insert_previous(range_start)
        lastNode.insert_next(range_end)

    @property
    def is_in_starting_markup(self) -> bool:
        return len(self.__pending_starts) > 0

    @property
    def last_markup(self) -> IMarkupNode:
        return stackextension.top(self.__markup_ready_stack)

    def pending_start(self, sdt: StructuredDocumentTag) -> None:
        if sdt.level == MarkupLevel.Inline:
            self.__inline_resolver.add_to_sequence(sdt)
        else:
            self.__pending_starts.append(sdt)

    def process_end(self, sdt: StructuredDocumentTag, node: Node) -> None:
        if sdt.level == MarkupLevel.Inline:
            self.__inline_resolver.process_inline(sdt)
        else:
            if len(self.__pending_starts) > 0:
                for markup in self.__pending_starts:
                    self.__empty_sdt_list.append(markup)

                # This means that mark does not contain any paragraph inside. Flush all pending starts.
                self.flush_pending_starts(node)

            # Pop custom XML node from markup start stack.
            custom_xml = self.__markup_start_stack.pop()

            if custom_xml.level_i_markup_node != MarkupLevel.Inline:
                # Push not inline nodes to "ready" stack to resolve it later.
                self.__markup_ready_stack.append(custom_xml)
                self.__markup_ends_table[custom_xml] = node

    def process_start(self, markup: IMarkupNode, node: Node) -> None:
        self.__markup_start_stack.append(markup)

        if markup.level_i_markup_node != MarkupLevel.Inline:
            self.__markup_starts_table[markup] = node

    def resolve(self) -> None:
        prev_repeating_section = None

        while len(self.__markup_ready_stack) > 0:
            cxm = self.__markup_ready_stack.pop()

            first_node = self.__markup_starts_table[cxm]
            last_node = self.__markup_ends_table[cxm]

            # WORDSNET-23544 Special case for empty content block SDT. Word inserts it in very peculiar way.
            if first_node is not None and first_node is last_node and cxm in self.__empty_sdt_list:
                if self.handle_empty_content(cxm, first_node):
                    continue

            # Build common parent range from markup start and end.
            range_ = self.get_read_markup_range(cxm)

            if range_ is None:
                # Cannot find a place to insert markup.
                self.warn(warningstrings.UnableToGetParent)
                continue

            # WORDSNET-25872 Adjust repeating section/item markup level.
            sdt: StructuredDocumentTag = cxm

            if sdt.sdt_type == SdtType.RepeatingSection:
                prev_repeating_section = sdt

            if (sdt.level == MarkupLevel.Cell
                    and self.has_mapped_data_repeating_sdt(sdt, prev_repeating_section)
                    and (sdt.sdt_type == SdtType.RepeatingSection
                         or sdt.sdt_type == SdtType.RepeatingSectionItem)):
                sdt.set_level(MarkupLevel.Block)

            range_parent = range_[0].parent_node

            if ((range_parent.node_type == NodeType.Table and cxm.level_i_markup_node == MarkupLevel.Block)
                    or (range_parent.node_type == NodeType.Row and cxm.level_i_markup_node == MarkupLevel.Row)
                    or (range_parent.node_type == NodeType.Cell and cxm.level_i_markup_node == MarkupLevel.Cell)):
                # Additional processing for tables - Custom XML will be applied for parent node.
                range_.clear()
                range_.append(range_parent)
                range_parent = range_parent.parent_node
            elif range_parent.node_type == NodeType.Cell and cxm.level_i_markup_node == MarkupLevel.Row:
                # Special case for row level markup with single cell in row.
                # Custom XML will be applied for parent row.
                parent_cell = range_parent

                range_.clear()
                range_.append(parent_cell.parent_row)
                range_parent = parent_cell.parent_table
            elif range_parent.node_type == NodeType.Row and cxm.level_i_markup_node == MarkupLevel.Block:
                # Special case for block level markup with single row in table.
                # Custom XML will be applied for parent table.
                parent_row = range_parent

                range_.clear()
                range_.append(parent_row.parent_table)
                range_parent = parent_row.parent_table.parent_node

            if range_parent.can_insert(cxm) and self.can_insert_range(cxm, range_):
                # Custom XML is supported by Model at this level.
                self.insert_as_parent(cxm, range_)
            else:
                # WORDSNET-22616 Update markup end if needed.
                last_node = self.get_actual_range_end_node(last_node)

                # Try to insert structured document tag as ranged SDT.
                if StructuredDocumentTag.is_range_valid(first_node, last_node):
                    self.insert_as_ranged_sdt(cxm, first_node, last_node)
                else:
                    self.warn(warningstrings.UnacceptableMarkup)

    def warn(self, description: str) -> None:
        if self.__load_options.warning_callback is not None:
            self.__load_options.warning_callback.warning(
                WarningInfo(WarningType.DataLoss, self.__warning_source, description))