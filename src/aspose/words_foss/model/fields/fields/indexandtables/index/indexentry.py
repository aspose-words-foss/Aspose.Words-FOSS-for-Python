from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation.base import debug
from dotnet.collections import IComparer
from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
from aspose.words_foss.model.fields.fields.indexandtables.index.fieldxetextargumentdecodernodemodifier import FieldXETextArgumentDecoderNodeModifier
from aspose.words_foss.model.fields.fields.indexandtables.index.indexentry_partial_part_1 import IndexEntry_partial_part_1
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.stringordinalcomparer import StringOrdinalComparer
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from dotnet.collections import SortedList
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CompareOptions
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.fields.fieldcode.fieldcodexe import FieldCodeXE
    from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.fields.indexandtables.index.indexentrypagenumberinfo import IndexEntryPageNumberInfo
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.navigation.nodemodifierapplier import NodeModifierApplier
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringOrdinalComparer = _lazy_import(globals(), 'StringOrdinalComparer', 'aspose.foundation.base.stringordinalcomparer', 'StringOrdinalComparer')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    SortedList = _lazy_import(globals(), 'SortedList', 'dotnet.collections', 'SortedList')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CompareOptions = _lazy_import(globals(), 'CompareOptions', 'dotnet.globalization', 'CompareOptions')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    FieldCodeXE = _lazy_import(globals(), 'FieldCodeXE', 'aspose.words_foss.model.fields.fieldcode.fieldcodexe', 'FieldCodeXE')
    FieldIndexAndTablesUtil = _lazy_import(globals(), 'FieldIndexAndTablesUtil', 'aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil', 'FieldIndexAndTablesUtil')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    IndexEntryPageNumberInfo = _lazy_import(globals(), 'IndexEntryPageNumberInfo', 'aspose.words_foss.model.fields.fields.indexandtables.index.indexentrypagenumberinfo', 'IndexEntryPageNumberInfo')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    NodeModifierApplier = _lazy_import(globals(), 'NodeModifierApplier', 'aspose.words_foss.model.nodes.navigation.nodemodifierapplier', 'NodeModifierApplier')

if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.fields.fieldcode.fieldcodeindex import FieldCodeIndex
    from aspose.words_foss.model.fields.fields.indexandtables.fieldrd import FieldRD
    from aspose.words_foss.model.fields.fields.numbering.fieldseq import FieldSeq
    from aspose.words_foss.model.fields.fields.numbering.fieldseqdataprovider import FieldSeqDataProvider
    from aspose.words_foss.model.fields.fields.indexandtables.fieldxe import FieldXE
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.fields.fieldcode.strings.richchar import RichChar
    from aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder import RichStringBuilder
    from aspose.words_foss.model.document.visitoraction import VisitorAction


