from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentry import ITocEntry
from aspose.words_foss.model.text.run import Run
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.lists.listlabelutil import ListLabelUtil
    from aspose.words_foss.model.lists.listnumberstate import ListNumberState
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.formatting import paraattr
else:
    BookmarkEnd = _lazy_import(globals(), 'BookmarkEnd', 'aspose.words_foss.model.bookmarks.bookmarkend', 'BookmarkEnd')
    BookmarkStart = _lazy_import(globals(), 'BookmarkStart', 'aspose.words_foss.model.bookmarks.bookmarkstart', 'BookmarkStart')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ListLabelUtil = _lazy_import(globals(), 'ListLabelUtil', 'aspose.words_foss.model.lists.listlabelutil', 'ListLabelUtil')
    ListNumberState = _lazy_import(globals(), 'ListNumberState', 'aspose.words_foss.model.lists.listnumberstate', 'ListNumberState')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.text.paragraph import Paragraph


class HiddenParagraphTocEntry(ITocEntry):
    def __init__(self, paragraph: Paragraph, level: int) -> None:
        self.__paragraph = paragraph
        self.__level = level

    @property
    def document(self) -> Document:
        return self.__paragraph.fetch_document()

    def get_document_outline_title(self) -> str:
        return self.get_paragraph_list_label()

    def get_label_range(self) -> NodeRange:
        run = Run(self.document, self.get_paragraph_list_label())
        return NodeRange(run, run)

    def get_page_number(self) -> int:
        raise InvalidOperationException()

    def get_paragraph_list_label(self) -> str:
        list_id = int(self.__paragraph.fetch_para_attr(paraattr.ListId))
        list_level = int(self.__paragraph.fetch_para_attr(paraattr.ListLevel))
        list_ = self.__paragraph.document.lists.fetch_list_by_list_id(list_id)
        number_state = ListNumberState(list_)
        number_state.next_item(list_, list_level)
        return ListLabelUtil.build_full_list_label(number_state, None, None)

    def get_sequence_value(self, sequenceIdentifier: str) -> int:
        raise InvalidOperationException()

    @property
    def has_bookmark(self) -> bool:
        return True

    def insert_bookmark(self, bookmarkName: str) -> NodeRange:
        bookmark_start = BookmarkStart(self.document, bookmarkName)
        bookmark_end = BookmarkEnd(self.document, bookmarkName)
        self.__paragraph.append_child(bookmark_start)
        self.__paragraph.append_child(bookmark_end)
        return NodeRange.Void

    @property
    def is_in_field_code(self) -> bool:
        return True

    @property
    def is_linked_style_toc_entry(self) -> bool:
        return False

    @property
    def level(self) -> int:
        return self.__level

    @property
    def omit_page_number(self) -> bool:
        return False

    @property
    def paragraph(self) -> Paragraph:
        return self.__paragraph