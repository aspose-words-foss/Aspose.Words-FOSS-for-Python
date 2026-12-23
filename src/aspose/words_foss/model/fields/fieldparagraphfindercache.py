from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.model.fields.lastparagraphsearchresult import LastParagraphSearchResult
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    LastParagraphSearchResult = _lazy_import(globals(), 'LastParagraphSearchResult', 'aspose.words_foss.model.fields.lastparagraphsearchresult', 'LastParagraphSearchResult')


class FieldParagraphFinderCache:
    def __init__(self) -> None:
        self.__cache: dict["FieldStart", "LastParagraphSearchResult"] = {}

    def ensure_last_field_paragraph_result(self, fieldStart: "FieldStart") -> LastParagraphSearchResult:
        from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
        results = dictionaryextension.get_value_or_null(self.__cache, fieldStart)
        if results is None:
            results = LastParagraphSearchResult()
            self.__cache[fieldStart] = results
        return results