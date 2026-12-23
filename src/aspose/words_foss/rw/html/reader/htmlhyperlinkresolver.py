from __future__ import annotations

from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.reader.htmlbiditextarranger import HtmlBidiTextArranger
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
    from aspose.words_foss.model.loading.ihyperlinkprocessor import IHyperlinkProcessor
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    BookmarkEnd = _lazy_import(globals(), 'BookmarkEnd', 'aspose.words_foss.model.bookmarks.bookmarkend', 'BookmarkEnd')
    BookmarkStart = _lazy_import(globals(), 'BookmarkStart', 'aspose.words_foss.model.bookmarks.bookmarkstart', 'BookmarkStart')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class HtmlHyperlinkResolver:
    def __init__(self, hyperlinkProcessor: IHyperlinkProcessor, bookmarkNames: HashSetGeneric[str]) -> None:
        self.__hyperlink_processor: IHyperlinkProcessor = hyperlinkProcessor
        self.__referenced_element_ids: HashSetGeneric[str] = HashSetGeneric()
        self.__bookmark_infos: HtmlHyperlinkResolver.BookmarkInfos = HtmlHyperlinkResolver.BookmarkInfos()
        self.__remembered_bookmarks: HashSetGeneric[str] = bookmarkNames
        self.__started_anchor_bookmarks: HashSetGeneric[str] = HashSetGeneric()
        self.__processed_anchor_bookmarks: HashSetGeneric[str] = HashSetGeneric()
        self.__builder: DocumentBuilder = None
        self.__bidi_text_arranger: HtmlBidiTextArranger = None
        self.__bookmark_ends: StringToObjDictionary[BookmarkEnd] = StringToObjDictionary()

    def add_hyperlink(self, hyperlink: str) -> None:
        if uriutil.is_sub_address_only(hyperlink):
            hyperlink_name = uriutil.get_sub_address(hyperlink).lower()
            if not self.__referenced_element_ids.contains(hyperlink_name):
                self.__referenced_element_ids.add(hyperlink_name)

    def add_pending_bookmark_for_table_if_needed(self, tableNode: HtmlElementNode, table: Table) -> None:
        # The started table is inserted before current paragraph.
        # We should update the node before which the bookmarks will be inserted.
        self.__bookmark_infos.update_pending_start_bookmark(self.__builder.current_paragraph, table)

        element_id = self.get_element_id(tableNode)
        if not stringutil.has_chars(element_id):
            return

        if self.contains_bookmark(element_id):
            return

        node_pair = HtmlHyperlinkResolver.NodePair()
        node_pair.start_bookmark_node = table
        node_pair.end_bookmark_node = table
        self.__bookmark_infos.add_pending_bookmark(element_id, self.__builder.current_paragraph, node_pair)

    def add_pending_bookmark_if_needed(self, elementNode: HtmlElementNode) -> None:
        element_id = self.get_element_id(elementNode)
        if not stringutil.has_chars(element_id):
            return

        if self.contains_bookmark(element_id):
            return

        node_pair = HtmlHyperlinkResolver.NodePair()
        node_pair.start_bookmark_node = self.__builder.current_paragraph
        self.__bookmark_infos.add_pending_bookmark(element_id, self.__builder.current_paragraph, node_pair)

    def add_pending_end_bookmark_if_needed(self, elementNode: HtmlElementNode) -> None:
        element_id = self.get_element_id(elementNode)
        if not stringutil.has_chars(element_id):
            return

        node_pair = self.__bookmark_infos.get_pending_bookmark(element_id)
        if node_pair is None:
            return

        # If the end of bookmark is not null then the element node has duplicated bookmark.
        if node_pair.end_bookmark_node is None:
            node_pair.end_bookmark_node = self.__builder.current_paragraph

    def add_pending_start_bookmark_if_needed(self, elementNode: HtmlElementNode) -> None:
        element_id = self.get_element_id(elementNode)
        if not stringutil.has_chars(element_id):
            return

        if self.contains_bookmark(element_id):
            return

        node_pair = HtmlHyperlinkResolver.NodePair()
        node_pair.start_bookmark_node = self.__builder.current_paragraph
        self.__bookmark_infos.add_pending_bookmark(element_id, self.__builder.current_paragraph, node_pair)

    @property
    def bookmark_ends(self) -> StringToObjDictionary[BookmarkEnd]:
        return self.__bookmark_ends

    def contains_bookmark(self, bookmarkName: str) -> bool:
        bookmark_name_lower = bookmarkName.lower()
        if (self.__bookmark_infos.contains_bookmark(bookmark_name_lower)
                or self.__started_anchor_bookmarks.contains(bookmark_name_lower)):
            return True

        # Check if a bookmark with the same name had been created in the document before we started to import HTML.
        # WORDSNET-28606 This check implies traversing the whole document tree in order to find all bookmarks, which may
        # be quite slow for big documents. Since not all HTML documents create bookmarks, it is a good idea to delay
        # tree traversal until we really need to insert a bookmark.
        if self.__remembered_bookmarks is None:
            self.__remembered_bookmarks = HashSetGeneric()
            # WORDSNET-28606 We used to use Document.GetChildNodes(NodeType.BookmarkStart, true) but it was noticeably
            # slower than the approach with DocumentVisitor.
            self.__builder.document.accept(HtmlHyperlinkResolver.BookmarkStartCollector(self.__remembered_bookmarks))
        return self.__remembered_bookmarks.contains(bookmark_name_lower)

    def contains_started_anchor_bookmark(self, bookmarkName: str) -> bool:
        return self.__started_anchor_bookmarks.contains(bookmarkName.lower())

    def end_anchor_bookmark_if_needed(self, bookmarkName: str, parentNodeIsParagraph: bool, isBookmarkSpan: bool) -> None:
        if not stringutil.has_chars(bookmarkName):
            return

        bookmark_name_lower = bookmarkName.lower()
        if self.__processed_anchor_bookmarks.contains(bookmark_name_lower):
            return

        if not self.__started_anchor_bookmarks.contains(bookmark_name_lower):
            return

        if isBookmarkSpan:
            # Bookmark boundaries are hard to preserve during reordering by the Unicode bidirectional algorithm (UBA),
            # so at the moment bookmark contents are isolated from the UBA to make sure it is reordered as a whole.
            self.__bidi_text_arranger.rearrange_and_write_text()

        if self.__bookmark_ends.contains_key(bookmarkName):
            bookmark_end = self.__bookmark_ends[bookmarkName]
            bookmark_end.remove()
            self.__bookmark_ends.remove(bookmarkName)

        # WORDSNET-20553 If start of a bookmark is located just before SDT
        # and it is not in a paragraph then it should be moved to the end of the SDT.
        paragraph = self.__builder.current_paragraph
        if (not parentNodeIsParagraph
                and paragraph.prev_node is not None
                and not paragraph.has_child_nodes
                and paragraph.prev_node.node_type == NodeType.StructuredDocumentTag):
            new_bookmark_end = BookmarkEnd(self.__builder.document, bookmarkName)
            # The cast of the C# is implied: the node type above is StructuredDocumentTag.
            sdt = paragraph.prev_node
            sdt.insert_after(new_bookmark_end, sdt.last_child)
        else:
            new_bookmark_end = self.__builder.end_bookmark(bookmarkName)
        self.__bookmark_ends.add(bookmarkName, new_bookmark_end)

        if isBookmarkSpan:
            self.__processed_anchor_bookmarks.add(bookmark_name_lower)

    def end_inline_bookmark_if_needed(self, element: IHtmlElementProvider) -> BookmarkEnd:
        element_id = self.get_element_id(element)
        if not stringutil.has_chars(element_id):
            return None

        bookmark = self.__bookmark_infos.get_inline_bookmark(element_id)
        if bookmark is None:
            return None

        # It is a duplicated end of bookmark.
        if bookmark.bookmark_end.parent_node is not None:
            return None

        self.__builder.insert_node(bookmark.bookmark_end)
        self.__bookmark_ends.add(element_id, bookmark.bookmark_end)
        return bookmark.bookmark_end

    def get_element_id(self, element: IHtmlElementProvider) -> str:
        id_value = element.get_attribute_value("id")
        if id_value is None:
            return ""

        # Element IDs are used as bookmark names, which are case-insensitive.
        id_value = id_value.lower()

        # We need to perform format-specific processing of element IDs, because they will be used as bookmark names.
        if self.__hyperlink_processor is not None:
            id_value = self.__hyperlink_processor.map_bookmark_name(id_value)

        return id_value

    def init(self, documentBuilder: DocumentBuilder, bidiTextArranger: HtmlBidiTextArranger, rememberExistingBookmarks: bool) -> None:
        self.__builder = documentBuilder
        self.__bidi_text_arranger = bidiTextArranger

        # If the calling code doesn't want this class to remember existing bookmarks, it shouldn't provide a bookmark
        # name cache to the constructor of this class.

        # If the bookmark cache is non-null, collection of existing bookmarks in this class is turned off.
        # This happens in two cases:
        #   either the calling code collects and provides remembered bookmarks on its own;
        #   or the calling code doesn't want this class to collect and check existing bookmarks at all.
        if not rememberExistingBookmarks and self.__remembered_bookmarks is None:
            self.__remembered_bookmarks = HashSetGeneric()

    def process_bookmarks_and_hyperlinks(self, keepUnreferencedIdBookmarks: bool) -> None:
        for hyperlink in self.__bookmark_infos.get_pending_bookmarks():
            # We create unreferenced pending bookmarks only if we're asked to keep them. We don't want to create bookmarks
            # that we'll have to remove right away.
            if keepUnreferencedIdBookmarks or self.__referenced_element_ids.contains(hyperlink):
                node_pair = self.__bookmark_infos.get_pending_bookmark(hyperlink)
                if node_pair is None:
                    continue

                start_bookmark_parent_node = node_pair.start_bookmark_node.parent_node
                bookmark_start = BookmarkStart(self.__builder.document, hyperlink)
                bookmark_end = BookmarkEnd(self.__builder.document, hyperlink)
                if node_pair.end_bookmark_node is not None:
                    start_bookmark_parent_node.insert_before(bookmark_start, node_pair.start_bookmark_node)
                    node_pair.end_bookmark_node.insert_next(bookmark_end)
                else:
                    # Insert a bookmark after the corresponding node.
                    start_bookmark_parent_node.insert_after(bookmark_start, node_pair.start_bookmark_node)
                    start_bookmark_parent_node.insert_after(bookmark_end, bookmark_start)
                self.__bookmark_ends.add(hyperlink, bookmark_end)

        # Remove unused inline bookmarks if asked to.
        if not keepUnreferencedIdBookmarks:
            enumerator = self.__bookmark_infos.get_inline_bookmarks_enumerator()
            while enumerator.move_next():
                if self.__referenced_element_ids.contains(enumerator.current_key):
                    continue

                if enumerator.current_value is not None:
                    enumerator.current_value.remove()
                    self.__bookmark_ends.remove(enumerator.current_value.name)

    def start_anchor_bookmark_if_needed(self, bookmarkName: str, parentNodeIsParagraph: bool, isBookmarkSpan: bool) -> None:
        if not stringutil.has_chars(bookmarkName):
            return

        bookmark_name_lower = bookmarkName.lower()
        if self.contains_bookmark(bookmark_name_lower):
            return

        if isBookmarkSpan:
            # Bookmark boundaries are hard to preserve during reordering by the Unicode bidirectional algorithm (UBA),
            # so at the moment bookmark contents are isolated from the UBA to make sure it is reordered as a whole.
            self.__bidi_text_arranger.rearrange_and_write_text()

        # WORDSNET-20553 If start of a bookmark is located just before SDT
        # and it is not in a paragraph then it should be moved to the end of the SDT.
        paragraph = self.__builder.current_paragraph
        if (not parentNodeIsParagraph
                and paragraph.prev_node is not None
                and not paragraph.has_child_nodes
                and paragraph.prev_node.node_type == NodeType.StructuredDocumentTag):
            start = BookmarkStart(self.__builder.document, bookmarkName)
            # The cast of the C# is implied: the node type above is StructuredDocumentTag.
            sdt = paragraph.prev_node
            sdt.insert_after(start, sdt.last_child)
        else:
            self.__builder.start_bookmark(bookmarkName)

        self.__started_anchor_bookmarks.add(bookmark_name_lower)

    def start_inline_bookmark_if_needed(self, element: IHtmlElementProvider) -> BookmarkStart:
        element_id = self.get_element_id(element)
        if not stringutil.has_chars(element_id):
            return None

        if self.contains_bookmark(element_id):
            return None

        # Create an inline bookmark inside the current paragraph.
        bookmark_start = self.__builder.start_bookmark(element_id)
        bookmark_end = BookmarkEnd(self.__builder.document)
        bookmark_end.name = element_id
        bookmark = Bookmark(bookmark_start, bookmark_end)
        self.__bookmark_infos.add_inline_bookmark(element_id, bookmark)
        return bookmark_start

    class BookmarkInfos:
        def __init__(self) -> None:
            self.__inline_bookmarks_by_id: StringToObjDictionary[Bookmark] = StringToObjDictionary()
            self.__pending_bookmark_nodes: StringToObjDictionary[HtmlHyperlinkResolver.NodePair] = StringToObjDictionary()
            self.__pending_bookmark_order: list[str] = []
            self.__pending_nodes: dict[Node, list[str]] = {}

        def add_inline_bookmark(self, elementId: str, bookmark: Bookmark) -> None:
            self.__inline_bookmarks_by_id.add(elementId, bookmark)

        def add_pending_bookmark(self, elementId: str, pendingNode: Node, nodePair: HtmlHyperlinkResolver.NodePair) -> None:
            self.__pending_bookmark_nodes.add(elementId, nodePair)
            self.__pending_bookmark_order.append(elementId)
            if pendingNode not in self.__pending_nodes:
                self.__pending_nodes[pendingNode] = []
            bookmarks = self.__pending_nodes[pendingNode]
            bookmarks.append(elementId)

        def contains_bookmark(self, bookmarkName: str) -> bool:
            return (self.__inline_bookmarks_by_id.contains_key(bookmarkName)
                    or self.__pending_bookmark_nodes.contains_key(bookmarkName))

        def get_inline_bookmark(self, elementId: str) -> Bookmark:
            return self.__inline_bookmarks_by_id[elementId]

        def get_inline_bookmarks_enumerator(self) -> StringToObjDictionary.Enumerator:
            return self.__inline_bookmarks_by_id.get_enumerator()

        def get_pending_bookmark(self, elementId: str) -> HtmlHyperlinkResolver.NodePair:
            return self.__pending_bookmark_nodes[elementId]

        def get_pending_bookmarks(self) -> list[str]:
            return self.__pending_bookmark_order

        def update_pending_start_bookmark(self, oldNode: Node, newNode: Node) -> None:
            if oldNode in self.__pending_nodes:
                bookmark_names = self.__pending_nodes[oldNode]
                del self.__pending_nodes[oldNode]
                self.__pending_nodes[newNode] = bookmark_names
                for bookmark_name in bookmark_names:
                    node_pair = self.get_pending_bookmark(bookmark_name)
                    if node_pair is not None:
                        node_pair.start_bookmark_node = newNode

    class BookmarkStartCollector(DocumentVisitor):
        def __init__(self, bookmarkNames: HashSetGeneric[str]) -> None:
            super().__init__()
            self.__bookmark_names: HashSetGeneric[str] = bookmarkNames

        def visit_bookmark_start(self, bookmarkStart: BookmarkStart) -> VisitorAction:
            self.__bookmark_names.add(bookmarkStart.name.lower())
            return VisitorAction.Continue

    class NodePair:
        def __init__(self) -> None:
            self.__start_bookmark_node: Node = None
            self.__end_bookmark_node: Node = None

        @property
        def end_bookmark_node(self) -> Node:
            return self.__end_bookmark_node

        @end_bookmark_node.setter
        def end_bookmark_node(self, value: Node) -> None:
            self.__end_bookmark_node = value

        @property
        def start_bookmark_node(self) -> Node:
            return self.__start_bookmark_node

        @start_bookmark_node.setter
        def start_bookmark_node(self, value: Node) -> None:
            self.__start_bookmark_node = value