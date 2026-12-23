from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.nodes.manipulation.ifieldremoverfilter import IFieldRemoverFilter
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
    from aspose.words_foss.model.nodes.manipulation.nodejoinmode import NodeJoinMode
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.manipulation.noderemover import NodeRemover
else:
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    NodeEnumerator = _lazy_import(globals(), 'NodeEnumerator', 'aspose.words_foss.model.nodes.navigation.nodeenumerator', 'NodeEnumerator')
    NodeJoinMode = _lazy_import(globals(), 'NodeJoinMode', 'aspose.words_foss.model.nodes.manipulation.nodejoinmode', 'NodeJoinMode')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    NodeRemover = _lazy_import(globals(), 'NodeRemover', 'aspose.words_foss.model.nodes.manipulation.noderemover', 'NodeRemover')


class FieldRemover:

    class NodePair:
        def __init__(self, start: Node, end: Node) -> None:
            self.Start: Node = start
            self.End: Node = end

    def __init__(self) -> None:
        # It is called from static method only.
        self.__field_chars: list[FieldChar] = []
        self.__nodes_to_remove: list[Node] = []
        self.__node_ranges_to_remove: list[FieldRemover.NodePair] = []

    @property
    def is_inside_field(self) -> bool:
        return len(self.__field_chars) > 0

    def process_field_end(self, fieldEnd: FieldEnd) -> None:
        if self.is_inside_field:
            last_field_char = self.__field_chars.pop()
            if last_field_char.node_type == NodeType.FieldStart:
                # Field had no separator.
                if not self.is_inside_field:
                    self.__node_ranges_to_remove.append(FieldRemover.NodePair(last_field_char, fieldEnd))
        else:
            # A stranded field end, or maybe field separator is already met.
            self.__nodes_to_remove.append(fieldEnd)

    def process_field_separator(self, fieldSeparator: FieldSeparator) -> None:
        if self.is_inside_field:
            last_field_char = self.__field_chars.pop()
            if last_field_char.node_type == NodeType.FieldStart:
                if self.is_inside_field:
                    # Remember that separator for this level is already met.
                    self.__field_chars.append(fieldSeparator)
                elif fieldutil.is_field_result_invisible(last_field_char, fieldSeparator):
                    # Field with invisible result must be treated as it has no separator, its result to be ignored.
                    self.__field_chars.append(last_field_char)
                else:
                    self.__node_ranges_to_remove.append(FieldRemover.NodePair(last_field_char, fieldSeparator))
            else:
                # A stranded separator in a field result of an inner field, ignore, push back.
                self.__field_chars.append(last_field_char)
        else:
            # Remove a stranded separator.
            self.__nodes_to_remove.append(fieldSeparator)

    def process_field_start(self, fieldStart: FieldStart) -> None:
        self.__field_chars.append(fieldStart)

    def remove_field_nodes(self) -> None:
        for node in self.__nodes_to_remove:
            node.remove()

        # WORDSNET-16204 MS Word uses formating of next sibling paragraph.
        for pair in self.__node_ranges_to_remove:
            NodeRemover.remove(pair.Start, True, pair.End, True, NodeJoinMode.JoinToNextSibling)

    def remove_last_range_for_incomplete_field(self, leftBoundary: Node) -> None:
        if self.is_inside_field:
            # Get the bottom of the stack.
            outmost_field_start = self.__field_chars.pop()
            while len(self.__field_chars) > 0:
                outmost_field_start = self.__field_chars.pop()

            NodeRemover.remove(outmost_field_start, leftBoundary)

    @staticmethod
    def replace_fields_with_results(range: NodeRange, filter: IFieldRemoverFilter) -> NodeRange:
        if range is None:
            # Nothing to do.
            return None

        # Starting/ending range in the middle of the run causes range enumerator to clone the node.
        # For starting, it does not make any difference. A field cannot start before such node because it's the first node of the range.
        # For ending, the node may not be removed because range enumerator will split and clone such node.

        with NodeEnumerator(range) as range_enumerator:
            field_remover = FieldRemover()

            last_visited_node = None
            first_remaining_node = None
            last_remaining_node = None

            # Collect nodes to be removed.
            while range_enumerator.move_to_next_node():
                last_visited_node = range_enumerator.current_node

                node_type = last_visited_node.node_type
                if node_type == NodeType.FieldStart:
                    field_start = last_visited_node
                    if filter.need_replace_field_with_result(field_start):
                        field_remover.process_field_start(field_start)
                elif node_type == NodeType.FieldSeparator:
                    field_separator = last_visited_node
                    if filter.need_replace_field_with_result(field_separator):
                        field_remover.process_field_separator(field_separator)
                elif node_type == NodeType.FieldEnd:
                    field_end = last_visited_node
                    if filter.need_replace_field_with_result(field_end):
                        field_remover.process_field_end(field_end)
                else:
                    if not field_remover.is_inside_field:
                        # Remember the last node that was not removed.
                        last_remaining_node = last_visited_node
                        # Set the first node that was not removed.
                        if first_remaining_node is None:
                            first_remaining_node = last_visited_node

            # Remove nodes.
            field_remover.remove_field_nodes()
            field_remover.remove_last_range_for_incomplete_field(last_visited_node)

            if first_remaining_node is not None:
                return NodeRange(first_remaining_node, last_remaining_node)
            return None