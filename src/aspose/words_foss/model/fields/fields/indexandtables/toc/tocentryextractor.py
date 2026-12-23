from __future__ import annotations
from aspose.words_foss.model.fields.fields.indexandtables.toc.tocentryextractor_partial_part_1 import TocEntryExtractor_partial_part_1
from aspose.words_foss.model.fields.fields.indexandtables.toc.tocentryextractor_partial_part_2 import TocEntryExtractor_partial_part_2
import re
from typing import TYPE_CHECKING

from aspose.foundation.base.lazy import Lazy
from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')

if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.fields.numbering.fieldseq import FieldSeq
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentry import ITocEntry
    from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentryextractoroptions import ITocEntryExtractorOptions
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraph import Paragraph


class TocEntryExtractor(TocEntryExtractor_partial_part_1, TocEntryExtractor_partial_part_2, FieldExtractor):
    __regex_pattern: str = r"\s"
    __white_spaces_regex: re.Pattern[str] = re.compile(__regex_pattern)

    def __init__(self, tocEntryExtractorOptions: 'ITocEntryExtractorOptions') -> None:
        from aspose.words_foss.model.fields.fieldcharcounter import FieldCharCounter
        from aspose.words_foss.model.fields.fieldcharcounteroptions import FieldCharCounterOptions
        FieldExtractor.__init__(self)
        self.__toc_entry_extractor_options: 'ITocEntryExtractorOptions' = tocEntryExtractorOptions
        self.__range_bookmark: 'Bookmark' = None
        self.__toc_entries: 'list[ITocEntry]' = []
        self.__field_char_counter: 'FieldCharCounter' = FieldCharCounter(FieldCharCounterOptions.SafeMode)
        self.__is_bookmark_range_started: bool = False
        self.__last_paragraph: 'Paragraph' = None
        self.__table_of_figures_label: str = None
        self.__captionless_table_of_figures_label: str = None

        if self.__toc_entry_extractor_options.is_bookmark_range_specified:
            # Remember the bookmark, it is used many times.
            self.__range_bookmark = self.__toc_entry_extractor_options.get_range_bookmark()
        else:
            # Consider the bookmark range started.
            self.__is_bookmark_range_started = True

    @staticmethod
    def adjust_table_of_figures_label(label: str) -> str:
        if not label:
            return ""
        return TocEntryExtractor.__white_spaces_regex.sub("_", label)

    @property
    def captionless_table_of_figures_label(self) -> str:
        if self.__captionless_table_of_figures_label is None:
            self.__captionless_table_of_figures_label = TocEntryExtractor.adjust_table_of_figures_label(
                self.__toc_entry_extractor_options.captionless_table_of_figures_label)
        return self.__captionless_table_of_figures_label

    def is_bookmark_range_end(self, node: 'Node') -> bool:
        if self.__range_bookmark is None:
            return False
        return node is self.__range_bookmark.bookmark_end

    def is_bookmark_range_start(self, node: 'Node') -> bool:
        if self.__range_bookmark is None:
            return False
        return node is self.__range_bookmark.bookmark_start

    @property
    def is_inside_field_code(self) -> bool:
        return self.__field_char_counter.is_in_field_code

    def is_table_of_figures_entry(self, field: 'FieldSeq') -> bool:
        # WORDSNET-18448 Skip hidden and preceding numbers
        if field.hide_field_result or field.insert_closest_preceding_number:
            return False

        if stringutil.equals_ignore_case(field.sequence_identifier, self.table_of_figures_label):
            return True

        if stringutil.equals_ignore_case(field.sequence_identifier, self.captionless_table_of_figures_label):
            return True

        return False

    @property
    def table_of_figures_label(self) -> str:
        if self.__table_of_figures_label is None:
            self.__table_of_figures_label = TocEntryExtractor.adjust_table_of_figures_label(
                self.__toc_entry_extractor_options.table_of_figures_label)
        return self.__table_of_figures_label

    def visit_bookmark_end(self, bookmarkEnd: 'BookmarkEnd') -> VisitorAction:
        return VisitorAction.Stop if self.is_bookmark_range_end(bookmarkEnd) else VisitorAction.Continue

    def visit_bookmark_start(self, bookmarkStart: 'BookmarkStart') -> VisitorAction:
        self.__is_bookmark_range_started = self.__is_bookmark_range_started or self.is_bookmark_range_start(bookmarkStart)
        return VisitorAction.Continue

    def visit_field_end(self, fieldEnd: 'FieldEnd') -> VisitorAction:
        self.__field_char_counter.visit_node(fieldEnd)
        return FieldExtractor.visit_field_end(self, fieldEnd)

    def visit_field_separator(self, fieldSeparator: 'FieldSeparator') -> VisitorAction:
        self.__field_char_counter.visit_node(fieldSeparator)
        return FieldExtractor.visit_field_separator(self, fieldSeparator)

    def visit_field_start(self, fieldStart: 'FieldStart') -> VisitorAction:
        self.__field_char_counter.visit_node(fieldStart)
        return FieldExtractor.visit_field_start(self, fieldStart)

    class LazyFieldSeqValueEvaluator(Lazy):
        def __init__(self, document: 'Document') -> None:
            Lazy.__init__(self)
            self.__document: 'Document' = document

        def init_value(self) -> 'FieldSeqValueEvaluator':
            from aspose.words_foss.model.bookmarks.bookmarkcache import BookmarkCache
            from aspose.words_foss.model.fields.fields.numbering.fieldseqvalueevaluator import FieldSeqValueEvaluator
            return FieldSeqValueEvaluator(self.__document, BookmarkCache(self.__document))