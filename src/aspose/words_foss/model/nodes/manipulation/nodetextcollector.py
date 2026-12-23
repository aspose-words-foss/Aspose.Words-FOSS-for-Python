from __future__ import annotations

from typing import overload

from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.footnotes.footnote import Footnote
from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.nodes.navigation.documentpositionmovement import DocumentPositionMovement
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldutil import is_dead
    from aspose.words_foss.model.fields.fieldutil import is_field_result_invisible
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.manipulation.nodetextcollectoroptions import NodeTextCollectorOptions
    from aspose.words_foss.model.nodes.nodeutil import is_cross_structure_annotation
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    DocumentPositionMovement = _lazy_import(globals(), 'DocumentPositionMovement', 'aspose.words_foss.model.nodes.navigation.documentpositionmovement', 'DocumentPositionMovement')
    FieldChar = _lazy_import(globals(), 'FieldChar', 'aspose.words_foss.model.fields.nodes.fieldchar', 'FieldChar')
    is_dead = _lazy_import(globals(), 'is_dead', 'aspose.words_foss.model.fields.fieldutil', 'is_dead')
    is_field_result_invisible = _lazy_import(globals(), 'is_field_result_invisible', 'aspose.words_foss.model.fields.fieldutil', 'is_field_result_invisible')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    NodeTextCollectorOptions = _lazy_import(globals(), 'NodeTextCollectorOptions', 'aspose.words_foss.model.nodes.manipulation.nodetextcollectoroptions', 'NodeTextCollectorOptions')
    is_cross_structure_annotation = _lazy_import(globals(), 'is_cross_structure_annotation', 'aspose.words_foss.model.nodes.nodeutil', 'is_cross_structure_annotation')


