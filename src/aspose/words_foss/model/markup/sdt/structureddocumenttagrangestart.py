from __future__ import annotations

from typing import Iterator, overload

from aspose.words_foss.model.markup.sdt.istructureddocumenttag import IStructuredDocumentTag
from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss.model.nodes.navigation.nodefinder import NodeFinder
from aspose.words_foss.model.nodes.nodematchers.nodematcher import NodeMatcher
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart_partial_part_1 import StructuredDocumentTagRangeStart_partial_part_1
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangeend import StructuredDocumentTagRangeEnd
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')


class StructuredDocumentTagRangeStart(StructuredDocumentTagRangeStart_partial_part_1, Node, IStructuredDocumentTag):

    @overload
    def __init__(self, doc: DocumentBase, type: SdtType, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, sdt: StructuredDocumentTag, /) -> None: ...
    def __init__(self, doc: DocumentBase, type: SdtType | StructuredDocumentTag, /) -> None:
        if isinstance(type, StructuredDocumentTag):
            sdt = type
        else:
            sdt = StructuredDocumentTag(doc, type, MarkupLevel.Block)
        Node.__init__(self, doc)
        self.internal_sdt = sdt

    def accept_pseudo_children(self, visitor: DocumentVisitor) -> bool:
        for node in self:
            # Skip the nested StructuredDocumentTag ranges to avoid double iteration of their children.
            if (node.node_type == NodeType.StructuredDocumentTagRangeStart) or (
                node.node_type == NodeType.StructuredDocumentTagRangeEnd
            ):
                continue

            if not node.accept(visitor):
                return False

        return True

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        listener_args = () if cloningListener is ... else (cloningListener,)
        lhs = Node.clone(self, isCloneChildren, *listener_args)
        lhs.internal_sdt = self.internal_sdt.clone(isCloneChildren, *listener_args)

        # AM. When document is cloned we should try to preserve original Ids.
        # Otherwise range link between range start/end will be lost.
        # I don't like this, maybe it's better to handle link translation in Document.Clone()? Postpone for a while.
        lhs.internal_sdt.set_id_explicitly(self.internal_sdt.id)

        return lhs

    def get_enumerator(self) -> Iterator[Node]:
        return StructuredDocumentTagRangeStart.StructuredDocumentTagRangeEnumerator(self)

    def __iter__(self):
        return iter(self.get_enumerator())

    @property
    def id(self) -> int:
        return self.internal_sdt.id

    @property
    def internal_sdt(self) -> StructuredDocumentTag:
        # Ensure that encapsulated node belongs to the same document as we can get another document
        # after some manipulation, for example, node cloned and appended to another document.
        # We need to consider making full implementation later instead of SDT encapsulation.
        if self.__internal_sdt is not None:
            self.__internal_sdt.set_document(self.document)

        return self.__internal_sdt

    @internal_sdt.setter
    def internal_sdt(self, value: StructuredDocumentTag) -> None:
        self.__internal_sdt = value

    @property
    def is_multi_section(self) -> bool:
        return True

    @property
    def level(self) -> MarkupLevel:
        return MarkupLevel.Block

    @property
    def node(self) -> Node:
        return self

    @property
    def node_type(self) -> NodeType:
        return NodeType.StructuredDocumentTagRangeStart

    @property
    def range_end(self) -> StructuredDocumentTagRangeEnd:
        if self.parent_node is None:
            return None

        # Resilience check. If the node is in the air, we take the last child of the parent.
        end_ref_node = self.parent_node.last_child if self.is_removed else self.document.last_child

        # Range end node must be located after range start node.
        # If there is no range start node return null;
        return StructuredDocumentTagRangeStart.RangeNodeFinder.find_range_end(
            NodeRange(self, False, end_ref_node, True), self.id
        )

    @property
    def sdt_type(self) -> SdtType:
        return self.internal_sdt.control_properties.type_

    class RangeNodeFinder(NodeFinder):
        def __init__(self, range: NodeRange, id: int) -> None:
            NodeFinder.__init__(self, range, NodeType.StructuredDocumentTagRangeEnd)
            self.__id: int = id

        @staticmethod
        def find_range_end(range: NodeRange, id: int) -> StructuredDocumentTagRangeEnd:
            nodes = StructuredDocumentTagRangeStart.RangeNodeFinder(range, id).find()

            # Do strict check: only ONE range end can be present.
            return nodes[0] if len(nodes) == 1 else None

        def on_node_finding(self) -> bool:
            return self.current_node.id == self.__id

    class StructuredDocumentTagRangeEnumerator:
        def __init__(self, start: StructuredDocumentTagRangeStart) -> None:
            self.__cur_node: Node | None = None
            self.__range_start: StructuredDocumentTagRangeStart = start
            self.__doc: DocumentBase = start.document

            self.reset()

        @property
        def current(self) -> Node | object:
            return self.__cur_node

        def __iter__(self):
            return self

        def __next__(self) -> Node:
            if self.move_next():
                return self.current
            raise StopIteration

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            if self.__range_start.range_end is None:
                return False

            if self.__cur_node is None:
                self.__cur_node = self.__range_start

            while True:
                self.__cur_node = self.__cur_node.next_pre_order(self.__doc)

                if self.__cur_node is None:
                    break

                if (
                    (self.__cur_node.node_type != NodeType.Body)
                    and (self.__cur_node.node_type != NodeType.Section)
                    and (self.__cur_node.parent_node.node_type == NodeType.Body)
                ):
                    break

            if self.__cur_node is self.__range_start.range_end:
                self.__cur_node = None

            return self.__cur_node is not None

        def reset(self) -> None:
            self.__cur_node = None

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()

    class StructuredDocumentTagRangeMatcher(NodeMatcher):
        def __init__(self, nodeType: NodeType, start: StructuredDocumentTagRangeStart, isDeep: bool) -> None:
            self.__opened_ranged_blocks: HashSetGeneric[int] = HashSetGeneric()
            self.__range_nodes: list[Node] = []
            self.__range_start: StructuredDocumentTagRangeStart = start
            self.__doc: DocumentBase = start.document
            self.__node_type: NodeType = nodeType
            self.__is_deep: bool = isDeep
            self.__initial_change_count: int = 0

            self.invalidate()

        def check_invalidate(self) -> None:
            if self.__initial_change_count != self.__doc.tree_change_count:
                self.invalidate()

        def close_ranged_block(self, rangedBlock: Node) -> None:
            self.__opened_ranged_blocks.remove(rangedBlock.id)

        def invalidate(self) -> None:
            self.__initial_change_count = self.__doc.tree_change_count

            self.__range_nodes.clear()
            self.__opened_ranged_blocks.clear()

            # Collect range nodes.
            range_end = self.__range_start.range_end
            cur_node = self.__range_start
            while True:
                cur_node = cur_node.next_pre_order(self.__doc)

                # Nothing to enumerate or reached end of range node.
                if cur_node is None or cur_node is range_end:
                    break

                # Do not enumerate Body or Section nodes.
                if cur_node.node_type == NodeType.Body or cur_node.node_type == NodeType.Section:
                    continue

                if not self.__is_deep and cur_node.parent_node.node_type != NodeType.Body:
                    continue

                if not self.range_node_list_locked:
                    self.__range_nodes.append(cur_node)

                if self.__is_deep:
                    continue

                # We count the nested ranged blocks here. Their content shall not be taken into account by the
                # matcher if the isDeep flag is false.
                if cur_node.node_type == NodeType.StructuredDocumentTagRangeStart:
                    self.open_ranged_block(cur_node)
                elif cur_node.node_type == NodeType.StructuredDocumentTagRangeEnd:
                    self.close_ranged_block(cur_node)

        def is_match(self, node: Node) -> bool:
            if self.__node_type != NodeType.Any and node.node_type != self.__node_type:
                return False

            self.check_invalidate()

            return node in self.__range_nodes

        @property
        def is_skip_markup_nodes(self) -> bool:
            return False

        def open_ranged_block(self, rangedBlock: Node) -> None:
            self.__opened_ranged_blocks.add(rangedBlock.id)

        @property
        def range_node_list_locked(self) -> bool:
            return self.__opened_ranged_blocks.count > 0


from inspect import getattr_static as _static

StructuredDocumentTagRangeStart.__init__ = _api.keywords(_static(StructuredDocumentTagRangeStart, '__init__'), False, [['doc', 'type'], ['doc', 'sdt']])
StructuredDocumentTagRangeStart.clone = _api.keywords(_static(StructuredDocumentTagRangeStart, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
