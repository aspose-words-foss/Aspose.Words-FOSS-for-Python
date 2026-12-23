from __future__ import annotations

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.document.warningstrings import BookmarkValidatorTooLongName
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import stackextension
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.collections.caseinsensitivehashset import CaseInsensitiveHashSet
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.collections.generic.isetgeneric import ISetGeneric
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.validation.bookmarkvalidatoritem import BookmarkValidatorItem
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningstrings import BookmarkValidatorDuplicateName
    from aspose.words_foss.model.document.warningstrings import BookmarkValidatorNoEnd
    from aspose.words_foss.model.document.warningstrings import BookmarkValidatorNoStart
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.warnings.warningutil import warn_unexpected
else:
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    CaseInsensitiveHashSet = _lazy_import(globals(), 'CaseInsensitiveHashSet', 'aspose.foundation.collections.caseinsensitivehashset', 'CaseInsensitiveHashSet')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    BookmarkValidatorItem = _lazy_import(globals(), 'BookmarkValidatorItem', 'aspose.words_foss.model.validation.bookmarkvalidatoritem', 'BookmarkValidatorItem')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    BookmarkValidatorDuplicateName = _lazy_import(globals(), 'BookmarkValidatorDuplicateName', 'aspose.words_foss.model.document.warningstrings', 'BookmarkValidatorDuplicateName')
    BookmarkValidatorNoEnd = _lazy_import(globals(), 'BookmarkValidatorNoEnd', 'aspose.words_foss.model.document.warningstrings', 'BookmarkValidatorNoEnd')
    BookmarkValidatorNoStart = _lazy_import(globals(), 'BookmarkValidatorNoStart', 'aspose.words_foss.model.document.warningstrings', 'BookmarkValidatorNoStart')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    warn_unexpected = _lazy_import(globals(), 'warn_unexpected', 'aspose.words_foss.model.warnings.warningutil', 'warn_unexpected')