class NodeTextCollector(NodeEnumerator):
    def __init__(self, range: NodeRange, options: NodeTextCollectorOptions) -> None:
        super().__init__(range)
        self.__options: NodeTextCollectorOptions = options
        self.__builder: StringBuilder = StringBuilder()
        self.__lock_count: int = 0

    @overload
    @staticmethod
    def get_text(range: NodeRange, /) -> str: ...
    @overload
    @staticmethod
    def get_text(range: NodeRange, isFieldResultMode: bool, /) -> str: ...
    @overload
    @staticmethod
    def get_text(start: Node, end: Node, /) -> str: ...
    @overload
    @staticmethod
    def get_text(start: Node, isIncludeStart: bool, end: Node, isIncludeEnd: bool, /) -> str: ...
    @overload
    @staticmethod
    def get_text(start: Node, isIncludeStart: bool, end: Node, isIncludeEnd: bool, isFieldResultMode: bool, /) -> str: ...
    @overload
    @staticmethod
    def get_text(start: Node, isIncludeStart: bool, end: Node, isIncludeEnd: bool, options: NodeTextCollectorOptions, /) -> str: ...
    @overload
    @staticmethod
    def get_text(range: NodeRange, options: NodeTextCollectorOptions, /) -> str: ...
    @overload
    @staticmethod
    def get_text(self) -> str: ...
    def get_text(range: NodeRange | Node = ..., isFieldResultMode: bool | Node | NodeTextCollectorOptions = ..., end: Node = ..., isIncludeEnd: bool = ..., options: bool | NodeTextCollectorOptions = ..., /) -> str:
        # The instance overload: self arrives as the first argument.
        if isinstance(range, NodeTextCollector):
            return range.__collect_text()
        if end is ...:
            if isinstance(isFieldResultMode, Node):
                # GetText(start, end) is GetText(start, true, end, true).
                return NodeTextCollector.get_text(range, True, isFieldResultMode, True)
            node_range = range
            if isinstance(isFieldResultMode, NodeTextCollectorOptions):
                node_options = isFieldResultMode
            else:
                node_options = NodeTextCollectorOptions()
                if isFieldResultMode is not ...:
                    node_options.is_field_result_mode = isFieldResultMode
        else:
            node_range = NodeRange(range, isFieldResultMode, end, isIncludeEnd)
            if isinstance(options, NodeTextCollectorOptions):
                node_options = options
            else:
                node_options = NodeTextCollectorOptions()
                if options is not ...:
                    node_options.is_field_result_mode = options
        with NodeTextCollector(node_range, node_options) as collector:
            return collector.get_text()

    def __collect_text(self) -> str:
        while self.move_to_next_node(not self.skip_current_node()):
            self.process_possible_field_char()

            if self.skip_current_node():
                continue

            if not self.is_locked:
                if self.current_node.is_composite:
                    node = self.current_node
                    if not node.has_child_nodes and not self.is_skipped_story_end(node):
                        self.__builder.append(node.get_end_text())
                else:
                    if self.need_append_current_node_text():
                        self.__builder.append(self.current_node.get_text())

        return self.__builder.to_string()

    @property
    def is_hidden_field(self) -> bool:
        field_char = self.current_node
        if not isinstance(field_char, FieldChar):
            return False

        return is_dead(field_char.field_type)

    @property
    def is_locked(self) -> bool:
        if self.__lock_count > 0:
            return True

        node_type = self.current_node.node_type
        if node_type in (NodeType.FieldStart, NodeType.FieldSeparator, NodeType.FieldEnd):
            # When in field result mode, do not include field control characters.
            return self.__options.is_field_result_mode or self.is_hidden_field
        return False

    def is_skipped_story_end(self, node: Node) -> bool:
        end_node = self.range.end.node
        if (node.node_type != NodeType.Paragraph
                or not is_cross_structure_annotation(end_node)
                or end_node.previous_non_markup_composite_limited is not node):
            return False

        paragraph = node
        return (paragraph.is_end_of_cell or paragraph.is_end_of_textbox
                or paragraph.is_end_of_note_separator or paragraph.is_end_of_footnote
                or paragraph.is_end_of_comment or paragraph.is_end_of_section
                or paragraph.is_end_of_header_footer)

    def need_append_current_node_text(self) -> bool:
        inline_node = self.current_node
        if not isinstance(inline_node, Inline):
            return True

        if inline_node.font.hidden and not self.__options.allow_hidden_text:
            return False

        if inline_node.is_delete_revision and not self.__options.allow_deleted_text:
            return False

        if inline_node.is_insert_revision and not self.__options.allow_inserted_text:
            return False

        return True

    def on_moved(self, movement: DocumentPositionMovement) -> None:
        if movement == DocumentPositionMovement.Above and not self.is_skipped_story_end(self.current_node):
            self.__builder.append(self.current_node.get_end_text())

    def process_field_code_end(self) -> None:
        if self.__lock_count > 0:
            # Do not unlock if nothing is locked.
            self.__lock_count -= 1
        else:
            # A bookmark range may start inside a field code, so the field code's text is not collected.
            self.__builder.length = 0

    def process_field_code_start(self) -> None:
        self.__lock_count += 1

    def process_possible_field_char(self) -> None:
        if not self.__options.is_field_result_mode and not self.is_hidden_field:
            return

        node_type = self.current_node.node_type
        if node_type == NodeType.FieldStart:
            self.process_field_code_start()
        elif node_type == NodeType.FieldSeparator:
            # WORDSNET-8937 Do not unlock an invisible field result.
            if not is_field_result_invisible(self.current_node):
                self.process_field_code_end()
        elif node_type == NodeType.FieldEnd:
            # If the field has separator, the output was already unlocked.
            # WORDSNET-8937 Unlock an invisible field result here.
            field_end = self.current_node
            if not field_end.has_separator or is_field_result_invisible(field_end):
                self.process_field_code_end()

    def skip_current_node(self) -> bool:
        if isinstance(self.current_node, Comment):
            return self.__options.skip_comment_text
        if isinstance(self.current_node, Footnote):
            return self.__options.skip_footnote_text

        return False