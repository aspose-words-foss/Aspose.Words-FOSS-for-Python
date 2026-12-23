from __future__ import annotations
import unicodedata

from aspose.words_foss.model.formatting import fontattr
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentry import ITocEntry
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.outlinelevel import OutlineLevel
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.formatting import paraattr
    from aspose.foundation.common.nullableint32 import NullableInt32
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fields.numbering.fieldnumutil import FieldNumUtil
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.lists.listtrailingcharacter import ListTrailingCharacter
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.manipulation.nodetextcollector import NodeTextCollector
    from aspose.words_foss.model.nodes.manipulation.nodetextcollectoroptions import NodeTextCollectorOptions
    from aspose.words_foss.model.fields.fields.indexandtables.toc.paragraphtocentryinfo import ParagraphTocEntryInfo
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    NullableInt32 = _lazy_import(globals(), 'NullableInt32', 'aspose.foundation.common.nullableint32', 'NullableInt32')
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    BookmarkEnd = _lazy_import(globals(), 'BookmarkEnd', 'aspose.words_foss.model.bookmarks.bookmarkend', 'BookmarkEnd')
    BookmarkStart = _lazy_import(globals(), 'BookmarkStart', 'aspose.words_foss.model.bookmarks.bookmarkstart', 'BookmarkStart')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FieldNumUtil = _lazy_import(globals(), 'FieldNumUtil', 'aspose.words_foss.model.fields.fields.numbering.fieldnumutil', 'FieldNumUtil')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    ListTrailingCharacter = _lazy_import(globals(), 'ListTrailingCharacter', 'aspose.words_foss.model.lists.listtrailingcharacter', 'ListTrailingCharacter')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    NodeTextCollector = _lazy_import(globals(), 'NodeTextCollector', 'aspose.words_foss.model.nodes.manipulation.nodetextcollector', 'NodeTextCollector')
    NodeTextCollectorOptions = _lazy_import(globals(), 'NodeTextCollectorOptions', 'aspose.words_foss.model.nodes.manipulation.nodetextcollectoroptions', 'NodeTextCollectorOptions')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')


def _utf16_units(text: str) -> list[str]:
    # C# indexes and measures a string in UTF-16 code units.
    units: list[str] = []
    for c in text:
        code = ord(c)
        if code > 0xFFFF:
            code -= 0x10000
            units.append(chr(0xD800 + (code >> 10)))
            units.append(chr(0xDC00 + (code & 0x3FF)))
        else:
            units.append(c)
    return units


def _is_white_space(c: str) -> bool:
    # Mirrors char.IsWhiteSpace.
    if '\t' <= c <= '\r' or c == ' ' or c == '\x85' or c == '\xa0':
        return True
    return unicodedata.category(c) in ('Zs', 'Zl', 'Zp')


