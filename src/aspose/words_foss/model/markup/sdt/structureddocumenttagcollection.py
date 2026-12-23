from __future__ import annotations

from typing import Iterator, overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodematchers.nodematcher import NodeMatcher
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.nodes.emptynodecollection import create_empty
    from aspose.words_foss.model.markup.sdt.istructureddocumenttag import IStructuredDocumentTag
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
    from aspose.words_foss.model.nodes.navigation.nodefinder import NodeFinder
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    create_empty = _lazy_import(globals(), 'create_empty', 'aspose.words_foss.model.nodes.emptynodecollection', 'create_empty')
    IStructuredDocumentTag = _lazy_import(globals(), 'IStructuredDocumentTag', 'aspose.words_foss.model.markup.sdt.istructureddocumenttag', 'IStructuredDocumentTag')
    NodeCollection = _lazy_import(globals(), 'NodeCollection', 'aspose.words_foss.model.nodes.nodecollection', 'NodeCollection')
    NodeFinder = _lazy_import(globals(), 'NodeFinder', 'aspose.words_foss.model.nodes.navigation.nodefinder', 'NodeFinder')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    StructuredDocumentTagRangeStart = _lazy_import(globals(), 'StructuredDocumentTagRangeStart', 'aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart', 'StructuredDocumentTagRangeStart')


class StructuredDocumentTagCollection:
    @overload
    def __init__(self, parent: Node, /) -> None: ...
    @overload
    def __init__(self, nodeRange: NodeRange, /) -> None: ...
    def __init__(self, parent: Node | NodeRange, /) -> None:
        if isinstance(parent, NodeRange):
            self.__structured_document_tags: NodeCollection = NodeCollection(
                parent.document,
                StructuredDocumentTagCollection.StructuredDocumentTagMatcher(parent),
                True)
        elif parent.is_composite:
            self.__structured_document_tags = parent.get_child_nodes(
                [NodeType.StructuredDocumentTag, NodeType.StructuredDocumentTagRangeStart], True)
        else:
            self.__structured_document_tags = create_empty()

    @property
    def count(self) -> int:
        return self.__structured_document_tags.count

    def get_by_id(self, id: int) -> IStructuredDocumentTag:
        for node in self.__structured_document_tags.get_enumerator():
            sdt = node if isinstance(node, IStructuredDocumentTag) else None
            if (sdt is not None) and (sdt.id == id):
                return sdt
        return None

    def get_by_tag(self, tag: str) -> IStructuredDocumentTag:
        argumentutil.check_not_null(tag, "tag")

        for node in self.__structured_document_tags.get_enumerator():
            sdt = node if isinstance(node, IStructuredDocumentTag) else None
            if (sdt is not None) and (sdt.tag == tag):
                return sdt
        return None

    def get_by_title(self, title: str) -> IStructuredDocumentTag:
        argumentutil.check_not_null(title, "title")

        for node in self.__structured_document_tags.get_enumerator():
            sdt = node if isinstance(node, IStructuredDocumentTag) else None
            if (sdt is not None) and (sdt.title == title):
                return sdt
        return None

    def get_enumerator(self) -> Iterator[IStructuredDocumentTag]:
        return StructuredDocumentTagCollection.StructuredDocumentTagIterator(self.__structured_document_tags)

    def __iter__(self):
        return iter(self.get_enumerator())

    def index_of(self, id: int) -> int:
        for i in range(self.__structured_document_tags.count):
            if self.__structured_document_tags[i].id == id:
                return i

        return -1

    def remove(self, id: int) -> None:
        sdt = self.get_by_id(id)
        if sdt is None:
            raise ArgumentException("The specified Id is not found.")

        sdt.node.remove()

    def remove_at(self, index: int) -> None:
        self.__structured_document_tags.remove_at(index)

    def __getitem__(self, index: int) -> IStructuredDocumentTag:
        return self.__structured_document_tags[index]

    class StructuredDocumentTagIterator:
        def __init__(self, structuredDocumentTags: NodeCollection) -> None:
            self.__sdt_coll_enumerator: Iterator[Node] = structuredDocumentTags.get_enumerator()

        @property
        def current(self) -> IStructuredDocumentTag | object:
            return self.__sdt_coll_enumerator.current

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            return self.__sdt_coll_enumerator.move_next()

        def reset(self) -> None:
            self.__sdt_coll_enumerator.reset()

        def __iter__(self):
            return self

        def __next__(self):
            if self.move_next():
                return self.current
            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()

    class StructuredDocumentTagMatcher(NodeMatcher):
        def __init__(self, range: NodeRange) -> None:
            self.__node_range: NodeRange = range
            self.__range_is_empty: bool = False
            self.__sdt_nodes: list[Node] = []
            self.__ranges_starts: list[Node] = []
            self.__ranges_ends: list[Node] = []
            self.__initial_change_count: int = 0
            self.update_structured_document_tag_cache()

        @property
        def document(self) -> Document:
            return self.__node_range.document.fetch_document()

        def is_match(self, node: Node) -> bool:
            if self.__initial_change_count != self.document.tree_change_count:
                self.update_structured_document_tag_cache()

            node_type = node.node_type
            if ((node_type != NodeType.StructuredDocumentTag and
                 node_type != NodeType.StructuredDocumentTagRangeStart) or
                    self.__range_is_empty):
                return False

            sdt_start = node if isinstance(node, StructuredDocumentTagRangeStart) else None
            if sdt_start is not None:
                sdt_end = sdt_start.range_end
                return (sdt_start in self.__ranges_starts) and (sdt_end in self.__ranges_ends)

            return node in self.__sdt_nodes

        @property
        def is_skip_markup_nodes(self) -> bool:
            return True

        def update_structured_document_tag_cache(self) -> None:
            self.__initial_change_count = self.document.tree_change_count

            self.__range_is_empty = (self.__node_range.is_empty or
                                     self.__node_range.is_void or
                                     self.__node_range.start.node.is_removed or
                                     self.__node_range.end.node.is_removed or
                                     len(NodeFinder.find_nodes(self.__node_range, NodeType.Any)) == 0)

            if self.__range_is_empty:
                return

            self.__sdt_nodes = NodeFinder.find_nodes(self.__node_range, NodeType.StructuredDocumentTag)

            # We add here StructuredDocumentTag which is the parent for the part of the range.
            parent = self.__node_range.first_range_node.parent_node
            while True:
                if parent.node_type == NodeType.StructuredDocumentTag:
                    self.__sdt_nodes.append(parent)
                parent = parent.parent_node
                if (parent is None) or (parent.node_level == NodeLevel.SectionStory):
                    break

            high_range = NodeRange(self.document.first_section.body.first_child,
                                   True,
                                   self.__node_range.end.node,
                                   self.__node_range.is_end_included)
            self.__ranges_starts = NodeFinder.find_nodes(high_range,
                                                         NodeType.StructuredDocumentTagRangeStart)

            tail_range = NodeRange(self.__node_range.start.node,
                                   self.__node_range.is_start_included,
                                   self.document.last_child,
                                   True)
            self.__ranges_ends = NodeFinder.find_nodes(tail_range,
                                                       NodeType.StructuredDocumentTagRangeEnd)


from inspect import getattr_static as _static

StructuredDocumentTagCollection.__init__ = _api.keywords(_static(StructuredDocumentTagCollection, '__init__'), False, [['parent'], ['nodeRange']])
