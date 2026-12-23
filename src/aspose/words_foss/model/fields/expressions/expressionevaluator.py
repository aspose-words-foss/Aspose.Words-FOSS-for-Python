from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.fields.expressions import expressioncalculator
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.expressions.fieldcontext import FieldContext
    from aspose.words_foss.model.fields.expressions.iexpressionparserbehavior import IExpressionParserBehavior
    from aspose.words_foss.model.fields.expressions.referenceexpressionparserbehavior import ReferenceExpressionParserBehavior
    from aspose.words_foss.model.fields.expressions.referenceexpressionresult import ReferenceExpressionResult
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    expressioncalculator = _lazy_import(globals(), 'expressioncalculator', 'aspose.words_foss.model.fields.expressions', 'expressioncalculator')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')
    FieldContext = _lazy_import(globals(), 'FieldContext', 'aspose.words_foss.model.fields.expressions.fieldcontext', 'FieldContext')
    ReferenceExpressionParserBehavior = _lazy_import(globals(), 'ReferenceExpressionParserBehavior', 'aspose.words_foss.model.fields.expressions.referenceexpressionparserbehavior', 'ReferenceExpressionParserBehavior')
    ReferenceExpressionResult = _lazy_import(globals(), 'ReferenceExpressionResult', 'aspose.words_foss.model.fields.expressions.referenceexpressionresult', 'ReferenceExpressionResult')


def evaluate(fieldContext: FieldContext, expression: str, behavior: IExpressionParserBehavior) -> Constant:
    from aspose.words_foss.model.fields.expressions.expressionparser import ExpressionParser

    queue = ExpressionParser.parse(fieldContext, expression, behavior)
    if queue is None:
        # An error has occurred during parsing.
        return ErrorConstant.create_syntax_error()
    return expressioncalculator.calculate(queue)


def evaluate_expression(fieldContext: FieldContext, expression: str) -> Constant:
    from aspose.words_foss.model.fields.expressions.fieldexpressionparserbehavior import FieldExpressionParserBehavior

    return evaluate(fieldContext, expression, FieldExpressionParserBehavior(False))


def evaluate_formula_expression(field: Field, expression: str) -> Constant:
    from aspose.words_foss.model.fields.expressions.fieldexpressionparserbehavior import FieldExpressionParserBehavior

    field_context = FieldContext(field)
    return evaluate(field_context, expression, FieldExpressionParserBehavior(True))


@overload
def evaluate_reference_expression(fieldContext: FieldContext, expression: str, /) -> DoubleConstant: ...
@overload
def evaluate_reference_expression(fieldContext: FieldContext, expression: str, allowLeadingStringConstants: bool, /) -> DoubleConstant: ...
def evaluate_reference_expression(fieldContext: FieldContext, expression: str, allowLeadingStringConstants: bool = ..., /) -> DoubleConstant:
    if allowLeadingStringConstants is ...:
        allowLeadingStringConstants = True
    result = evaluate_reference_expression_with_info(fieldContext, expression, allowLeadingStringConstants)
    return result.result if result is not None else None


def evaluate_reference_expression_with_info(fieldContext: FieldContext, expression: str, allowLeadingStringConstants: bool) -> ReferenceExpressionResult:
    from aspose.words_foss.model.fields.expressions.expressionparser import ExpressionParser

    expression = (expression
                  .replace('=', ' ')
                  .replace(controlchar.CellChar, ' ')
                  .replace('\t', ' ')
                  .replace('\r', ' '))

    behavior = ReferenceExpressionParserBehavior(allowLeadingStringConstants)

    queue = ExpressionParser.parse(fieldContext, expression, behavior)
    if queue is None:
        # An error has occurred during parsing.
        return None

    result = expressioncalculator.calculate(queue)
    if not isinstance(result, DoubleConstant):
        return None

    return ReferenceExpressionResult(result, behavior.expression_has_leading_minus_operator)