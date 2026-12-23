from __future__ import annotations

from typing import overload

from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldresult.fieldresult import FieldResult
    from aspose.words_foss.model.fields.fieldcode.fieldtokendecodernodemodifier import FieldTokenDecoderNodeModifier
    from aspose.words_foss.model.fields.fieldutil import get_cached_bookmark
    from aspose.words_foss.model.fields.fieldresult.ifieldresult import IFieldResult
    from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
    from aspose.words_foss.model.nodes.manipulation.nodecopieroptions import NodeCopierOptions
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
    from aspose.words_foss.model.fields.fieldresult.textresultapplier import TextResultApplier
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BookmarkEnd = _lazy_import(globals(), 'BookmarkEnd', 'aspose.words_foss.model.bookmarks.bookmarkend', 'BookmarkEnd')
    BookmarkStart = _lazy_import(globals(), 'BookmarkStart', 'aspose.words_foss.model.bookmarks.bookmarkstart', 'BookmarkStart')
    FieldResult = _lazy_import(globals(), 'FieldResult', 'aspose.words_foss.model.fields.fieldresult.fieldresult', 'FieldResult')
    FieldTokenDecoderNodeModifier = _lazy_import(globals(), 'FieldTokenDecoderNodeModifier', 'aspose.words_foss.model.fields.fieldcode.fieldtokendecodernodemodifier', 'FieldTokenDecoderNodeModifier')
    get_cached_bookmark = _lazy_import(globals(), 'get_cached_bookmark', 'aspose.words_foss.model.fields.fieldutil', 'get_cached_bookmark')
    NodeCopier = _lazy_import(globals(), 'NodeCopier', 'aspose.words_foss.model.nodes.manipulation.nodecopier', 'NodeCopier')
    NodeCopierOptions = _lazy_import(globals(), 'NodeCopierOptions', 'aspose.words_foss.model.nodes.manipulation.nodecopieroptions', 'NodeCopierOptions')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')
    TextResultApplier = _lazy_import(globals(), 'TextResultApplier', 'aspose.words_foss.model.fields.fieldresult.textresultapplier', 'TextResultApplier')


class FieldUpdateActionSetBookmarkValue(FieldUpdateAction):
    @overload
    def __init__(self, field: Field, bookmarkName: str, bookmarkValue: str, /) -> None: ...
    @overload
    def __init__(self, field: Field, bookmarkName: str, bookmarkValue: IFieldResult, /) -> None: ...
    def __init__(self, field: Field, bookmarkName: str, bookmarkValue: str | IFieldResult, /) -> None:
        super().__init__(field)
        if isinstance(bookmarkValue, str):
            bookmarkValue = FieldResult(StringConstant(bookmarkValue))
        self.__bookmark_name: str = bookmarkName
        self.__bookmark_value: IFieldResult = bookmarkValue

    def perform(self) -> None:
        if not stringutil.has_chars(self.__bookmark_name) or self.__bookmark_value is None:
            return

        # SPEED Get a bookmark from a cache.
        bookmark = get_cached_bookmark(self.field, self.__bookmark_name)
        if bookmark is not None:
            # Remove old bookmark value.
            bookmark.remove()

        result_range = self.__bookmark_value.get_field_result_range()
        if result_range is None:
            # If result range is not defined, use text representation of the result.
            result_string = self.__bookmark_value.get_field_result_value().value_string

            # We use TextResultApplier in this case to handle multi-paragraph and RTL text properly.
            # Note that old result removal and separator insurance are performed inside TextResultApplier.apply_result().
            result_applier = TextResultApplier(self.field, result_string, False)
            result_applier.apply_result()
        else:
            # Remove old field result.
            self.field.remove_field_result()

            # Forcibly insert field separator here.
            self.field.ensure_separator(True)

            # Copy result range to field result.
            # Note that we do not use NodeRangeResultApplier here as bookmark values contain all child field nodes
            # in contrast to field results, which contain child field results only.
            NodeCopier.copy(
                result_range,
                self.field.end,
                FieldTokenDecoderNodeModifier(result_range),
                None,
                NodeCopierOptions.UseSourceStartAncestorPr
                | NodeCopierOptions.SkipCrossStructureAnnotations
                | NodeCopierOptions.CloneNode,
            )

        # Add bookmark marks to field result.
        self.field.separator.insert_next(BookmarkStart(self.document, self.__bookmark_name))
        self.field.end.insert_previous(BookmarkEnd(self.document, self.__bookmark_name))