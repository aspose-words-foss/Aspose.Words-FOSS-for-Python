from __future__ import annotations

import math
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from dotnet.collections import SortedList
    from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
    from aspose.words_foss.model.fields.fields.indexandtables.fieldrd import FieldRD
    from aspose.words_foss.model.fields.fields.numbering.fieldseq import FieldSeq
    from aspose.words_foss.model.fields.fields.numbering.fieldseqdataprovider import FieldSeqDataProvider
    from aspose.words_foss.model.fields.fields.indexandtables.fieldta import FieldTA
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.ifieldupdatedataprovider import IFieldUpdateDataProvider
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.fields.fields.indexandtables.toa.toaentry import ToaEntry
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    SortedList = _lazy_import(globals(), 'SortedList', 'dotnet.collections', 'SortedList')
    FieldIndexAndTablesUtil = _lazy_import(globals(), 'FieldIndexAndTablesUtil', 'aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil', 'FieldIndexAndTablesUtil')
    FieldSeqDataProvider = _lazy_import(globals(), 'FieldSeqDataProvider', 'aspose.words_foss.model.fields.fields.numbering.fieldseqdataprovider', 'FieldSeqDataProvider')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    ToaEntry = _lazy_import(globals(), 'ToaEntry', 'aspose.words_foss.model.fields.fields.indexandtables.toa.toaentry', 'ToaEntry')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class ToaEntryExtractor(FieldExtractor):
    def __init__(self, document: Document, entryCategory: str, bookmark: Bookmark, sequenceName: str, includeRefDocFields: bool, seqDataProvider: FieldSeqDataProvider) -> None:
        super().__init__()
        self.__entries = SortedList()
        self.__document = document
        self.__entry_category = entryCategory
        self.__bookmark = bookmark
        self.__sequence_name = sequenceName
        self.__seq_data_provider = seqDataProvider
        self.__is_bookmark_range_started = bookmark is None
        self.__include_ref_doc_fields = includeRefDocFields
        self.__last_field_seq_found = None
        self.__bookmark_sequence_numbers_cache = ToaEntryExtractor.BookmarkSequenceNumbersCache.build(document, sequenceName, seqDataProvider)

    class BookmarkSequenceNumbersCache(FieldExtractor):
        def __init__(self, sequenceName: str, seqDataProvider: FieldSeqDataProvider) -> None:
            super().__init__()
            self.__cache = StringToIntDictionary(False)
            self.__sequence_name = sequenceName
            self.__seq_data_provider = seqDataProvider
            self.__last_field_seq_found = None

        @staticmethod
        def build(document: Document, sequenceName: str, seqDataProvider: FieldSeqDataProvider) -> ToaEntryExtractor.BookmarkSequenceNumbersCache:
            if sequenceName is None:
                return None
            cache = ToaEntryExtractor.BookmarkSequenceNumbersCache(sequenceName, seqDataProvider)
            cache.extract(document)
            return cache

        def get_cached_sequence_number(self, bookmarkName: str) -> int:
            sequence_number = self.__cache[bookmarkName]
            return 0 if StringToIntDictionary.is_null_substitute(sequence_number) else sequence_number

        def on_field_extracted(self) -> None:
            if self.current_field_type != FieldType.FieldSequence:
                return
            field_seq = self.current_field
            if field_seq.sequence_identifier != self.__sequence_name:
                return
            self.__last_field_seq_found = field_seq

        def visit_bookmark_start(self, bookmarkStart: BookmarkStart) -> VisitorAction:
            sequence_number = ToaEntryExtractor.get_sequence_number(self.__sequence_name, self.__last_field_seq_found, self.__seq_data_provider)
            self.__cache[bookmarkStart.name] = sequence_number
            return super().visit_bookmark_start(bookmarkStart)

    def add_entry_page(self, entry: ToaEntry, field: FieldTA) -> None:
        is_bold = field.is_bold
        is_italic = field.is_italic

        if field.has_page_range_bookmark_name_switch:
            # FOSS
            entry.add_page_range_error(is_bold, is_italic, self.get_page_number(field), self.get_sequence_number())
        else:
            entry.add_single_page(is_bold, is_italic, self.get_page_number(field), self.get_sequence_number())

    @overload
    @staticmethod
    def extract_toa_entries(document: Document, entryCategory: str, bookmark: Bookmark, sequenceName: str, seqDataProvider: FieldSeqDataProvider, /) -> list[ToaEntry]: ...
    @overload
    @staticmethod
    def extract_toa_entries(document: Document, entryCategory: str, bookmark: Bookmark, sequenceName: str, includeRefDocFields: bool, seqDataProvider: FieldSeqDataProvider, /) -> SortedList[str, ToaEntry]: ...
    @staticmethod
    def extract_toa_entries(document: Document, entryCategory: str, bookmark: Bookmark, sequenceName: str, seqDataProvider: FieldSeqDataProvider | bool, seqDataProvider_6: FieldSeqDataProvider = ..., /) -> list[ToaEntry] | SortedList[str, ToaEntry]:
        if isinstance(seqDataProvider, bool):
            extractor = ToaEntryExtractor(document, entryCategory, bookmark, sequenceName, seqDataProvider, seqDataProvider_6)
            extractor.extract(document)
            return extractor.__entries
        extractor = ToaEntryExtractor(document, entryCategory, bookmark, sequenceName, True, seqDataProvider)
        extractor.extract(document)
        return extractor.__entries.values

    def get_or_create_toa_entry(self, entryTitle: str, field: FieldTA) -> ToaEntry:
        entry = dictionaryextension.get_value_or_null(self.__entries, entryTitle)
        if entry is None:
            entry = ToaEntry(field.long_citation_range)
            self.__entries[entryTitle] = entry
        return entry

    def get_page_number(self, field: FieldTA) -> int:
        # FOSS
        return 0

    @overload
    def get_sequence_number(self) -> int: ...
    @overload
    def get_sequence_number(sequenceName: str, lastFieldSeqFound: FieldSeq, seqDataProvider: IFieldUpdateDataProvider, /) -> int: ...
    @overload
    def get_sequence_number(self, bookmarkName: str, /) -> int: ...
    def get_sequence_number(self, sequenceName: str = ..., lastFieldSeqFound: FieldSeq = ..., seqDataProvider: IFieldUpdateDataProvider = ..., /) -> int:
        if not isinstance(self, ToaEntryExtractor):
            # The static overload: its three arguments arrive in self, sequenceName and lastFieldSeqFound.
            sequence_name = self
            last_field_seq_found = sequenceName
            seq_data_provider = lastFieldSeqFound
            if sequence_name is None:
                return ToaEntry.NullSequenceNumber
            if last_field_seq_found is None:
                return 0
            constant = seq_data_provider.get_value(last_field_seq_found)
            if constant is None:
                return 0
            value = constant.value_double
            if math.isnan(value):
                return 0
            if value >= 2147483647:
                return 2147483647
            if value <= -2147483648:
                return -2147483648
            return int(value)

        if sequenceName is ...:
            return ToaEntryExtractor.get_sequence_number(self.__sequence_name, self.__last_field_seq_found, self.__seq_data_provider)

        if self.__bookmark_sequence_numbers_cache is None:
            return ToaEntry.NullSequenceNumber

        return self.__bookmark_sequence_numbers_cache.get_cached_sequence_number(sequenceName)

    def is_bookmark_range_end(self, node: Node) -> bool:
        return self.__bookmark is not None and node is self.__bookmark.bookmark_end

    def is_bookmark_range_start(self, node: Node) -> bool:
        return self.__bookmark is not None and node is self.__bookmark.bookmark_start

    def on_field_extracted(self) -> None:
        field_type = self.current_field_type
        if field_type == FieldType.FieldTOAEntry:
            self.process_field_ta(self.current_field)
        elif field_type == FieldType.FieldSequence:
            self.process_field_sequence(self.current_field)
        elif field_type == FieldType.FieldRefDoc:
            self.process_field_rd(self.current_field)

    def process_field_rd(self, field: FieldRD) -> None:
        if not self.__include_ref_doc_fields:
            return

        reference_document = FieldIndexAndTablesUtil.open_ref_document(field)
        if reference_document is None:
            return

        seq_data_provider = FieldSeqDataProvider(reference_document) if self.__seq_data_provider is not None else None
        entries = ToaEntryExtractor.extract_toa_entries(reference_document, self.__entry_category, None, self.__sequence_name, False, seq_data_provider)

        if entries.count == 0:
            return

        for pair in entries:
            entry = dictionaryextension.get_value_or_null(self.__entries, pair.key)

            if entry is None:
                self.__entries[pair.key] = pair.value
            else:
                entry.copy_from(pair.value)

    def process_field_sequence(self, field: FieldSeq) -> None:
        if self.__sequence_name is None:
            return

        if field.sequence_identifier != self.__sequence_name:
            return

        self.__last_field_seq_found = field

    def process_field_ta(self, field: FieldTA) -> None:
        if not self.__is_bookmark_range_started:
            return

        entry_title = field.long_citation
        if not entry_title:
            return

        if field.entry_category != self.__entry_category:
            return

        entry = self.get_or_create_toa_entry(entry_title, field)

        self.add_entry_page(entry, field)

    def visit_bookmark_end(self, bookmarkEnd: BookmarkEnd) -> VisitorAction:
        return VisitorAction.Stop if self.is_bookmark_range_end(bookmarkEnd) else VisitorAction.Continue

    def visit_bookmark_start(self, bookmarkStart: BookmarkStart) -> VisitorAction:
        self.__is_bookmark_range_started = self.__is_bookmark_range_started or self.is_bookmark_range_start(bookmarkStart)

        return VisitorAction.Continue