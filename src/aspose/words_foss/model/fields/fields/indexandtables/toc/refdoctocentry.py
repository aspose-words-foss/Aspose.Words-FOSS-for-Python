from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentry import ITocEntry
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.randomutil import new_guid
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    new_guid = _lazy_import(globals(), 'new_guid', 'aspose.foundation.common.randomutil', 'new_guid')

if TYPE_CHECKING:
    from aspose.foundation.base.lazy import Lazy
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.fields.fields.numbering.fieldseqvalueevaluator import FieldSeqValueEvaluator
    from aspose.words_foss.model.text.paragraph import Paragraph


class RefDocTocEntry(ITocEntry):
    def __init__(self, entry: ITocEntry, document: Document, fieldSeqValueEvaluator: Lazy[FieldSeqValueEvaluator]) -> None:
        self.__document: Document = document
        self.__ref_toc_entry: ITocEntry = entry
        self.__field_seq_value_evaluator: Lazy[FieldSeqValueEvaluator] = fieldSeqValueEvaluator
        self.__bookmark_name: str = "_" + str(new_guid()).replace("-", "")
        self.__entry_range: NodeRange = self.__ref_toc_entry.insert_bookmark(self.__bookmark_name)

    @property
    def document(self) -> Document:
        return self.__document

    def get_document_outline_title(self) -> str:
        return None

    def get_label_range(self) -> NodeRange:
        return self.__ref_toc_entry.get_label_range()

    def get_page_number(self) -> int:
        # FOSS
        return 0

    def get_sequence_value(self, sequenceIdentifier: str) -> int:
        evaluator = self.__field_seq_value_evaluator.value
        evaluator.add_sequence_bookmark(self.__bookmark_name)
        value = evaluator.get_bookmark_sequence_value(self.__bookmark_name, sequenceIdentifier)
        return value.get_value_or_default()

    @property
    def has_bookmark(self) -> bool:
        return False

    def insert_bookmark(self, bookmarkName: str) -> NodeRange:
        return self.__entry_range

    @property
    def is_in_field_code(self) -> bool:
        return False

    @property
    def is_linked_style_toc_entry(self) -> bool:
        return False

    @property
    def level(self) -> int:
        return self.__ref_toc_entry.level

    @property
    def omit_page_number(self) -> bool:
        return self.__ref_toc_entry.omit_page_number

    @property
    def paragraph(self) -> Paragraph:
        return None

    @property
    def ref_toc_entry(self) -> ITocEntry:
        return self.__ref_toc_entry