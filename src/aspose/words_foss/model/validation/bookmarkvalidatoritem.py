from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.bookmarks.ibookmarknode import IBookmarkNode
    from aspose.words_foss.model.sections.storytype import StoryType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class BookmarkValidatorItem:
    def __init__(self, start: BookmarkStart, storyType: StoryType) -> None:

        self.__bookmark_start = start
        self.__bookmark_story_type = storyType
        self.__bookmark_end = None

    @property
    def bookmark_end(self) -> BookmarkEnd:
        return self.__bookmark_end

    @bookmark_end.setter
    def bookmark_end(self, value: BookmarkEnd) -> None:
        self.__bookmark_end = value

    @property
    def bookmark_start(self) -> BookmarkStart:
        return self.__bookmark_start

    @property
    def bookmark_story_type(self) -> StoryType:
        return self.__bookmark_story_type

    @staticmethod
    def get_key(bookmarkNode: IBookmarkNode) -> str:
        from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument


        bookmark = bookmarkNode
        glossary = bookmark.document
        if not isinstance(glossary, GlossaryDocument):
            return bookmarkNode.name

        building_block = bookmark.get_ancestor(NodeType.BuildingBlock)
        building_block_id = str(hash(building_block)) if building_block is not None else ''

        key_pattern = '{0};{1}'

        if stringutil.has_chars(building_block_id):
            return key_pattern.format(building_block_id, bookmarkNode.name)
        return bookmarkNode.name

    @property
    def has_start_only(self) -> bool:
        if self.__bookmark_end is not None:
            return False

        # WORDSNET-16397 Check BookmarkStart is not removed.
        if self.__bookmark_start.parent_node is None:
            return False

        return True