from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentry import ITocEntry
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.nullableint32 import NullableInt32
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange import LevelRange
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    BookmarkEnd = _lazy_import(globals(), 'BookmarkEnd', 'aspose.words_foss.model.bookmarks.bookmarkend', 'BookmarkEnd')
    BookmarkStart = _lazy_import(globals(), 'BookmarkStart', 'aspose.words_foss.model.bookmarks.bookmarkstart', 'BookmarkStart')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    LevelRange = _lazy_import(globals(), 'LevelRange', 'aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange', 'LevelRange')


class FieldTC(Field, IFieldCodeTokenInfoProvider, ITocEntry):
    TextArgumentIndex: int = 0
    TypeIdentifierSwitch: str = "\\f"
    __entry_level_switch: str = "\\l"
    __omit_page_number_switch: str = "\\n"

    def __init__(self, *args) -> None:
        super().__init__(*args)
        self.__level: int = 0
        self.__show_in_toc: bool = False
        self.__text_range: NodeRange | None = None

    @property
    def entry_level(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__entry_level_switch)

    @entry_level.setter
    def entry_level(self, value: str) -> None:
        self.field_code_cache.set_switch_as_int_32(self.__entry_level_switch, value)

    @property
    def entry_level_as_int_32(self) -> NullableInt32:
        return self.field_code_cache.get_switch_argument_as_int_32(self.__entry_level_switch)

    def get_document_outline_title(self) -> str:
        raise InvalidOperationException()

    def get_entry_range(self) -> NodeRange:
        if not self.__show_in_toc or self.text_range.is_empty:
            return None

        self.text_range.isolate()

        return self.text_range

    def get_label_range(self) -> NodeRange:
        return None

    def get_page_number(self) -> int:
        raise InvalidOperationException()

    def get_sequence_value(self, sequenceIdentifier: str) -> int:
        raise InvalidOperationException()

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName == self.__omit_page_number_switch:
            return FieldSwitchType.Flag
        if switchName == self.TypeIdentifierSwitch or switchName == self.__entry_level_switch:
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def has_bookmark(self) -> bool:
        return True

    @property
    def has_entry_level_switch(self) -> bool:
        return self.field_code_cache.has_switch(self.__entry_level_switch)

    def initialize(self, start: 'FieldStart', separator: FieldSeparator, end: FieldEnd) -> None:
        super().initialize(start, separator, end)
        self.parse()

    def insert_bookmark(self, bookmarkName: str) -> NodeRange:
        node_range = self.get_entry_range()
        if node_range is None:
            return None

        bookmark_start = BookmarkStart(self.fetch_document(), bookmarkName)
        start_node = node_range.start.node
        self.insert_node(bookmark_start, start_node, node_range.start.is_end)

        bookmark_end = BookmarkEnd(self.fetch_document(), bookmarkName)
        end_node = node_range.end.node
        self.insert_node(bookmark_end, end_node, not node_range.end.is_start)

        return Bookmark.get_node_range(bookmark_start, bookmark_end)

    @staticmethod
    def insert_node(newChild: Node, refChild: Node, insertAfter: bool) -> None:
        if insertAfter:
            refChild.insert_next(newChild)
        else:
            refChild.insert_previous(newChild)

    @property
    def is_in_field_code(self) -> bool:
        return False

    @property
    def is_linked_style_toc_entry(self) -> bool:
        return False

    @property
    def level(self) -> int:
        return self.__level

    @property
    def omit_page_number(self) -> bool:
        return self.field_code_cache.has_switch(self.__omit_page_number_switch)

    @omit_page_number.setter
    def omit_page_number(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__omit_page_number_switch, value)

    @property
    def paragraph(self) -> Paragraph:
        node_range = self.get_entry_range()
        if node_range is None:
            return None

        return node_range.start.node.get_ancestor(NodeType.Paragraph)

    def parse(self) -> None:
        text = self.field_code_cache.get_argument(self.TextArgumentIndex)
        # Set a flag indicating if the entry shows in TOC
        self.__show_in_toc = (text is not None) and (len(text.get_normalized_text()) > 0)

        # WORDSNET-22419 NullReferenceException occurs during UpdateFields.
        # Even if the entry does not show it TOC, the correct argument range is needed for document conversion.
        self.__text_range = self.field_code_cache.get_argument_range(self.TextArgumentIndex)

        # The level should be an integer number from 1 to 9.
        level = LevelRange.MinLevel
        if self.has_entry_level_switch:
            # TODO MS Word updates a TOC field with following error if a TC field level range switch is zero or negative or not a number:
            # Error! Not a valid heading level in TOC entry on page 1.
            level = self.entry_level_as_int_32.get_value_or_default(level)
            level = level if LevelRange.is_level_valid(level) else LevelRange.MinLevel

        self.__level = level

    @property
    def range(self) -> NodeRange:
        return self.text_range

    @property
    def text(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.TextArgumentIndex)

    @text.setter
    def text(self, value: str) -> None:
        self.field_code_cache.set_argument(self.TextArgumentIndex, value)

    @property
    def text_range(self) -> NodeRange:
        return self.__text_range

    @text_range.setter
    def text_range(self, value: NodeRange) -> None:
        self.__text_range = value

    @property
    def type_identifier(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.TypeIdentifierSwitch)

    @type_identifier.setter
    def type_identifier(self, value: str) -> None:
        self.field_code_cache.set_switch(self.TypeIdentifierSwitch, value)