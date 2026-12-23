from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class BookmarkFinder(DocumentVisitor):
    def __init__(self, bookmarkName: str, isLookingForStart: bool) -> None:
        super().__init__()
        self.__bookmark_name: str = bookmarkName
        self.__is_looking_for_start: bool = isLookingForStart
        self.__bookmark_start: BookmarkStart = None
        self.__bookmark_end: BookmarkEnd = None
        self.__ref_bookmark_start: BookmarkStart = None
        self.__not_closed_start_count: int = 0
        self.__ref_bookmark_end: BookmarkEnd = None
        self.__not_closed_starts: list[BookmarkStart] = None

    @staticmethod
    def fetch_bookmark_end(node: Node, bookmarkName: str, refBookmarkStart: BookmarkStart) -> BookmarkEnd:
        result: BookmarkEnd = BookmarkFinder.find_bookmark_end(node, bookmarkName, refBookmarkStart)

        if result is None:
            raise InvalidOperationException(f"Cannot find bookmark '{bookmarkName}' in the document.")
        return result

    @overload
    @staticmethod
    def find_bookmark_end(node: Node, bookmarkName: str, /) -> BookmarkEnd: ...
    @overload
    @staticmethod
    def find_bookmark_end(node: Node, bookmarkName: str, refBookmarkStart: BookmarkStart, /) -> BookmarkEnd: ...
    @staticmethod
    def find_bookmark_end(node: Node, bookmarkName: str, refBookmarkStart: BookmarkStart = ..., /) -> BookmarkEnd:
        # AW returns first occurrence for duplicated bookmarks for some operations, like moving cursor of the document
        # builder to the end of bookmark with specified name. However, client can be confused when try to move to
        # the end of duplicated bookmark.
        if refBookmarkStart is ...:
            refBookmarkStart = None

        if node is None:
            raise ArgumentNullException("node")

        finder: BookmarkFinder = BookmarkFinder(bookmarkName, False)
        finder.__ref_bookmark_start = refBookmarkStart

        node.accept(finder)
        return finder.__bookmark_end

    @overload
    @staticmethod
    def find_bookmark_start(node: Node, bookmarkName: str, /) -> BookmarkStart: ...
    @overload
    @staticmethod
    def find_bookmark_start(node: Node, bookmarkName: str, refBookmarkEnd: BookmarkEnd, /) -> BookmarkStart: ...
    @staticmethod
    def find_bookmark_start(node: Node, bookmarkName: str, refBookmarkEnd: BookmarkEnd = ..., /) -> BookmarkStart:
        if refBookmarkEnd is ...:
            refBookmarkEnd = None

        finder: BookmarkFinder = BookmarkFinder(bookmarkName, True)
        finder.__ref_bookmark_end = refBookmarkEnd
        if refBookmarkEnd is not None:
            finder.__not_closed_starts = []

        node.accept(finder)
        return finder.__bookmark_start

    def visit_bookmark_end(self, node: BookmarkEnd) -> VisitorAction:
        if not self.__is_looking_for_start and stringutil.equals_ignore_case(self.__bookmark_name, node.name):
            # Return last bookmark at any case, for resiliency.
            self.__bookmark_end = node
            # Decrement number of "start" nodes with the same name.
            self.__not_closed_start_count -= 1

            # Skip bookmark end when referenced "start" node is not found yet.
            if self.__ref_bookmark_start is not None:
                return VisitorAction.Continue

            # WORDSNET-15823 Return appropriate "BookmarkEnd" followed after referenced "BookmarkStart".
            # When number of "start" nodes equal to zero, then it is mean that appropriate "end" node is found.
            return VisitorAction.Continue if self.__not_closed_start_count > 0 else VisitorAction.Stop
        elif (self.__is_looking_for_start
              and self.__ref_bookmark_end is not None
              and stringutil.equals_ignore_case(self.__bookmark_name, node.name)):
            if node is self.__ref_bookmark_end:
                # The desired bookmark start is the last non-closed bookmark start with this name.
                if len(self.__not_closed_starts) > 0:
                    self.__bookmark_start = self.__not_closed_starts[-1]
                else:
                    self.__bookmark_start = None
                return VisitorAction.Stop

            # Close the last bookmark start with this name.
            if len(self.__not_closed_starts) > 0:
                self.__not_closed_starts.pop()

        return VisitorAction.Continue

    def visit_bookmark_start(self, node: BookmarkStart) -> VisitorAction:
        if self.__is_looking_for_start and stringutil.equals_ignore_case(self.__bookmark_name, node.name):
            # Store bookmark start until referenced "end" node is not found.
            if self.__ref_bookmark_end is not None:
                self.__not_closed_starts.append(node)
                return VisitorAction.Continue

            self.__bookmark_start = node
            return VisitorAction.Stop
        elif not self.__is_looking_for_start:  # Skip unneeded operations.
            # When referenced "start" node is not found, name of bookmark start node and current node are equal,
            # then increment number of opened bookmarks. This counter will be used to find appropriate "end" node.
            if stringutil.equals_ignore_case(self.__bookmark_name, node.name) and self.__ref_bookmark_start is not None:
                self.__not_closed_start_count += 1

            # Check that current node is the referenced "start" node for which "end" node is looking for.
            # And reset referenced "start" node to show that appropriate "start" node is found.
            if self.__ref_bookmark_start is node:
                self.__ref_bookmark_start = None

        return VisitorAction.Continue