class IndexEntry(IndexEntry_partial_part_1):
    SubentrySeparator: str = ':'
    MinSubentryLevel: int = 1
    __max_subentry_level: int = 7

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, refFieldCode: FieldCodeXE, nodeRange: NodeRange, /) -> None: ...
    def __init__(self, refFieldCode: FieldCodeXE = ..., nodeRange: NodeRange = ..., /) -> None:
        self.__subentries = None
        self.__page_number_infos = None
        self.__has_page_number_replacements = False
        self.__ref_field_code = None if refFieldCode is ... else refFieldCode
        self.__node_range = None if nodeRange is ... else nodeRange

    def add_page_number_info(self, field: FieldXE, fieldCode: FieldCodeXE, lastFieldSeq: FieldSeq, bookmarkSequencesCache: IndexEntry.BookmarkSequencesCache, fieldSeqDataProvider: FieldSeqDataProvider) -> None:
        # Create on the first demand.
        if not self.has_page_number_infos:
            self.__page_number_infos = []
        page = IndexEntry.build_page_number_info(field, fieldCode, lastFieldSeq, bookmarkSequencesCache, fieldSeqDataProvider)
        self.__page_number_infos.append(page)
        if fieldCode.has_page_number_replacement:
            self.has_page_number_replacements = True

    @staticmethod
    def build_page_number_info(field: FieldXE, fieldCode: FieldCodeXE, lastFieldSeq: FieldSeq, bookmarkSequencesCache: IndexEntry.BookmarkSequencesCache, fieldSeqDataProvider: FieldSeqDataProvider) -> IndexEntryPageNumberInfo:
        # FOSS: page numbers cannot be calculated without the layout engine; the neutral page number 0 is used.
        return IndexEntryPageNumberInfo(
            0,
            IndexEntryPageNumberInfo.InvalidPageNumber,
            lastFieldSeq,
            None,
            fieldCode,
            field,
            fieldSeqDataProvider)

    def get_or_create_subentry(self, subentryText: str, refFieldCode: FieldCodeXE, range: NodeRange) -> IndexEntry:
        subentry = None
        if self.has_subentries:
            # Get an existing subentry.
            subentry = dictionaryextension.get_value_or_null(self.__subentries, subentryText)
        else:
            # Create on the first demand.
            self.__subentries = SortedList(IndexEntry.IndexEntryTextComparer.Instance)

        if subentry is None:
            # Subentry is not found. Create a new one and remember it.
            subentry = IndexEntry(refFieldCode, range)
            self.__subentries[subentryText] = subentry

        return subentry

    @property
    def has_page_number_infos(self) -> bool:
        return self.__page_number_infos is not None

    @property
    def has_page_number_replacements(self) -> bool:
        return self.__has_page_number_replacements

    @has_page_number_replacements.setter
    def has_page_number_replacements(self, value: bool) -> None:
        self.__has_page_number_replacements = value

    @property
    def has_subentries(self) -> bool:
        return self.__subentries is not None

    @property
    def node_range(self) -> NodeRange:
        return self.__node_range

    @property
    def ref_field_code(self) -> FieldCodeXE:
        return self.__ref_field_code

    class BookmarkSequencesCache(FieldExtractor):
        def __init__(self, sequenceName: str) -> None:
            super().__init__()
            self.__start_cache = StringToObjDictionary(False)
            self.__end_cache = StringToObjDictionary(False)
            self.__sequence_name = sequenceName
            self.__last_field_seq_found = None

        @overload
        @staticmethod
        def build(node: Node, sequenceName: str, /) -> IndexEntry.BookmarkSequencesCache: ...
        @overload
        @staticmethod
        def build(range: NodeRange, sequenceName: str, /) -> IndexEntry.BookmarkSequencesCache: ...
        @staticmethod
        def build(node: Node | NodeRange, sequenceName: str, /) -> IndexEntry.BookmarkSequencesCache:
            if sequenceName is None:
                return None
            cache = IndexEntry.BookmarkSequencesCache(sequenceName)
            cache.extract(node)
            return cache

        def get_cached_end_sequence(self, bookmarkName: str) -> FieldSeq:
            return self.__end_cache[bookmarkName]

        def get_cached_start_sequence(self, bookmarkName: str) -> FieldSeq:
            return self.__start_cache[bookmarkName]

        def on_field_extracted(self) -> None:
            if self.current_field_type != FieldType.FieldSequence:
                return
            field_seq = self.current_field
            if field_seq.sequence_identifier != self.__sequence_name:
                return
            self.__last_field_seq_found = field_seq

        def visit_bookmark_end(self, bookmarkEnd: BookmarkEnd) -> VisitorAction:
            self.__end_cache[bookmarkEnd.name] = self.__last_field_seq_found
            return super().visit_bookmark_end(bookmarkEnd)

        def visit_bookmark_start(self, bookmarkStart: BookmarkStart) -> VisitorAction:
            self.__start_cache[bookmarkStart.name] = self.__last_field_seq_found
            return super().visit_bookmark_start(bookmarkStart)

    class EntryExtractor(FieldExtractor):
        @overload
        def __init__(self, fieldCodeIndex: FieldCodeIndex, rootEntry: IndexEntry, includeRefDocFields: bool, node: Node, fieldSeqDataProvider: FieldSeqDataProvider, /) -> None: ...
        @overload
        def __init__(self, fieldCodeIndex: FieldCodeIndex, rootEntry: IndexEntry, includeRefDocFields: bool, range: NodeRange, fieldSeqDataProvider: FieldSeqDataProvider, /) -> None: ...
        @overload
        def __init__(self, fieldCodeIndex: FieldCodeIndex, rootEntry: IndexEntry, includeRefDocFields: bool, bookmarkSequencesCache: IndexEntry.BookmarkSequencesCache, fieldSeqDataProvider: FieldSeqDataProvider, /) -> None: ...
        def __init__(self, fieldCodeIndex: FieldCodeIndex, rootEntry: IndexEntry, includeRefDocFields: bool, node: Node | NodeRange | IndexEntry.BookmarkSequencesCache, fieldSeqDataProvider: FieldSeqDataProvider, /) -> None:
            super().__init__()
            if isinstance(node, IndexEntry.BookmarkSequencesCache):
                bookmark_sequences_cache = node
            else:
                bookmark_sequences_cache = IndexEntry.BookmarkSequencesCache.build(node, fieldCodeIndex.sequence_name)
            self.__field_code_index = fieldCodeIndex
            self.__root_entry = rootEntry
            self.__bookmark_sequences_cache = bookmark_sequences_cache
            self.__include_ref_doc_fields = includeRefDocFields
            self.__field_seq_data_provider = fieldSeqDataProvider
            self.__current_subentry = None
            self.__current_subentry_level = 0
            self.__last_field_seq_found = None

        def is_field_xe_match(self, fieldXE: FieldXE, fieldCode: FieldCodeXE) -> bool:
            if self.__field_code_index.entry_type != fieldCode.entry_type_core:
                return False

            if not fieldXE.should_be_processed(fieldCode):
                return False

            if self.__field_code_index.has_letter_range:
                # If the entry is accessed then it has a non-whitespace text.
                text = fieldCode.text
                first_letter_index = stringutil.index_of_non_whitespace(text)
                if not 0 <= first_letter_index < len(text):
                    raise IndexError("Index was outside the bounds of the array.")
                first_letter = CultureInfo.invariant_culture.text_info.to_upper(text[first_letter_index])

                if first_letter < self.__field_code_index.letter_range[0]:
                    return False

                if first_letter > self.__field_code_index.letter_range[1]:
                    return False

            return True

        def move_to_subentry(self, subentryText: str, refFieldCode: FieldCodeXE, range: NodeRange) -> None:
            # MS Word does not process subentries with level more than MaxSubentryLevel.
            if self.__current_subentry_level > IndexEntry._IndexEntry__max_subentry_level:
                return

            self.__current_subentry = self.__current_subentry.get_or_create_subentry(subentryText, refFieldCode, range)
            self.__current_subentry_level += 1

        def on_field_extracted(self) -> None:
            current_field_type = self.current_field_type
            if current_field_type == FieldType.FieldIndexEntry:
                self.process_field_xe(self.current_field)
            elif current_field_type == FieldType.FieldSequence:
                self.process_field_sequence(self.current_field)
            elif current_field_type == FieldType.FieldRefDoc:
                self.process_field_rd(self.current_field)

        def process_field_rd(self, field: FieldRD) -> None:
            if not self.__include_ref_doc_fields:
                return

            from aspose.words_foss.model.fields.fields.numbering.fieldseqdataprovider import FieldSeqDataProvider

            reference_document = FieldIndexAndTablesUtil.open_ref_document(field)
            if reference_document is None:
                return

            field_seq_data_provider = FieldSeqDataProvider(reference_document) if self.__field_code_index.has_sequence_name else None
            extractor = IndexEntry.EntryExtractor(self.__field_code_index, self.__root_entry, False, reference_document, field_seq_data_provider)
            extractor.extract(reference_document)

        def process_field_sequence(self, field: FieldSeq) -> None:
            if not self.__field_code_index.has_sequence_name:
                return

            if self.__field_code_index.sequence_name != field.sequence_identifier:
                return

            self.__last_field_seq_found = field

        @overload
        def process_field_xe(self, field: FieldXE, /) -> None: ...
        @overload
        def process_field_xe(self, field: FieldXE, fieldCode: FieldCodeXE, /) -> None: ...
        def process_field_xe(self, field: FieldXE, fieldCode: FieldCodeXE = ..., /) -> None:
            if fieldCode is ...:
                field_code_xe = FieldCodeXE(field)
                if self.is_field_xe_match(field, field_code_xe):
                    self.process_field_xe(field, field_code_xe)
                return

            self.__current_subentry = self.__root_entry
            self.__current_subentry_level = IndexEntry.MinSubentryLevel

            if fieldCode.text.find(IndexEntry.SubentrySeparator) == -1:
                # Use a simplified approach when there is no subentry separators for sure.
                self.move_to_subentry(fieldCode.text, fieldCode, fieldCode.text_range)
            else:
                # Use a full evaluation process when there are suspicious characters
                # which may (or may not) split an entry to subentries.
                helper = IndexEntry.EntryExtractor.SubentryExtractHelper(self, fieldCode)
                with NodeModifierApplier(fieldCode.text_range, helper) as applier:
                    applier.apply_modifier()
                helper.finalize_extract()

            # Add a page number info to the directly referenced subentry. There is no sense to do that for a root entry.
            if self.__current_subentry is not self.__root_entry:
                self.__current_subentry.add_page_number_info(field, fieldCode, self.__last_field_seq_found, self.__bookmark_sequences_cache, self.__field_seq_data_provider)

        class SubentryExtractHelper(FieldXETextArgumentDecoderNodeModifier):
            def __init__(self, entryExtractor: IndexEntry.EntryExtractor, fieldCode: FieldCodeXE) -> None:
                super().__init__(fieldCode.text_range)
                self.__entry_extractor = entryExtractor
                self.__field_code = fieldCode
                self.__subentry_text_builder = StringBuilder()
                self.__current_run = None
                self.__next_subentry_start_position = None

            def extract_subentry(self, subentryStartPosition: DocumentPosition, subentryEndPosition: DocumentPosition) -> None:
                # Flush the current subentry text.
                subentry_text = self.__subentry_text_builder.to_string()
                self.__subentry_text_builder.length = 0

                # Create a subentry node range.
                subentry_range = NodeRange(subentryStartPosition, subentryEndPosition)

                self.__entry_extractor.move_to_subentry(subentry_text, self.__field_code, subentry_range)

            def finalize_extract(self) -> None:
                subentry_start_position = self.get_subentry_start_position()
                subentry_end_position = self.__field_code.text_range.end.clone()

                self.extract_subentry(subentry_start_position, subentry_end_position)

            def get_subentry_start_position(self) -> DocumentPosition:
                if self.__next_subentry_start_position is not None:
                    return self.__next_subentry_start_position
                return self.__field_code.text_range.start.clone()

            def prepare_modify(self, referenceNode: Node, nodeToModify: Node) -> bool:
                result = super().prepare_modify(referenceNode, nodeToModify)

                if result and not self.is_in_field_code and referenceNode.node_type == NodeType.Run:
                    # Remember the reference run to be processed.
                    self.__current_run = referenceNode

                return result

            @overload
            def process_decoded_token_char(self, builder: StringBuilder, c: str, positionInTokenPart: int, /) -> StringBuilder: ...
            @overload
            def process_decoded_token_char(self, builder: RichStringBuilder, c: RichChar, positionInTokenPart: int, /) -> RichStringBuilder: ...
            def process_decoded_token_char(self, builder: StringBuilder | RichStringBuilder, c: str | RichChar, positionInTokenPart: int, /) -> StringBuilder | RichStringBuilder:
                if not isinstance(c, str):
                    return super().process_decoded_token_char(builder, c, positionInTokenPart)

                # Do not process a nested field's code.
                if self.is_in_field_code:
                    # Simply return null not to initialize any extra text buffers.
                    return None

                if (c == IndexEntry.SubentrySeparator) and not self.is_token_char_escaped:
                    # Process a subentry separator.
                    subentry_start_position = self.get_subentry_start_position()

                    # Calculate the offset within the current reference run.
                    offset = positionInTokenPart
                    if self.__current_run is self.__field_code.text_range.start.node:
                        offset += self.__field_code.text_range.start.offset

                    # Note, that it is normal for DocumentPosition.Offset to be more than DocumentPosition.Length.
                    self.__next_subentry_start_position = DocumentPosition(self.__current_run, offset + 1)

                    # An end position should point to the next character (i.e. subentry separator).
                    subentry_end_position = DocumentPosition(self.__current_run, offset)

                    self.extract_subentry(subentry_start_position, subentry_end_position)
                else:
                    # Append the current character to the current subentry text buffer.
                    self.__subentry_text_builder.append(c)

                # Simply return null not to initialize any extra text buffers.
                return None

    class IndexEntryTextComparer(IComparer):
        Instance = None

        def __init__(self) -> None:
            pass

        def compare(self, x: str, y: str) -> int:
            if x is y:
                return 0

            compare_result = CultureInfo.current_culture.compare_info.compare(x, y, CompareOptions.None_)
            if compare_result != 0:
                return compare_result

            return StringOrdinalComparer.Default.compare(x, y)


IndexEntry.IndexEntryTextComparer.Instance = IndexEntry.IndexEntryTextComparer()