from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.markup.imarkupnode import IMarkupNode
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')


def _checked_index(index: int, count: int) -> int:
    # A C# list or array never counts an index from the end: a negative one is out of range.
    if index < 0 or index >= count:
        raise IndexError(
            "Index was out of range. Must be non-negative and less than the size of the collection. "
            f"(Parameter 'index', actual value was {index}.)"
        )
    return index


class InlineMarkupResolver:
    def __init__(self, markupStartsTable: dict[IMarkupNode, Node]) -> None:
        self.__top_level_inline: StructuredDocumentTag = None
        self.__block_level_parent: CompositeNode = None
        self.__inline_sequence: list[Node] = []
        self.__markup_starts_table: dict[IMarkupNode, Node] = markupStartsTable
        self.__paras_to_append: dict[Node, list[Node]] = {}
        self.__paras_to_append_parents: dict[Node, CompositeNode] = {}
        self.__inline_pending_table: dict[Node, list[Node]] = {}
        self.__block_level_parents: dict[Node, CompositeNode] = {}

    @property
    def top_level_inline(self) -> StructuredDocumentTag:
        return self.__top_level_inline

    def add_to_sequence(self, sdt: StructuredDocumentTag) -> None:
        if self.__top_level_inline is not None:
            return

        self.__top_level_inline = sdt
        self.__inline_sequence.append(self.__top_level_inline)

    def check_first_para_content(self, child: Node, seqIndex: int) -> bool:

        if not child.is_composite:
            return True

        if child.is_composite and (child.node_type != NodeType.StructuredDocumentTag):
            return False

        # It is can be inline SDT without block level nodes within child nodes.
        nodes = self.get_pending_inline_nodes(seqIndex)
        # Take the node for current root and check that child is not ancestor for it.
        # We have at least two nodes at this place in the collection (first paragraph and
        # one more table or paragraph).
        last = nodes[_checked_index(len(nodes) - 1, len(nodes))]
        return not last.is_ancestor_node(child)

    def check_first_paragraph_is_used(self, para: Paragraph) -> bool:
        sdts = para.get_child_nodes(NodeType.StructuredDocumentTag, False)

        for key in sdts:
            if key not in self.__inline_pending_table:
                continue

            used_nodes = self.__inline_pending_table[key]
            # Looks like it can be just first element in the sequence.
            if (len(used_nodes) > 0) and (used_nodes[0] is para):
                return True

        return False

    def check_resolve_root(self, seqIndex: int) -> Node:
        resolve_root = self.__inline_sequence[_checked_index(seqIndex, len(self.__inline_sequence))]
        # Existence of the value for specified key was checked on the stack above.
        pending_nodes = dictionaryextension.get_value_or_null(self.__inline_pending_table, resolve_root)
        inline_ancestor = dictionaryextension.get_value_or_null(self.__block_level_parents, resolve_root)

        empty_root = pending_nodes is None

        if empty_root:
            inline_ancestor.insert_before(resolve_root, inline_ancestor.last_child)

        return None if empty_root else resolve_root

    def detect_last_child(self, container: CompositeNode, seqIndex: int, nodeIndex: int) -> Node:
        last_block_child = None

        for i in range(seqIndex, len(self.__inline_sequence)):
            pending_nodes = self.get_pending_inline_nodes(i)

            for j in range(nodeIndex + 1, len(pending_nodes)):
                is_ancestor = pending_nodes[j].is_ancestor_node(container)
                last_block_child = pending_nodes[j] if is_ancestor else last_block_child

                if not is_ancestor:
                    break

            nodeIndex = -1

        return last_block_child

    def end_pending_inline(self, sdt: StructuredDocumentTag, node: Node, index: int) -> None:

        if (sdt is not None) and (sdt.level != MarkupLevel.Inline):
            return

        # Inline SDT (root) was extracted, current node have to be added to block level.
        # When "index" < 0, then "sdr" equals to null.
        if sdt is None:
            self.set_block_level_parent(node, node)
            self.__inline_sequence.append(node)
            return

        # Set value into reserved place.
        pending = self.__inline_pending_table[sdt]
        pending[_checked_index(index, len(pending))] = node
        # Get actual count of the pending elements.
        pending_after = self.get_pending_inline_count()

        # If node which was read contains another SDT wrapped into inline then
        # after reading this node a pending elements count will be increased.
        # Check that passed node contains only inline elements, so current collection with nodes
        # to extract is complete.
        if (index + 1) == pending_after:
            self.reset_inline_context()

    def flush_first_paragraph(self, destContainer: CompositeNode, seqIndex: int) -> None:

        pending_nodes = self.get_pending_inline_nodes(seqIndex)

        if len(pending_nodes) == 0:
            return

        src = pending_nodes[0] if isinstance(pending_nodes[0], Paragraph) else None
        if (src is None) or (
            src.parent_node is self.__inline_sequence[_checked_index(seqIndex, len(self.__inline_sequence))]
        ):
            return

        # Copy content to destination container.
        while (src.first_child is not None) and self.check_first_para_content(src.first_child, seqIndex):
            destContainer.append_child(src.first_child)

    def flush_paragraphs(self, node: Node) -> None:

        if node not in self.__paras_to_append:
            return

        nodes_to_append = self.__paras_to_append[node]

        for para in nodes_to_append:
            if para not in self.__paras_to_append_parents:
                continue

            inline_ancestor = self.__paras_to_append_parents[para]

            if (inline_ancestor is not None) and (para is not inline_ancestor.last_child):
                inline_ancestor.insert_before(para, inline_ancestor.last_child)

    @staticmethod
    def get_block_level_parent(curNode: Node) -> CompositeNode:
        parent = curNode.parent_node

        while parent is not None:
            if parent.can_insert(curNode) and (
                (parent.node_type != NodeType.StructuredDocumentTag)
                or (parent.level_i_markup_node != MarkupLevel.Inline)
            ):
                return parent

            parent = parent.parent_node

        return curNode.parent_node

    def get_pending_inline_count(self) -> int:
        if (self.__top_level_inline is None) or (self.__top_level_inline not in self.__inline_pending_table):
            return 0

        return len(self.__inline_pending_table[self.__top_level_inline])

    def get_pending_inline_nodes(self, seqIndex: int) -> list[Node]:
        root_node = self.__inline_sequence[_checked_index(seqIndex, len(self.__inline_sequence))]

        if root_node not in self.__inline_pending_table:
            return [root_node]

        return self.__inline_pending_table[root_node]

    def move_markup_start_to_node(self, newStartNode: Node, prevStartNode: Node) -> None:
        keys: list[IMarkupNode] = []

        # Retrieve all start positions for previous node and move it to a new position.
        for key in self.__markup_starts_table:
            if self.__markup_starts_table[key] is prevStartNode:
                keys.append(key)

        for key in keys:
            self.__markup_starts_table[key] = newStartNode

    def process_inline(self, sdt: StructuredDocumentTag) -> None:

        if sdt.level != MarkupLevel.Inline:
            return

        # When nothing to resolve SDT or passed markup node is not top level among
        # nested inline SDT, then skip the processing.
        if (len(self.__inline_sequence) == 0) or (self.__inline_sequence[0] is not sdt):
            if self.__top_level_inline is sdt:
                self.reset_inline_context()

            return

        for i in range(len(self.__inline_sequence)):
            resolve_root = self.__inline_sequence[i]
            pending_nodes = self.get_pending_inline_nodes(i)
            inline_ancestor = dictionaryextension.get_value_or_null(self.__block_level_parents, resolve_root)

            # It can be inline SDT without block level nodes, so is nothing to process.
            if inline_ancestor is None:
                break

            # WORDSNET-15210 Implement reading of block level nodes inside inline SDT.
            self.process_pending_nodes(pending_nodes, i)

        self.__paras_to_append.clear()
        self.__inline_sequence.clear()
        self.__block_level_parents.clear()
        self.__inline_pending_table.clear()
        self.__paras_to_append_parents.clear()
        # Reset top level inline SDT.
        self.reset_inline_context()

    def process_nested_inline_para(self, para: Paragraph, seqIndex: int, nodeIndex: int) -> None:

        # Existence of the value for specified key was checked on the stack above.
        resolve_root = self.check_resolve_root(seqIndex)

        # Node without pending nodes.
        if resolve_root is None:
            return

        inline_ancestor = dictionaryextension.get_value_or_null(self.__block_level_parents, resolve_root)
        is_para_moved = nodeIndex == len(self.__inline_pending_table[resolve_root]) - 1
        last_block_child = self.detect_last_child(para, seqIndex, nodeIndex)

        if (last_block_child is not None) and not is_para_moved:
            if last_block_child not in self.__paras_to_append:
                self.__paras_to_append[last_block_child] = []

            self.__paras_to_append[last_block_child].append(para)
            self.__paras_to_append_parents[para] = inline_ancestor

        # Copy content of the paragraph to inline SDT (mimic MSW).
        if (nodeIndex != 0) or (para.parent_node is resolve_root):
            while para.first_child is not None:
                para.parent_node.append_child(para.first_child)

        # Move paragraph to block level when current node is the last node for resolve.
        if is_para_moved:
            # Move child of the first paragraph to extracted node.
            self.flush_first_paragraph(para, seqIndex)
            # Move current inline SDT to the paragraph.
            para.remove()
            para.append_child(resolve_root)

            # Insert paragraph to block level.
            inline_ancestor.insert_before(para, inline_ancestor.last_child)
            self.move_markup_start_to_node(para, inline_ancestor.last_child)

    def process_nested_inline_table(self, tbl: Table, seqIndex: int) -> None:

        resolve_root = self.check_resolve_root(seqIndex)

        # Node without pending child nodes.
        if resolve_root is None:
            return

        # Currently table which was detected in inline SDT is in resolve.
        # Container for text of the first table paragraph have to be saved.
        text_holder = tbl.parent_node
        inline_ancestor = dictionaryextension.get_value_or_null(self.__block_level_parents, resolve_root)

        # MSW requires that cell has to contain a paragraph.
        # In general this code for resiliency purposes.
        tbl.first_row.first_cell.ensure_minimum()

        # Move block level structured document tag start position to the beginning of the table.
        first_tbl_para = tbl.first_row.first_cell.first_paragraph
        self.move_markup_start_to_node(first_tbl_para, inline_ancestor.last_child)

        # Copy cell content of the first paragraph to inline SDT (mimic MSW).
        while first_tbl_para.first_child is not None:
            text_holder.append_child(first_tbl_para.first_child)

        self.flush_first_paragraph(first_tbl_para, seqIndex)

        # Insert table to block level.
        inline_ancestor.insert_before(tbl, inline_ancestor.last_child)

        # Move current inline SDT to the table.
        first_tbl_para.append_child(resolve_root)

        # Content of the paragraph was moved to inline SDT, however it can be used
        # in another element sequences (as first paragraph).
        for i in range(seqIndex + 1, len(self.__inline_sequence)):
            pending_nodes = self.get_pending_inline_nodes(i)

            if (len(pending_nodes) > 0) and (pending_nodes[0] is first_tbl_para):
                root_before = self.__inline_sequence[i]

                self.__inline_sequence[i] = resolve_root
                self.__inline_pending_table[resolve_root] = pending_nodes
                node = dictionaryextension.get_value_or_null(self.__block_level_parents, root_before)
                self.__block_level_parents[resolve_root] = node

                break

    def process_pending_nodes(self, pendingNodes: list[Node], seqIndex: int) -> None:
        for j in range(len(pendingNodes)):
            curNode = pendingNodes[j]
            node_type = curNode.node_type

            if node_type == NodeType.Table:
                self.process_nested_inline_table(curNode, seqIndex)
            elif node_type == NodeType.Paragraph:
                self.process_nested_inline_para(curNode, seqIndex, j)

            # Flush paragraphs which have to be moved.
            self.flush_paragraphs(curNode)

    def reset_inline_context(self) -> None:
        self.__top_level_inline = None
        self.__block_level_parent = None

    def set_block_level_parent(self, key: Node, curNode: Node) -> None:
        # Re-calculate block level parent when it have to be changed. For example,
        # it can happened when table occurred in inline level.
        if self.__block_level_parent is None:
            self.__block_level_parent = self.get_block_level_parent(curNode)

        # Save block level parent for specified node.
        self.__block_level_parents[key] = self.__block_level_parent

    def start_pending_inline(self, sdt: StructuredDocumentTag, nodeType: NodeType) -> int:
        empty_index = -1

        if sdt.level != MarkupLevel.Inline:
            return empty_index

        pending_nodes = None

        # MSW builds path from top level inline SDT and goes deeper while is not occurred
        # last or valid inline nested node. So, collect nodes which is invalid and have to
        # be resolved on this path.
        if self.__top_level_inline is not None:
            # Create appropriate collection for nodes to resolve if it is not exist.
            if self.__top_level_inline not in self.__inline_pending_table:
                # This is first element inside SDT, so append parent paragraph for resolve.
                pending_nodes = []
                para = sdt.get_ancestor(NodeType.Paragraph)

                # When parent paragraph already exist among nodes for resolve then skip it.
                if not self.check_first_paragraph_is_used(para):
                    pending_nodes.append(para)

                # Set actual parent.
                self.set_block_level_parent(self.__top_level_inline, para)
                # Set collection with nodes for resolve.
                self.__inline_pending_table[self.__top_level_inline] = pending_nodes

            # Reserve place for element which will be read.
            pending_nodes = self.__inline_pending_table[self.__top_level_inline]
            pending_nodes.append(None)

        # Reset to process cell level correctly.
        if nodeType == NodeType.Table:
            self.reset_inline_context()

        return (len(pending_nodes) - 1) if pending_nodes is not None else empty_index