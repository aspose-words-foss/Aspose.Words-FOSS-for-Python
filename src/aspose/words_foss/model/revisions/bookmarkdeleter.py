from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.bookmarks.bookmarkcache import BookmarkCache
    from aspose.words_foss.model.revisions.bookmarkmover import BookmarkMover
    from aspose.words_foss.model.revisions.bookmarkstillpersistnodefiller import BookmarksTillPersistNodeFiller
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.revisions.revisionhandlingcontext import RevisionHandlingContext
else:
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    BookmarkCache = _lazy_import(globals(), 'BookmarkCache', 'aspose.words_foss.model.bookmarks.bookmarkcache', 'BookmarkCache')
    BookmarkMover = _lazy_import(globals(), 'BookmarkMover', 'aspose.words_foss.model.revisions.bookmarkmover', 'BookmarkMover')
    BookmarksTillPersistNodeFiller = _lazy_import(globals(), 'BookmarksTillPersistNodeFiller', 'aspose.words_foss.model.revisions.bookmarkstillpersistnodefiller', 'BookmarksTillPersistNodeFiller')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')


class BookmarkDeleter:
    def __init__(self, doc: DocumentBase, context: RevisionHandlingContext) -> None:
        self.__document: DocumentBase = doc
        self.__bookmark_cache: BookmarkCache = BookmarkCache(doc)
        self.__context: RevisionHandlingContext = context.clone()
        self.complete_deletion_lists()

    def are_prev_and_next_nodes_deleted(self, bookmark: Bookmark) -> bool:
        prev_deleted = False
        node = bookmark.bookmark_start.previous_sibling
        while node is not None:
            if BookmarkDeleter.is_bookmark_target_node(node):
                prev_deleted = self.is_deleting_node(node)
                break
            node = node.previous_sibling
        if not prev_deleted:
            return False

        next_deleted = False
        node = bookmark.bookmark_end.next_sibling
        while node is not None:
            if BookmarkDeleter.is_bookmark_target_node(node):
                next_deleted = self.is_deleting_node(node)
                break
            node = node.next_sibling

        return next_deleted

    @staticmethod
    def can_delete_bookmark(bookmarkName: str) -> bool:
        return bookmarkName != Bookmark.GoBackBookmarkName

    def complete_deletion_lists(self) -> None:
        BookmarkDeleter.fill_missing_deleting_nodes(
            self.__context.delayed_paragraphs, self.__context.delayed_cells, NodeType.Cell)
        BookmarkDeleter.fill_missing_deleting_nodes(
            self.__context.delayed_cells, self.__context.delayed_rows, NodeType.Row)
        BookmarkDeleter.fill_missing_deleting_nodes(
            self.__context.delayed_rows, self.__context.delayed_tables, NodeType.Table)

    def delete_bookmarks_at_begin_of_doc(self) -> None:
        bm_filler = BookmarksTillPersistNodeFiller(self.__document, self.__context)
        bm_start_to_bm_end = bm_filler.fill_bookmarks()

        for key, value in bm_start_to_bm_end.items():
            if value is not None:
                value.remove()
                key.remove()

    @staticmethod
    def delete_bookmarks_from_deleting_nodes(doc: DocumentBase, context: RevisionHandlingContext) -> None:
        bm_deleter = BookmarkDeleter(doc, context)
        bm_deleter.execute()

    def delete_bookmarks_if_need(self) -> None:
        # MS Word 2013 behavior is the following.
        # Selected-text bookmarks are deleted if the text is deleted.
        # Position bookmarks are deleted:
        # 1. At beginning of a document.
        # 2. If previous and next runs within a paragraph are deleted.
        # 3. If a bookmark is in a table cell and the cell is deleted.

        self.delete_bookmarks_at_begin_of_doc()
        self.delete_bookmarks_on_deleting_text()

    def delete_bookmarks_on_deleting_text(self) -> None:
        nodes = self.__document.get_child_nodes(NodeType.BookmarkStart, True)
        bookmark_starts = nodes.to_node_list()
        for node in bookmark_starts:
            bookmark_start = node
            if BookmarkDeleter.can_delete_bookmark(bookmark_start.name):
                bookmark = self.__bookmark_cache[bookmark_start.name]
                if self.need_delete_bookmark(bookmark):
                    bookmark.remove()

    def execute(self) -> None:
        self.delete_bookmarks_if_need()

        bm_mover = BookmarkMover(self.__document, self.__context)
        bm_mover.move_from_deleting_nodes()

    @staticmethod
    def fill_missing_deleting_nodes(deletingNodes: list[Node], deletingParents: list[Node], parentType: NodeType) -> None:
        previous_parent = None

        for node in deletingNodes:
            parent = node.first_non_markup_parent_node
            if (parent is not previous_parent) and (parent.node_type == parentType) and (parent not in deletingParents):
                previous_parent = parent

                # Checks if all node.NodeType children are in the deletingNodes list.
                are_all_children_deleting = True
                child = parent.first_non_markup_descendant
                while child is not None:
                    if (child.node_type == node.node_type) and (child not in deletingNodes):
                        are_all_children_deleting = False
                        break
                    child = child.next_non_markup_node_limited

                if are_all_children_deleting:
                    deletingParents.append(parent)

    @staticmethod
    def is_bookmark_target_node(node: Node) -> bool:
        # Also the same as in RevisionUtil.HandleNodeRevision.
        return node.node_type == NodeType.Paragraph or isinstance(node, IInline)

    def is_deleting_node(self, node: Node) -> bool:
        return self.__context.is_deleting_node(node)

    def is_in_deleting_cell(self, node: Node) -> bool:
        parent_cell = node.get_ancestor(NodeType.Cell)
        return (parent_cell is not None) and self.is_deleting_node(parent_cell)

    def need_delete_bookmark(self, bookmark: Bookmark) -> bool:
        # Incomplete bookmark encountered.
        if bookmark is None:
            return False

        node_range = bookmark.get_node_range()
        covers_nodes = False

        for node in node_range:
            if BookmarkDeleter.is_bookmark_target_node(node):
                if not self.is_deleting_node(node):
                    return False
                covers_nodes = True

        if not covers_nodes:
            return self.are_prev_and_next_nodes_deleted(bookmark) or self.is_in_deleting_cell(bookmark.bookmark_start)
        else:
            return True