class ParagraphTocEntry(ITocEntry):
    __valid_char_not_found: int = -1
    __step_forward: int = 1
    __step_backward: int = -1
    __ignore_attribute_keys: list[int] = [fontattr.RsidRPr, fontattr.RsidR]

    def __init__(self, paragraph: Paragraph, entryInfo: ParagraphTocEntryInfo) -> None:
        self.__entry_range: NodeRange = None
        self.__is_entry_range_initialized: bool = False
        self.__paragraph: Paragraph = paragraph
        self.__level: int = entryInfo.level
        self.__is_linked_style_toc_entry: bool = entryInfo.is_linked_style_toc_entry
        self.__first_entry_node: Node = entryInfo.first_child
        self.__last_entry_node: Node = entryInfo.last_child
        if not entryInfo.is_empty_toc_entry:
            if self.__first_entry_node is None:
                self.__first_entry_node = paragraph.first_non_markup_descendant
            if self.__last_entry_node is None:
                self.__last_entry_node = paragraph.last_non_markup_descendant

    def clone_run_pr(self) -> RunPr:
        run_pr = attrcollectionextension.clone(
            self.__paragraph.list_label.get_expanded_run_pr(
                True, RunPrExpandFlags.Normal | RunPrExpandFlags.Revised))

        # We should not use revision identifiers from source paragraph.
        for key in ParagraphTocEntry.__ignore_attribute_keys:
            run_pr.remove(key)

        if self.__is_linked_style_toc_entry:
            character_style_istd = self.get_character_style_istd()
            if character_style_istd.has_value:
                run_pr.istd = character_style_istd.value

        return run_pr

    @property
    def document(self) -> Document:
        return self.__paragraph.fetch_document()

    def ensure_entry_range(self) -> None:
        if self.__is_entry_range_initialized:
            return

        self.__is_entry_range_initialized = True

        # Remove leading spaces and page breaks.
        start_node = self.trim_entry_left()

        # Remove trailing spaces and page breaks.
        end_node = self.trim_entry_right()

        if start_node is None or end_node is None:
            if not self.has_label_range:
                return

            if self.__paragraph.paragraph_break_font.hidden:
                return

            if (self.__paragraph.next_non_annotation_sibling is None
                    and self.__paragraph.parent_section.is_last_child
                    and not self.__paragraph.has_inline_nodes()):
                return

            self.__entry_range = NodeRange(self.__paragraph, self.__paragraph)
            return

        if not self.has_label_range and ParagraphTocEntry.is_empty_entry_range(start_node, end_node):
            return

        self.__entry_range = NodeRange(start_node, end_node)

    @staticmethod
    def find_valid_char(text: str, step: int) -> int:
        units = _utf16_units(text)
        if step == ParagraphTocEntry.__step_forward:
            current_position = 0
            end_position = len(units)
        elif step == ParagraphTocEntry.__step_backward:
            # start from the end
            current_position = len(units) - 1
            end_position = -1
        else:
            raise ArgumentException("step")

        is_valid_char_found = False
        while current_position != end_position:
            is_valid_char_found = ParagraphTocEntry.is_valid_char(units[current_position])

            if is_valid_char_found:
                # The found character position is in currentPosition.
                break
            current_position += step

        return current_position if is_valid_char_found else ParagraphTocEntry.__valid_char_not_found

    def get_character_style_istd(self) -> NullableInt32:
        inline = self.__first_entry_node if isinstance(self.__first_entry_node, Inline) else None
        if inline is None:
            return NullableInt32.Null

        run_pr = inline.run_pr
        if run_pr.contains_key(fontattr.Istd):
            return NullableInt32(int(run_pr[fontattr.Istd]))
        return NullableInt32.Null

    def get_document_outline_title(self) -> str:
        outline_level = OutlineLevel(
            self.__paragraph.fetch_para_attr(paraattr.OutlineLevel, RevisionsView.Final))
        if outline_level == OutlineLevel.BodyText:
            return None

        builder = StringBuilder()

        node_range = self.get_entry_range()
        if node_range is None:
            node_range = NodeRange.Void

        options = NodeTextCollectorOptions()
        options.allow_hidden_text = False
        options.allow_deleted_text = False
        options.is_field_result_mode = True

        range_text = NodeTextCollector.get_text(node_range, options).strip().replace('\x0b', ' ')

        if self.has_label_range:
            builder.append(self.__paragraph.list_label.label_string_final)

        if self.has_label_range and range_text:
            trailing = self.__paragraph.list_format.list_level_final.trailing_character
            if trailing == ListTrailingCharacter.Tab:
                builder.append(controlchar.Tab)
            elif trailing == ListTrailingCharacter.Space or trailing == ListTrailingCharacter.Nothing:
                builder.append(' ')
            else:
                raise ArgumentOutOfRangeException()

        builder.append(range_text)

        return builder.to_string()

    def get_entry_range(self) -> NodeRange:
        self.ensure_entry_range()
        return self.__entry_range

    def get_label_range(self) -> NodeRange:
        # WORDSNET-10937 Skip if list label is empty.
        if not self.has_label_range:
            return None

        label_run = Run(self.document, self.__paragraph.list_label.label_string_final.strip(), self.clone_run_pr())
        label_para = Paragraph(self.document)
        label_para.paragraph_format.style = self.__paragraph.get_paragraph_style(RevisionsView.Final)
        label_para.append_child(label_run)

        trailing = self.__paragraph.list_format.list_level_final.trailing_character
        if trailing == ListTrailingCharacter.Tab:
            trailing_character = controlchar.Tab
        elif trailing == ListTrailingCharacter.Space or trailing == ListTrailingCharacter.Nothing:
            trailing_character = controlchar.Space
        else:
            raise ArgumentOutOfRangeException()

        trailing_run = Run(self.document, trailing_character, self.clone_run_pr())
        label_para.append_child(trailing_run)

        return NodeRange(label_run, trailing_run)

    def get_page_number(self) -> int:
        raise InvalidOperationException()

    def get_sequence_value(self, sequenceIdentifier: str) -> int:
        raise InvalidOperationException()

    @property
    def has_bookmark(self) -> bool:
        return True

    @property
    def has_label_range(self) -> bool:
        return self.__paragraph.has_list_label_final

    def insert_bookmark(self, bookmarkName: str) -> NodeRange:
        node_range = self.get_entry_range()
        if node_range is None:
            return None

        bookmark_start = BookmarkStart(self.document, bookmarkName)
        bookmark_end = BookmarkEnd(self.document, bookmarkName)

        if node_range.start.node.node_type == NodeType.Paragraph:
            node_range.start.node.append_child(bookmark_start)
            node_range.start.node.append_child(bookmark_end)
        else:
            # WORDSNET-13419 Insert bookmark nodes to paragraph, like MS Word does.
            ParagraphTocEntry.insert_start_to_ancestor_paragraph(node_range.start.node, bookmark_start)
            ParagraphTocEntry.insert_end_to_ancestor_paragraph(node_range.end.node, bookmark_end)

        return Bookmark.get_node_range(bookmark_start, bookmark_end)

    @staticmethod
    def insert_end_to_ancestor_paragraph(refNode: Node, end: BookmarkEnd) -> None:
        if refNode.parent_node.node_type == NodeType.Paragraph:
            refNode.insert_next(end)
            return

        ParagraphTocEntry.insert_end_to_ancestor_paragraph(refNode.parent_node, end)

    @staticmethod
    def insert_start_to_ancestor_paragraph(refNode: Node, start: BookmarkStart) -> None:
        if refNode.parent_node.node_type == NodeType.Paragraph:
            refNode.insert_previous(start)
            return

        ParagraphTocEntry.insert_start_to_ancestor_paragraph(refNode.parent_node, start)

    @staticmethod
    def is_empty_entry_range(start: Node, end: Node) -> bool:
        if ParagraphTocEntry.trim_entry(ParagraphTocEntry.__step_forward, start, end, True) is None:
            return True

        if ParagraphTocEntry.trim_entry(ParagraphTocEntry.__step_backward, end, start, True) is None:
            return True

        return False

    @property
    def is_in_field_code(self) -> bool:
        return False

    @property
    def is_linked_style_toc_entry(self) -> bool:
        return self.__is_linked_style_toc_entry

    @staticmethod
    def is_valid_char(c: str) -> bool:
        if c == controlchar.PageBreakChar or c == controlchar.ColumnBreakChar:
            return False
        if c == controlchar.DefaultTextInputChar:
            return True
        return not _is_white_space(c)

    @property
    def level(self) -> int:
        return self.__level

    @staticmethod
    def need_stop_trim_entry(fieldChar: FieldChar, fieldCharCount: int) -> bool:
        return ((fieldCharCount == 0)
                and FieldNumUtil.is_field_num(fieldChar.field_type)
                and not fieldChar.is_hidden_or_deleted)

    @property
    def omit_page_number(self) -> bool:
        return False

    @property
    def paragraph(self) -> Paragraph:
        return self.__paragraph

    @staticmethod
    def split_run(run: Run, step: int, validCharPosition: int) -> None:
        # Split the run to insert a bookmark...
        if step == ParagraphTocEntry.__step_forward:
            # ...after leading spaces.
            run.split_before(validCharPosition)
        else:
            # .. or before trailing spaces.
            run.split_after(validCharPosition + 1)

    @staticmethod
    def trim_entry(step: int, firstEntryNode: Node, lastEntryNode: Node, skipSpecialChars: bool) -> Node:
        is_last_entry_node_processed = False
        current_node = firstEntryNode
        field_char_count = 0

        while current_node is not None and not is_last_entry_node_processed:
            # WORDSNET-6150 Field start and end are valid nodes for TOC entry's start or end.
            node_type = current_node.node_type
            if node_type == NodeType.FieldStart:
                if (step == ParagraphTocEntry.__step_forward
                        and ParagraphTocEntry.need_stop_trim_entry(current_node, field_char_count)):
                    return current_node

                field_char_count += 1
            elif node_type == NodeType.FieldSeparator:
                field_char_count -= 1
            elif node_type == NodeType.FieldEnd:
                if not current_node.has_separator:
                    if (step == ParagraphTocEntry.__step_backward
                            and ParagraphTocEntry.need_stop_trim_entry(current_node, field_char_count)):
                        return current_node

                    field_char_count -= 1
            elif node_type == NodeType.Run:
                # Skip field code.
                # Use not-equal check instead of more-than check as we can move backward.
                if field_char_count == 0:
                    run = current_node

                    # WORDSNET-20677 Deleted and hidden runs are skipped.
                    if not run.is_hidden_or_deleted:
                        valid_char_position = ParagraphTocEntry.find_valid_char(run.text, step)
                        if valid_char_position != ParagraphTocEntry.__valid_char_not_found:
                            # Split the run to insert a bookmark, if needed.
                            ParagraphTocEntry.split_run(run, step, valid_char_position)

                            # Split or not, a valid run is found.
                            return run
            elif node_type == NodeType.SpecialChar:
                if not skipSpecialChars and field_char_count == 0:
                    special_char = current_node
                    if not special_char.is_hidden_or_deleted and ParagraphTocEntry.is_valid_char(special_char.char):
                        return special_char
            elif node_type == NodeType.Shape or node_type == NodeType.GroupShape:
                # WORDSNET-7297 TOC entry can include Shape, GroupShape or DrawingML nodes at the beginning or end.
                if current_node.is_inline:
                    return current_node
            elif node_type == NodeType.OfficeMath:
                return current_node

            # Check if we are looking at the last TOC entry node.
            is_last_entry_node_processed = current_node is lastEntryNode

            if step == ParagraphTocEntry.__step_forward:
                current_node = current_node.next_non_markup_node_limited
            else:
                current_node = current_node.previous_non_markup_node_limited

        # If everything is skipped, no TOC entry is created.
        return None

    def trim_entry_left(self) -> Node:
        return ParagraphTocEntry.trim_entry(
            ParagraphTocEntry.__step_forward, self.__first_entry_node, self.__last_entry_node, False)

    def trim_entry_right(self) -> Node:
        # The order of the nodes passed to the method is correct: last, then first.
        return ParagraphTocEntry.trim_entry(
            ParagraphTocEntry.__step_backward, self.__last_entry_node, self.__first_entry_node, False)