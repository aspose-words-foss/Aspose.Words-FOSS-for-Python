from __future__ import annotations

from typing import overload

from aspose.words_foss.model.text import controlchar
from aspose.words_foss.model.nodes.indexing.nodeindexer import NodeIndexer
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.findreplace.findreplaceoptions import FindReplaceOptions
    from aspose.words_foss.model.nodes.indexing.indexeraction import IndexerAction
    from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    IndexerAction = _lazy_import(globals(), 'IndexerAction', 'aspose.words_foss.model.nodes.indexing.indexeraction', 'IndexerAction')
    ITrackableNode = _lazy_import(globals(), 'ITrackableNode', 'aspose.words_foss.model.revisions.itrackablenode', 'ITrackableNode')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')


def _index_of_any(text: str, chars: list[str], start: int) -> int:
    # String.IndexOfAny(char[], int): first index at or after start holding one of chars, else -1.
    for i in range(start, len(text)):
        if text[i] in chars:
            return i
    return -1


class FindReplaceIndexer(NodeIndexer):
    ParagraphBreakChar: str = "\ue00d"
    __paragraph_break: str = ParagraphBreakChar
    SectionBreakChar: str = "\ue00f"
    __section_break: str = SectionBreakChar
    CellBreakChar: str = "\ue010"
    __cell_break: str = CellBreakChar
    ShapeChar: str = "\ue019"
    __shape: str = ShapeChar
    __special_chars: list[str] = [
        ParagraphBreakChar,
        SectionBreakChar,
        CellBreakChar,
        controlchar.LineBreakChar,
        controlchar.PageBreakChar,
    ]

    @overload
    def __init__(self, rootNode: Node, options: FindReplaceOptions, /) -> None: ...
    @overload
    def __init__(self, nodeRange: NodeRange, rootNode: Node, options: FindReplaceOptions, /) -> None: ...
    def __init__(self, rootNode: Node | NodeRange, options: FindReplaceOptions | Node, options_3: FindReplaceOptions = ..., /) -> None:
        if options_3 is ...:
            # base(rootNode)
            NodeIndexer.__init__(self, rootNode)
            chosen = options
        else:
            # base(nodeRange, rootNode)
            NodeIndexer.__init__(self, rootNode, options)
            chosen = options_3
        # Field initializers run after the base constructor, before the body.
        self.__pending_list: list[Node] = []
        self.__field_nodes: list[Node] = []
        self.__special_positions: IntList = IntList()
        self.__options: FindReplaceOptions = chosen
        self.update()

    @overload
    def add(self, position: int, node: Node, text: str, /) -> None: ...
    @overload
    def add(self, key: int, value: Node, /) -> None: ...
    def add(self, position: int, node: Node, text: str = ..., /) -> None:
        if text is ...:
            # The inherited NodeIndexer.Add(int key, Node value) overload.
            NodeIndexer.add(self, position, node)
            return
        NodeIndexer.add(self, position, node, text)
        # WORDSNET-22814 We now also collect positions of LineBreak and PageBreak characters.
        special_index = _index_of_any(text, FindReplaceIndexer.__special_chars, 0)
        while special_index != -1:
            self.special_positions.add(special_index + position)
            special_index = _index_of_any(text, FindReplaceIndexer.__special_chars, special_index + 1)

    def get_end_text(self, node: CompositeNode) -> str:
        node_type = node.node_type
        if node_type == NodeType.Paragraph:
            para = node
            if para.is_end_of_section:
                # Make section break for sections and eof for the last section.
                if para.parent_section.is_last_child:
                    return self.__paragraph_break
                return self.__section_break
            if para.is_end_of_cell:
                return self.__cell_break
            return self.__paragraph_break

        if node_type in (NodeType.Shape, NodeType.GroupShape):
            return self.__shape

        return node.get_end_text()

    def get_text(self, node: Node) -> str:
        node_type = node.node_type
        if node_type in (NodeType.Shape, NodeType.GroupShape):
            return self.__shape
        return NodeIndexer.get_text(self, node)

    @property
    def is_in_field(self) -> bool:
        return len(self.__field_nodes) > 0

    @property
    def is_in_field_code(self) -> bool:
        return self.is_in_field and self.__field_nodes[-1].node_type == NodeType.FieldStart

    @staticmethod
    def is_supported_sdt_level(level: MarkupLevel) -> bool:
        return level == MarkupLevel.Inline or level == MarkupLevel.Block

    def on_node(self, node: Node) -> IndexerAction:
        # WORDSNET-18986 Removed SmartTag from ignore.
        node_type = node.node_type
        if node_type in (NodeType.Table, NodeType.Row):
            return IndexerAction.Skip

        if node_type == NodeType.OfficeMath:
            # WORDSNET-28249 Added option to consider text in OfficeMath.
            if self.__options is None or self.__options.ignore_office_math:
                return IndexerAction.Ignore
            return IndexerAction.None_

        if node_type in (NodeType.SpecialChar, NodeType.FormField):
            return IndexerAction.Ignore

        if node_type in (NodeType.Comment, NodeType.HeaderFooter):
            if node is not self.root_node:
                self.pending_list.append(node)
                return IndexerAction.Ignore
        elif node_type in (NodeType.FieldStart, NodeType.FieldSeparator):
            self.__field_nodes.append(node)
            return IndexerAction.Ignore
        elif node_type == NodeType.FieldEnd:
            # WORDSNET-23658 A paragraph may hold only a FieldEnd whose FieldStart lies in another paragraph.
            if self.is_in_field:
                field_node = self.__field_nodes.pop()
                if len(self.__field_nodes) > 0 and field_node.node_type == NodeType.FieldSeparator:
                    self.__field_nodes.pop()
            return IndexerAction.Ignore
        elif node_type == NodeType.Shape:
            # In the legacy Find/Replace behavior, text boxes are processed in the context of the document content.
            if node is not self.root_node and not (self.__options.use_legacy_order and node.has_textbox):
                self.pending_list.append(node)
                # WORDSNET-24701 Do not ignore shapes to mimic Word behavior.
                # WORDSNET-25115 Introduced an option to control over the behavior.
                return IndexerAction.Ignore if self.__options.ignore_shapes else IndexerAction.Collapse
        elif node_type == NodeType.StructuredDocumentTag:
            if not self.is_supported_sdt_level(node.level):
                return IndexerAction.Skip
            # WORDSNET-24241 Added new option to control the behavior.
            if (not self.__options.ignore_structured_document_tags) and node is not self.root_node:
                self.pending_list.append(node)
                return IndexerAction.Ignore
        elif node_type == NodeType.Footnote:
            if self.__options.ignore_footnotes:
                return IndexerAction.Ignore
            return IndexerAction.None_

        # WORDSNET-20184 Check options after all node types are processed.
        return self.verify_options(node)

    @property
    def pending_list(self) -> list[Node]:
        return self.__pending_list

    @property
    def special_positions(self) -> IntList:
        return self.__special_positions

    def verify_options(self, node: Node) -> IndexerAction:
        if self.__options is not None:
            # WORDSNET-19912 New option IgnoreFields is introduced.
            # WORDSNET-22955 Changed action from 'Ignore' to 'Skip' to allow indexer find 'FieldEnd' correctly.
            if self.__options.ignore_fields and self.is_in_field:
                return IndexerAction.Skip

            # WORDSNET-22686 New option IgnoreFieldCodes is introduced.
            if self.__options.ignore_field_codes and self.is_in_field_code:
                return IndexerAction.Skip

            # WORDSNET-19912 New option IgnoreDeleted is introduced.
            # WORDSNET-22632 Lets do 'Skip' instead of 'Ignore' for this option.
            if (
                self.__options.ignore_deleted
                and isinstance(node, ITrackableNode)
                and node.delete_revision is not None
            ):
                return IndexerAction.Skip

            # WORDSNET-19912 New option IgnoreInserted is introduced.
            # WORDSNET-22632 Lets do 'Skip' instead of 'Ignore' for this option.
            if (
                self.__options.ignore_inserted
                and isinstance(node, ITrackableNode)
                and node.insert_revision is not None
            ):
                return IndexerAction.Skip

        return IndexerAction.None_