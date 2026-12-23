from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.nodes.inodechangingcallback import INodeChangingCallback
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')

if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodechangingargs import NodeChangingArgs


class BookmarkCache(INodeChangingCallback):

    class BookmarkBundle:

        def __init__(self) -> None:
            self.__start: BookmarkStart = None
            self.__end: BookmarkEnd = None

        def get_bookmark(self) -> Bookmark:
            if self.__start is not None and self.__end is not None:
                return Bookmark(self.__start, self.__end)
            return None

        def set_end(self, end: BookmarkEnd) -> None:
            self.__end = end

        def set_start(self, start: BookmarkStart) -> None:
            self.__start = start

    class MapInitializer(DocumentVisitor):

        def __init__(self, cache: BookmarkCache) -> None:
            super().__init__()
            self.__cache: BookmarkCache = cache

        def visit_bookmark_end(self, bookmarkEnd: BookmarkEnd) -> VisitorAction:
            self.__cache.cache_bookmark_end(bookmarkEnd.name, bookmarkEnd)
            return VisitorAction.Continue

        def visit_bookmark_start(self, bookmarkStart: BookmarkStart) -> VisitorAction:
            self.__cache.cache_bookmark_start(bookmarkStart.name, bookmarkStart)
            return VisitorAction.Continue

    def __init__(self, document: Document) -> None:
        self.__document: Document = document
        self.__bookmark_name_to_bundle_map: StringToObjDictionary[BookmarkCache.BookmarkBundle] = None

    def cache_bookmark_end(self, bookmarkName: str, bookmarkEnd: BookmarkEnd) -> None:
        self.get_bookmark_bundle(bookmarkName, True).set_end(bookmarkEnd)

    def cache_bookmark_start(self, bookmarkName: str, bookmarkStart: BookmarkStart) -> None:
        self.get_bookmark_bundle(bookmarkName, True).set_start(bookmarkStart)

    def clear(self) -> None:
        if self.__bookmark_name_to_bundle_map is None:
            return
        self.__document.remove_internal_node_changing_callback(self)
        self.__bookmark_name_to_bundle_map = None

    def ensure_attached(self) -> None:
        if self.__bookmark_name_to_bundle_map is not None:
            return
        self.__bookmark_name_to_bundle_map = StringToObjDictionary(False)

        # Initialize the state of the cache.
        initializer = BookmarkCache.MapInitializer(self)
        self.__document.accept(initializer)

        # Subscribe to bookmark start inserting/removing the cache to be autorefreshable.
        self.__document.add_internal_node_changing_callback(self)

    def get_bookmark_bundle(self, bookmarkName: str, createIfNull: bool) -> BookmarkCache.BookmarkBundle:
        bundle = self.__bookmark_name_to_bundle_map[bookmarkName]
        if bundle is None and createIfNull:
            bundle = BookmarkCache.BookmarkBundle()
            self.__bookmark_name_to_bundle_map[bookmarkName] = bundle
        return bundle

    def node_inserted(self, args: NodeChangingArgs) -> None:
        if args.new_parent.is_removed:
            return
        self.process_node_change(args.node, True)

    def node_inserting(self, args: NodeChangingArgs) -> None:
        pass

    def node_removed(self, args: NodeChangingArgs) -> None:
        if args.old_parent.is_removed:
            return
        self.process_node_change(args.node, False)

    def node_removing(self, args: NodeChangingArgs) -> None:
        pass

    def process_node_change(self, node: Node, isInserted: bool) -> None:
        if node.is_composite:
            # Process possible nested bookmark starts.
            parent_node = node
            child_node = parent_node.first_child
            while child_node is not None:
                self.process_node_change(child_node, isInserted)
                child_node = child_node.next_sibling
        elif node.node_type == NodeType.BookmarkStart:
            bookmark_start = node
            self.cache_bookmark_start(bookmark_start.name, bookmark_start if isInserted else None)
        elif node.node_type == NodeType.BookmarkEnd:
            bookmark_end = node
            self.cache_bookmark_end(bookmark_end.name, bookmark_end if isInserted else None)

    def __getitem__(self, bookmarkName: str) -> Bookmark:
        self.ensure_attached()

        bundle = self.get_bookmark_bundle(bookmarkName, False)
        return bundle.get_bookmark() if bundle is not None else None