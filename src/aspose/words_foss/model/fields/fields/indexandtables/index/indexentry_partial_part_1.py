from __future__ import annotations
from typing import TYPE_CHECKING, overload

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fields.fieldcode.fieldcodeindex import FieldCodeIndex
    from aspose.words_foss.model.fields.fields.indexandtables.index.indexentrypagenumberinfo import IndexEntryPageNumberInfo
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.numbering.fieldseqdataprovider import FieldSeqDataProvider
    from aspose.words_foss.model.fields.fields.indexandtables.index.indexentry import IndexEntry


class IndexEntry_partial_part_1:
    @overload
    @staticmethod
    def get_root_entry(fieldCodeIndex: FieldCodeIndex, fieldSeqDataProvider: "FieldSeqDataProvider", document: DocumentBase, /) -> "IndexEntry": ...

    @overload
    @staticmethod
    def get_root_entry(fieldCodeIndex: FieldCodeIndex, fieldSeqDataProvider: "FieldSeqDataProvider", range: NodeRange, /) -> "IndexEntry": ...

    @staticmethod
    def get_root_entry(fieldCodeIndex: FieldCodeIndex, fieldSeqDataProvider: "FieldSeqDataProvider", document: DocumentBase | NodeRange, /) -> "IndexEntry":
        from aspose.words_foss.model.fields.fields.indexandtables.index.indexentry import IndexEntry

        root_entry = IndexEntry()
        extractor = IndexEntry.EntryExtractor(fieldCodeIndex, root_entry, True, document, fieldSeqDataProvider)
        extractor.extract(document)
        return root_entry

    def get_subentry(self, index: int) -> "IndexEntry":
        values = self._IndexEntry__subentries.values
        if not 0 <= index < len(values):
            from dotnet.exceptions import ArgumentOutOfRangeException

            raise ArgumentOutOfRangeException("index", "Index was out of range. Must be non-negative and less than the size of the collection.")
        return values[index]

    def get_subentry_text(self, index: int) -> str:
        keys = self._IndexEntry__subentries.keys
        if not 0 <= index < len(keys):
            from dotnet.exceptions import ArgumentOutOfRangeException

            raise ArgumentOutOfRangeException("index", "Index was out of range. Must be non-negative and less than the size of the collection.")
        return keys[index]

    @property
    def page_number_infos(self) -> list[IndexEntryPageNumberInfo]:
        return self._IndexEntry__page_number_infos

    @property
    def subentry_count(self) -> int:
        return self._IndexEntry__subentries.count if self.has_subentries else 0