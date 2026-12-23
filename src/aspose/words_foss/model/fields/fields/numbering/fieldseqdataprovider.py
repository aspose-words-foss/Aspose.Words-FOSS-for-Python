from __future__ import annotations

from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.update.ifieldupdatedataprovider import IFieldUpdateDataProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmarkcache import BookmarkCache
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fields.numbering.fieldseqvalueevaluator import FieldSeqValueEvaluator
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater
else:
    BookmarkCache = _lazy_import(globals(), 'BookmarkCache', 'aspose.words_foss.model.bookmarks.bookmarkcache', 'BookmarkCache')
    FieldSeqValueEvaluator = _lazy_import(globals(), 'FieldSeqValueEvaluator', 'aspose.words_foss.model.fields.fields.numbering.fieldseqvalueevaluator', 'FieldSeqValueEvaluator')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FieldUpdater = _lazy_import(globals(), 'FieldUpdater', 'aspose.words_foss.model.fields.update.fieldupdater', 'FieldUpdater')


class FieldSeqDataProvider(IFieldUpdateDataProvider):
    @overload
    def __init__(self, fieldUpdater: FieldUpdater, /) -> None: ...
    @overload
    def __init__(self, document: Document, /) -> None: ...
    def __init__(self, fieldUpdater: FieldUpdater | Document, /) -> None:
        self.__bookmark_cache: BookmarkCache
        self.__document: Document
        self.__value_evaluator: FieldSeqValueEvaluator
        if isinstance(fieldUpdater, FieldUpdater):
            self.__bookmark_cache = fieldUpdater.bookmark_cache
            self.__document = fieldUpdater.document
        else:
            self.__bookmark_cache = BookmarkCache(fieldUpdater)
            self.__document = fieldUpdater
        self.__value_evaluator = None

    def add_sequence_bookmark(self, bookmarkName: str) -> None:
        if self.__value_evaluator is None:
            return
        self.__value_evaluator.add_sequence_bookmark(bookmarkName)

    def ensure_evaluator(self) -> None:
        # Calculate SEQ fields' values on the first demand as it is too expensive to do it in ctor
        # since it is called for every SEQ field entry's update.
        if self.__value_evaluator is not None:
            return
        self.__value_evaluator = FieldSeqValueEvaluator(self.__document, self.__bookmark_cache)

    def get_data(self, field: Field) -> object:
        return None

    def get_value(self, field: Field) -> Constant:
        if field.type_ == FieldType.FieldSequence:
            self.ensure_evaluator()
            return self.__value_evaluator.get_value(field)
        return None

    def invalidate(self) -> None:
        self.__value_evaluator = None