class BookmarkValidator:
    class DmlBookmarks:
        def __init__(self) -> None:
            self.__main_bookmarks: list[Node] = []
            self.__fallback_bookmarks: list[Node] = []

        def add_bookmark(self, node: Node, isFallbackBookmark: bool) -> None:
            if isFallbackBookmark:
                self.__fallback_bookmarks.append(node)
            else:
                self.__main_bookmarks.append(node)

        @property
        def fallback_bookmarks(self) -> list[Node]:
            return self.__fallback_bookmarks

        def get_preserved_main_bookmark_names(self) -> ISetGeneric[str]:
            result = CaseInsensitiveHashSet(len(self.__main_bookmarks) // 2)
            for bookmark in self.__main_bookmarks:
                bookmark_name = bookmark.name
                if result.contains(bookmark_name):
                    continue
                if bookmark.is_removed:
                    continue
                result.add(bookmark_name)
            return result

    def __init__(self, warningCallback: IWarningCallback, truncateNames: bool) -> None:
        self.__truncate_names: bool = truncateNames
        self.__warning_callback: IWarningCallback = warningCallback
        self.__validator_items_by_name: StringToObjDictionary[BookmarkValidatorItem] = StringToObjDictionary(False)
        self.__dml_bookmarks: dict[ShapeBase, BookmarkValidator.DmlBookmarks] = {}
        self.__dml_stack: list[ShapeBase] = []

    def get_bookmark_names(self) -> ISetGeneric[str]:
        return HashSetGeneric(self.__validator_items_by_name.keys)

    def get_current_dml(self) -> ShapeBase:
        return stackextension.top(self.__dml_stack)

    @staticmethod
    def is_bookmark_end_valid(validatorItem: BookmarkValidatorItem, bookmarkEnd: BookmarkEnd, bookmarkEndStoryType: StoryType) -> bool:
        if validatorItem is None:
            return False

        if not validatorItem.has_start_only:
            return False

        if validatorItem.bookmark_story_type != bookmarkEndStoryType:
            return False

        # WORDSNET-19516 Special case for Comment type. Both start and end bookmark nodes must be inside one Comment node.
        if bookmarkEndStoryType == StoryType.Comments:
            endComment = bookmarkEnd.get_ancestor(NodeType.Comment)
            startComment = validatorItem.bookmark_start.get_ancestor(NodeType.Comment)

            if endComment is not startComment:
                return False

        return True

    def is_need_trim_bookmark_name(self, bookmarkName: str) -> bool:
        return self.__truncate_names and (len(bookmarkName.encode("utf-16-le", "surrogatepass")) // 2 > Bookmark.MaxNameLength)

    def on_bookmark_end(self, bookmarkEnd: BookmarkEnd, storyType: StoryType) -> None:
        if self.is_need_trim_bookmark_name(bookmarkEnd.name):
            self.warn(WarningType.DataLoss, BookmarkValidatorTooLongName)
            units = bookmarkEnd.name.encode("utf-16-le", "surrogatepass")
            bookmarkEnd.set_name_internal(units[: 2 * Bookmark.MaxNameLength].decode("utf-16-le", "surrogatepass"))

        bookmark_item_key = BookmarkValidatorItem.get_key(bookmarkEnd)
        validator_item = self.__validator_items_by_name[bookmark_item_key]

        if self.is_bookmark_end_valid(validator_item, bookmarkEnd, storyType):
            # We seen bookmark start only and have not seen bookmark end yet, its great.
            validator_item.bookmark_end = bookmarkEnd
        else:
            # Either got end when have not seen start yet, get end second time or end is in different story.
            # Delete the extra bookmark node that we just found.
            bookmarkEnd.remove()

            self.warn(WarningType.DataLoss, BookmarkValidatorNoStart.format(bookmarkEnd.name))

    def on_bookmark_start(self, bookmarkStart: BookmarkStart, storyType: StoryType) -> None:
        if self.is_need_trim_bookmark_name(bookmarkStart.name):
            warn_unexpected(self.__warning_callback, BookmarkValidatorTooLongName)
            units = bookmarkStart.name.encode("utf-16-le", "surrogatepass")
            bookmarkStart.set_name_internal(units[: 2 * Bookmark.MaxNameLength].decode("utf-16-le", "surrogatepass"))

        bookmark_item_key = BookmarkValidatorItem.get_key(bookmarkStart)
        validator_item = self.__validator_items_by_name[bookmark_item_key]
        if validator_item is None:
            # A bookmark with this name is encountered for the first time, remember it.
            self.__validator_items_by_name.add(bookmark_item_key, BookmarkValidatorItem(bookmarkStart, storyType))
        else:
            if validator_item.has_start_only:
                # A bookmark with this name already exists.
                # Delete the extra bookmark node that we just found.
                bookmarkStart.remove()
            else:
                # A bookmark with this name already exists.
                # Delete the bookmark nodes that we found before.
                validator_item.bookmark_start.remove()
                validator_item.bookmark_end.remove()

                self.__validator_items_by_name[bookmark_item_key] = BookmarkValidatorItem(bookmarkStart, storyType)

            self.warn(WarningType.DataLoss, BookmarkValidatorDuplicateName.format(bookmarkStart.name))

    def on_document_end(self) -> None:
        for validator_item in self.__validator_items_by_name.values:
            if validator_item.has_start_only:
                self.warn(WarningType.DataLoss, BookmarkValidatorNoEnd.format(validator_item.bookmark_start.name))
                validator_item.bookmark_start.remove()

    def postpone_dml_fallback_bookmark(self, bookmarkNode: Node) -> bool:
        dml = self.get_current_dml()
        if dml is None:
            return False

        dml_bookmarks = self.__dml_bookmarks.get(dml)
        if dml_bookmarks is None:
            dml_bookmarks = BookmarkValidator.DmlBookmarks()
            self.__dml_bookmarks[dml] = dml_bookmarks

        is_fallback_bookmark = (dml.fallback_shape is not None) and bookmarkNode.is_ancestor_node(dml.fallback_shape)
        dml_bookmarks.add_bookmark(bookmarkNode, is_fallback_bookmark)

        return is_fallback_bookmark

    def visit_bookmark_end(self, bookmarkEnd: BookmarkEnd, storyType: StoryType) -> None:
        if self.postpone_dml_fallback_bookmark(bookmarkEnd):
            return

        self.on_bookmark_end(bookmarkEnd, storyType)

    def visit_bookmark_start(self, bookmarkStart: BookmarkStart, storyType: StoryType) -> None:
        if self.postpone_dml_fallback_bookmark(bookmarkStart):
            return

        self.on_bookmark_start(bookmarkStart, storyType)

    def visit_document_end(self) -> None:
        self.on_document_end()

        for dml_bookmarks in self.__dml_bookmarks.values():
            dml_fallback_validator = BookmarkValidator(self.__warning_callback, self.__truncate_names)

            preserved_names = dml_bookmarks.get_preserved_main_bookmark_names()
            for bookmark_node in dml_bookmarks.fallback_bookmarks:
                if not preserved_names.contains(bookmark_node.name):
                    bookmark_node.remove()
                    continue

                if bookmark_node.node_type == NodeType.BookmarkStart:
                    dml_fallback_validator.on_bookmark_start(bookmark_node, StoryType.MainText)
                else:
                    dml_fallback_validator.on_bookmark_end(bookmark_node, StoryType.MainText)

            dml_fallback_validator.on_document_end()

    def visit_drawing_ml_end(self, drawingML: ShapeBase) -> None:
        if drawingML is not self.get_current_dml():
            return

        self.__dml_stack.pop()

    def visit_drawing_ml_start(self, drawingML: ShapeBase) -> None:
        if drawingML.fallback_shape is None:
            return

        self.__dml_stack.append(drawingML)

    def warn(self, warningType: WarningType, description: str) -> None:
        if self.__warning_callback is not None:
            self.__warning_callback.warning(WarningInfo(warningType, WarningSource.Validator, description))