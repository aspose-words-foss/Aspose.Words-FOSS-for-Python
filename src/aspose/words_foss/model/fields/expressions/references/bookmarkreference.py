from __future__ import annotations
from aspose.words_foss.model.fields.expressions.iexecutionitem import IExecutionItem
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantstack import ConstantStack
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.fieldcontext import FieldContext
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
    from aspose.words_foss.model.fields.expressions.constants import errorconstant
    from aspose.words_foss.model.fields.expressions import expressionevaluator
    from aspose.words_foss.model.fields import fieldutil
else:
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')
    errorconstant = _lazy_import(globals(), 'errorconstant', 'aspose.words_foss.model.fields.expressions.constants', 'errorconstant')
    expressionevaluator = _lazy_import(globals(), 'expressionevaluator', 'aspose.words_foss.model.fields.expressions', 'expressionevaluator')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')


class BookmarkReference(IExecutionItem):
    def __init__(self, context: FieldContext, bookmarkName: str) -> None:
        self.__context: FieldContext = context
        self.__bookmark_name: str = bookmarkName

    @property
    def bookmark(self) -> Bookmark:
        return fieldutil.get_cached_bookmark(self.__context.field, self.__bookmark_name)

    def evaluate(self, calculationStack: ConstantStack) -> Constant:
        bookmark = self.bookmark
        if bookmark is None:
            return errorconstant.ErrorConstant.create_bookmark_error(self.__bookmark_name)

        bookmark_text = bookmark.get_text(True)

        result = expressionevaluator.evaluate_reference_expression(self.__context, bookmark_text)
        if result is not None:
            return result

        if self.__context.field.type_ == FieldType.FieldFormula:
            return DoubleConstant(0.0)

        return StringConstant(bookmark_text)