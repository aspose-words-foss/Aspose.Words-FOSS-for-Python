from __future__ import annotations
from typing import overload

from aspose.words_foss.model.fields.expressions.iexpressionparserbehavior import IExpressionParserBehavior
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.expressions.references.bookmarkreference import BookmarkReference
    from aspose.words_foss.model.fields.expressions.references.cellreference import CellReference
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.expressions.executionqueue import ExecutionQueue
    from aspose.words_foss.model.fields.expressions.fieldcontext import FieldContext
    from aspose.words_foss.model.fields.expressions.iexecutionitem import IExecutionItem
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BookmarkReference = _lazy_import(globals(), 'BookmarkReference', 'aspose.words_foss.model.fields.expressions.references.bookmarkreference', 'BookmarkReference')
    CellReference = _lazy_import(globals(), 'CellReference', 'aspose.words_foss.model.fields.expressions.references.cellreference', 'CellReference')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')


class FieldExpressionParserBehavior(IExpressionParserBehavior):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, buildBookmarkReference: bool, /) -> None: ...
    @overload
    def __init__(self, buildBookmarkReference: bool, resolveBookmarkReference: bool, resolveCellReference: bool, /) -> None: ...
    def __init__(self, buildBookmarkReference: bool = ..., resolveBookmarkReference: bool = ..., resolveCellReference: bool = ..., /) -> None:
        if buildBookmarkReference is ...:
            buildBookmarkReference = False
        if resolveBookmarkReference is ...:
            resolveBookmarkReference = True
        if resolveCellReference is ...:
            resolveCellReference = True
        self.__build_bookmark_reference: bool = buildBookmarkReference
        self.__resolve_bookmark_reference: bool = resolveBookmarkReference
        self.__resolve_cell_reference: bool = resolveCellReference

    def is_delimiter(self, c: str, expression: str, position: int, builder: StringBuilder) -> bool:
        return False

    def normalize_execution_queue(self, queue: ExecutionQueue, context: FieldContext, expression: str) -> ExecutionQueue:
        if queue.count == 1:
            item = queue.dequeue()

            if isinstance(item, StringConstant):
                string_constant = item
                item = (BookmarkReference(context, string_constant.value_string)
                        if self.__build_bookmark_reference
                        else StringConstant(expression))

            queue.enqueue(item)

        return queue

    def normalize_expression(self, expression: list[object], context: FieldContext) -> list[object]:
        if len(expression) == 0:
            return expression

        if not self.__resolve_bookmark_reference and not self.__resolve_cell_reference:
            return expression

        result: list[object] = []

        for item in expression:
            if isinstance(item, StringConstant):
                reference = self.parse_reference(item.value_string, context)
                if reference is not None:
                    result.append(reference)
                    continue

            result.append(item)

        return result

    def parse_reference(self, operand: str, context: FieldContext) -> IExecutionItem:
        cell_reference = (CellReference.try_parse_as_rectangular_range(context, operand, False)
                          if self.__resolve_cell_reference
                          else None)

        # WORDSNET-5569 Need to check the input parameter, it might be an empty string.
        # Bookmark name may not start with a digit, and should it happen, return the cell reference.
        if stringutil.has_chars(operand) and operand[0].isdecimal():
            return cell_reference

        # That is the way Word works, 12812 shows that well. If a formula references "C2" from within a table cell
        # and there are both cell C2 and bookmark "C2" in the table, then bookmark reference has a higher priority.
        if self.__resolve_bookmark_reference and context.document_contains_bookmark(operand):
            return BookmarkReference(context, operand)

        return cell_reference