from __future__ import annotations

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodematchers.nodematcher import NodeMatcher
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import Iterator, overload
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes import emptynodecollection
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
    from aspose.words_foss.model.nodes.navigation.nodefinder import NodeFinder
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    emptynodecollection = _lazy_import(globals(), 'emptynodecollection', 'aspose.words_foss.model.nodes', 'emptynodecollection')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    NodeCollection = _lazy_import(globals(), 'NodeCollection', 'aspose.words_foss.model.nodes.nodecollection', 'NodeCollection')
    NodeFinder = _lazy_import(globals(), 'NodeFinder', 'aspose.words_foss.model.nodes.navigation.nodefinder', 'NodeFinder')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')


class BookmarkCollection:
    @overload
    def __init__(self, parent: Node, /) -> None: ...
    @overload
    def __init__(self, nodeRange: NodeRange, /) -> None: ...
    def __init__(self, parent: Node | NodeRange, /) -> None:
        if isinstance(parent, NodeRange):
            self.__bookmark_starts = NodeCollection(parent.document, BookmarkCollection.BookmarkMatcher(parent), True)
        elif parent.is_composite:
            self.__bookmark_starts = parent.get_child_nodes(NodeType.BookmarkStart, True)
        else:
            self.__bookmark_starts = emptynodecollection.create_empty()

    def clear(self) -> None:
        # SPEED This is a proper way for removing.
        remaining = self.count
        while remaining > 0:
            self.remove_at(0)
            remaining -= 1

    @property
    def count(self) -> int:
        return self.__bookmark_starts.count

    def get_enumerator(self) -> Iterator[Bookmark]:
        return BookmarkCollection.BookmarkIterator(self.__bookmark_starts)

    def __iter__(self):
        return iter(self.get_enumerator())

    def index_of(self, bookmarkName: str) -> int:
        i = 0
        for bookmark_start in self.__bookmark_starts.get_enumerator():
            if stringutil.equals_ignore_case(bookmarkName, bookmark_start.name):
                return i
            i += 1
        return -1

    @overload
    def remove(self, bookmark: Bookmark, /) -> None: ...
    @overload
    def remove(self, bookmarkName: str, /) -> None: ...
    def remove(self, bookmark: Bookmark | str, /) -> None:
        if isinstance(bookmark, str):
            argumentutil.check_not_null(bookmark, "bookmarkName")
            self.remove(self[bookmark])
            return
        if bookmark is None:
            raise ArgumentNullException("bookmark")
        bookmark.remove()

    def remove_at(self, index: int) -> None:
        self.remove(self[index])

    def __getitem__(self, index: int | str) -> Bookmark:
        if isinstance(index, str):
            bookmark_name = index
            argumentutil.check_not_null(bookmark_name, "bookmarkName")
            for bookmark_start in self.__bookmark_starts.get_enumerator():
                if stringutil.equals_ignore_case(bookmark_name, bookmark_start.name):
                    return bookmark_start.bookmark
            return None
        return self.__bookmark_starts[index].bookmark

    class BookmarkIterator:
        def __init__(self, bookmarkStarts: NodeCollection) -> None:
            self.__bookmark_start_enumerator: Iterator[Node] = bookmarkStarts.get_enumerator()

        @property
        def current(self) -> Bookmark | object:
            bookmark_start = self.__bookmark_start_enumerator.current
            return bookmark_start.bookmark if bookmark_start is not None else None

        def __iter__(self):
            return self

        def __next__(self) -> Bookmark | object:
            if not self.move_next():
                raise StopIteration
            return self.current

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            return self.__bookmark_start_enumerator.move_next()

        def reset(self) -> None:
            self.__bookmark_start_enumerator.reset()

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()

    class BookmarkMatcher(NodeMatcher):
        def __init__(self, range: NodeRange) -> None:
            self.__range_is_empty = False
            self.__bmk_starts: list[Node] = []
            self.__bmk_ends: list[Node] = []
            self.__initial_change_count = 0
            self.__node_range = range
            self.update_bookmark_cache()

        @property
        def document(self) -> Document:
            return self.__node_range.document.fetch_document()

        def is_match(self, node: Node) -> bool:
            if self.__initial_change_count != self.document.tree_change_count:
                self.update_bookmark_cache()

            if (node.node_type != NodeType.BookmarkStart) or self.__range_is_empty:
                return False

            bookmark_start = node
            bookmark_end = bookmark_start.bookmark.bookmark_end

            return (bookmark_start in self.__bmk_starts) and (bookmark_end in self.__bmk_ends)

        @property
        def is_skip_markup_nodes(self) -> bool:
            return True

        def update_bookmark_cache(self) -> None:
            self.__initial_change_count = self.document.tree_change_count

            self.__range_is_empty = (self.__node_range.is_empty or self.__node_range.is_void or
                                     self.__node_range.start.node.is_removed or
                                     self.__node_range.end.node.is_removed or
                                     len(NodeFinder.find_nodes(self.__node_range, NodeType.Any)) == 0)

            if self.__range_is_empty:
                return

            high_range = NodeRange(self.document.first_section.body.first_child,
                                   True, self.__node_range.end.node, self.__node_range.is_end_included)
            self.__bmk_starts = NodeFinder.find_nodes(high_range, NodeType.BookmarkStart)

            tail_range = NodeRange(self.__node_range.start.node, self.__node_range.is_start_included,
                                   self.document.last_child, True)
            self.__bmk_ends = NodeFinder.find_nodes(tail_range, NodeType.BookmarkEnd)


from inspect import getattr_static as _static

BookmarkCollection.__init__ = _api.keywords(_static(BookmarkCollection, '__init__'), False, [['parent'], ['nodeRange']])
BookmarkCollection.remove = _api.keywords(_static(BookmarkCollection, 'remove'), False, [['bookmark'], ['bookmarkName']])
BookmarkCollection.get_by_name = _api.indexer(None)
