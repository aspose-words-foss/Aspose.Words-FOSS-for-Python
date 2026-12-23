from __future__ import annotations

from enum import IntFlag

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.common.nullableint32 import NullableInt32
    from aspose.words_foss.model.bookmarks.bookmarkcache import BookmarkCache
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.fields.fields.numbering.fieldseq import FieldSeq
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.expressions.constants.int32constant import Int32Constant
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    NullableInt32 = _lazy_import(globals(), 'NullableInt32', 'aspose.foundation.common.nullableint32', 'NullableInt32')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    Int32Constant = _lazy_import(globals(), 'Int32Constant', 'aspose.words_foss.model.fields.expressions.constants.int32constant', 'Int32Constant')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class FieldSeqValueEvaluator(FieldExtractor):
    class ParagraphStyles(IntFlag):
        None_ = 0
        Heading1 = 1
        Heading2 = 2
        Heading3 = 4
        Heading4 = 8
        Heading5 = 16
        Heading6 = 32
        Heading7 = 64
        Heading8 = 128
        Heading9 = 256

    class BookmarkNamesFinder(FieldExtractor):
        def __init__(self, bookmarkCache: BookmarkCache) -> None:
            super().__init__(FieldType.FieldSequence)
            self.__bookmark_names: StringToIntDictionary = StringToIntDictionary(False)
            self.__bookmark_cache: BookmarkCache = bookmarkCache

        @staticmethod
        def find_bookmark_names(document: Document, bookmarkCache: BookmarkCache) -> StringToIntDictionary:
            finder = FieldSeqValueEvaluator.BookmarkNamesFinder(bookmarkCache)
            finder.extract(document)
            return finder.__bookmark_names

        def on_field_extracted(self) -> None:
            field = self.current_field

            if not field.has_bookmark_name:
                return

            if field.is_error(self.__bookmark_cache):
                return

            self.__bookmark_names[field.bookmark_name] = 0

    class SequenceState:
        def __init__(self) -> None:
            self.__met_paragraph_styles: FieldSeqValueEvaluator.ParagraphStyles = (
                FieldSeqValueEvaluator.ParagraphStyles.None_
            )
            self.__current_value: int = 0

        @property
        def current_value(self) -> int:
            return self.__current_value

        @current_value.setter
        def current_value(self, value: int) -> None:
            self.__current_value = value

        def get_next_value(self, field: FieldSeq) -> int:
            # Reset the sequence with the specified number, if switch presents.
            if field.has_reset_number_switch:
                reset_number = field.reset_number_as_int_32.get_value_or_default()
                return abs(reset_number)

            # Reset the sequence depending on the specified paragraph heading level, if present.
            if (self.__met_paragraph_styles != FieldSeqValueEvaluator.ParagraphStyles.None_) and field.has_reset_heading_level_switch:
                reset_heading_level = field.reset_heading_level_as_int_32.get_value_or_default()
                reset_paragraph_style = self.get_paragraph_style(reset_heading_level)
                if reset_paragraph_style != FieldSeqValueEvaluator.ParagraphStyles.None_:
                    # Combination of all paragraph styles which are less or equal to the specified one.
                    reset_paragraph_styles = (reset_paragraph_style - 1) | reset_paragraph_style
                    if (self.__met_paragraph_styles & reset_paragraph_styles) != 0:
                        return 1

            return self.current_value if field.insert_closest_preceding_number else self.current_value + 1

        @staticmethod
        def get_paragraph_style(istd: int) -> FieldSeqValueEvaluator.ParagraphStyles:
            if istd == styleindex.Heading1:
                return FieldSeqValueEvaluator.ParagraphStyles.Heading1
            if istd == styleindex.Heading2:
                return FieldSeqValueEvaluator.ParagraphStyles.Heading2
            if istd == styleindex.Heading3:
                return FieldSeqValueEvaluator.ParagraphStyles.Heading3
            if istd == styleindex.Heading4:
                return FieldSeqValueEvaluator.ParagraphStyles.Heading4
            if istd == styleindex.Heading5:
                return FieldSeqValueEvaluator.ParagraphStyles.Heading5
            if istd == styleindex.Heading6:
                return FieldSeqValueEvaluator.ParagraphStyles.Heading6
            if istd == styleindex.Heading7:
                return FieldSeqValueEvaluator.ParagraphStyles.Heading7
            if istd == styleindex.Heading8:
                return FieldSeqValueEvaluator.ParagraphStyles.Heading8
            if istd == styleindex.Heading9:
                return FieldSeqValueEvaluator.ParagraphStyles.Heading9
            return FieldSeqValueEvaluator.ParagraphStyles.None_

        def process_field_entry(self, field: FieldSeq) -> None:
            self.current_value = self.get_next_value(field)
            self.__met_paragraph_styles = FieldSeqValueEvaluator.ParagraphStyles.None_

        def process_paragraph_entry(self, paragraph: Paragraph) -> None:
            self.__met_paragraph_styles |= self.get_paragraph_style(paragraph.para_pr.istd)

    __invalid_int_32_value: int = -1

    def __init__(self, document: Document, bookmarkCache: BookmarkCache) -> None:
        super().__init__(FieldType.FieldSequence)
        self.__bookmark_cache: BookmarkCache = bookmarkCache
        self.__sequence_items: list[FieldSeq] = []
        self.__sequence_item_values: dict[FieldStart, int] = {}

        # Step 1. Collecting of cross-reference bookmarks for SEQ.
        self.__bookmark_sequence_ends: StringToIntDictionary = (
            FieldSeqValueEvaluator.BookmarkNamesFinder.find_bookmark_names(document, bookmarkCache)
        )

        # Step 2. Evaluating of sequence values considering collected bookmark names.
        self.evaluate_sequence_item_values(document)

    @property
    def last_sequence_item_index(self) -> int:
        return len(self.__sequence_items) - 1

    def add_sequence_bookmark(self, bookmarkName: str) -> None:
        end_index = self.__bookmark_sequence_ends[bookmarkName]
        if not StringToIntDictionary.is_null_substitute(end_index):
            return

        bookmark = self.__bookmark_cache[bookmarkName]

        end_index = self.get_closest_sequence_item_index(bookmark.bookmark_end, self.last_sequence_item_index)

        self.__bookmark_sequence_ends[bookmarkName] = end_index

    def evaluate_sequence_item_values(self, document: Node) -> None:
        self.__sequence_states: StringToObjDictionary[FieldSeqValueEvaluator.SequenceState] = StringToObjDictionary(False)
        self.extract(document)
        self.__sequence_states = None

    def get_body_field_value(self, field: FieldSeq) -> Int32Constant:
        if field.has_bookmark_name:
            nullable_value = self.get_bookmark_sequence_value(field.bookmark_name, field.sequence_identifier)
            if not nullable_value.has_value:
                return None

            value = nullable_value.value
        else:
            value = self.get_sequence_value(field.start)

        return self.get_int_32_constant(value)

    def get_bookmark_sequence_value(self, bookmarkName: str, sequenceIdentifier: str) -> NullableInt32:
        end_index = self.__bookmark_sequence_ends[bookmarkName]
        if StringToIntDictionary.is_null_substitute(end_index):
            return NullableInt32.Null

        # SEQ fields use a sequence value corresponding to a bookmark end.
        value = self.get_int_32_value(end_index, sequenceIdentifier)
        return NullableInt32(value)

    def get_closest_sequence_item_index(self, node: Node, from_: int) -> int:
        for i in range(min(from_, self.last_sequence_item_index), -1, -1):
            if Node.node_a_is_above_node_b(self.__sequence_items[i].end, node):
                return i

        return -1

    def get_header_footer_field_value(self, field: FieldSeq) -> Int32Constant:
        # Resolving a SEQ field in a header/footer needs the laid-out pages, which are not available here.
        # Fall back to 0, the value the original code returned when no matching SEQ field was found on the page.
        return Int32Constant(0)

    @staticmethod
    def get_int_32_constant(value: int) -> Int32Constant:

        return Int32Constant(value)

    def get_int_32_value(self, startIndex: int, sequenceName: str) -> int:
        for index in range(startIndex, -1, -1):
            field = self.__sequence_items[index]
            if stringutil.equals_ignore_case(field.sequence_identifier, sequenceName):
                value = self.get_sequence_value(field.start)

                return value

        # A reference to a sequence is met before initialization of this sequence.
        # Return zero in this case as MS Word does.
        return 0

    def get_sequence_value(self, fieldStart: FieldStart) -> int:
        return dictionaryextension.get_value_or_default(
            self.__sequence_item_values, fieldStart, self.__invalid_int_32_value
        )

    def get_value(self, field: FieldSeq) -> Int32Constant:
        if field.is_error(self.__bookmark_cache):
            return None

        if field.is_in_header_footer:
            return self.get_header_footer_field_value(field)
        return self.get_body_field_value(field)

    def on_field_extracted(self) -> None:
        field = self.current_field

        if field.has_bookmark_name or field.is_error(self.__bookmark_cache):
            return

        # 1. Retrieve current sequence state. Initialize if not found.
        sequence_state = self.__sequence_states[field.sequence_identifier]
        if sequence_state is None:
            sequence_state = FieldSeqValueEvaluator.SequenceState()
            self.__sequence_states[field.sequence_identifier] = sequence_state

        # 2. Change the state according to the field's switches.
        sequence_state.process_field_entry(field)

        # 3. Save current sequence value for the field.
        self.__sequence_item_values[field.start] = sequence_state.current_value

        # 4. Remember the field as a sequence item if needed.
        if self.__sequence_items is not None:
            self.__sequence_items.append(field)

    def visit_bookmark_end(self, bookmarkEnd: BookmarkEnd) -> VisitorAction:
        # Remember bookmark end if needed.
        if self.__bookmark_sequence_ends.contains_key(bookmarkEnd.name):
            self.__bookmark_sequence_ends[bookmarkEnd.name] = self.last_sequence_item_index

        return VisitorAction.Continue

    def visit_paragraph_start(self, paragraph: Paragraph) -> VisitorAction:
        # Notify all of the initialized sequences about the paragraph entry met.
        for sequence_state in self.__sequence_states.values:
            sequence_state.process_paragraph_entry(paragraph)

        return VisitorAction.Continue