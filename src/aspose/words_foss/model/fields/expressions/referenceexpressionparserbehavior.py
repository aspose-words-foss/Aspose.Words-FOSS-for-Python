from __future__ import annotations
from aspose.words_foss.model.fields.expressions.iexpressionparserbehavior import IExpressionParserBehavior
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.expressions.operators.additionoperator import AdditionOperator
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.executionqueue import ExecutionQueue
    from aspose.words_foss.model.fields.expressions.fieldcontext import FieldContext
    from aspose.words_foss.model.fields.expressions.operators.leftparenthesisoperator import LeftParenthesisOperator
    from aspose.words_foss.model.fields.expressions.operators.operator import Operator
    from aspose.words_foss.model.fields.expressions.operators.rightparenthesisoperator import RightParenthesisOperator
    from aspose.words_foss.model.fields.expressions.operators.subtractionoperator import SubtractionOperator
    from aspose.words_foss.model.fields.expressions.operators.unaryminusoperator import UnaryMinusOperator
    from aspose.words_foss.model.fields.expressions.operators.unaryoperator import UnaryOperator
    from aspose.words_foss.model.fields.expressions.operators.unarypercentoperator import UnaryPercentOperator
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    AdditionOperator = _lazy_import(globals(), 'AdditionOperator', 'aspose.words_foss.model.fields.expressions.operators.additionoperator', 'AdditionOperator')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    LeftParenthesisOperator = _lazy_import(globals(), 'LeftParenthesisOperator', 'aspose.words_foss.model.fields.expressions.operators.leftparenthesisoperator', 'LeftParenthesisOperator')
    Operator = _lazy_import(globals(), 'Operator', 'aspose.words_foss.model.fields.expressions.operators.operator', 'Operator')
    RightParenthesisOperator = _lazy_import(globals(), 'RightParenthesisOperator', 'aspose.words_foss.model.fields.expressions.operators.rightparenthesisoperator', 'RightParenthesisOperator')
    SubtractionOperator = _lazy_import(globals(), 'SubtractionOperator', 'aspose.words_foss.model.fields.expressions.operators.subtractionoperator', 'SubtractionOperator')
    UnaryMinusOperator = _lazy_import(globals(), 'UnaryMinusOperator', 'aspose.words_foss.model.fields.expressions.operators.unaryminusoperator', 'UnaryMinusOperator')
    UnaryOperator = _lazy_import(globals(), 'UnaryOperator', 'aspose.words_foss.model.fields.expressions.operators.unaryoperator', 'UnaryOperator')
    UnaryPercentOperator = _lazy_import(globals(), 'UnaryPercentOperator', 'aspose.words_foss.model.fields.expressions.operators.unarypercentoperator', 'UnaryPercentOperator')


class ReferenceExpressionParserBehavior(IExpressionParserBehavior):
    def __init__(self, allowLeadingStringConstants: bool) -> None:
        self.__allow_leading_string_constants: bool = allowLeadingStringConstants
        self.__expression_has_leading_minus_operator: bool = False

    @staticmethod
    def add_sum_operator(items: list[object]) -> list[object]:
        if len(items) <= 1:
            return items

        for item in items:
            if (ReferenceExpressionParserBehavior.is_double_constant(item)
                    or ReferenceExpressionParserBehavior.is_unary_operator(item)
                    or ReferenceExpressionParserBehavior.is_subtraction_operator(item)):
                continue
            return items

        result: list[object] = []
        result.append(items[0])

        for i in range(1, len(items)):
            last_item = result[len(result) - 1]
            current_item = items[i]

            if ((ReferenceExpressionParserBehavior.is_double_constant(current_item)
                    or ReferenceExpressionParserBehavior.is_unary_minus_operator(current_item))
                    and (ReferenceExpressionParserBehavior.is_double_constant(last_item)
                         or ReferenceExpressionParserBehavior.is_percent_operator(last_item))):
                result.append(AdditionOperator())

            result.append(current_item)

        return result

    @property
    def expression_has_leading_minus_operator(self) -> bool:
        return self.__expression_has_leading_minus_operator

    @expression_has_leading_minus_operator.setter
    def expression_has_leading_minus_operator(self, value: bool) -> None:
        self.__expression_has_leading_minus_operator = value

    @staticmethod
    def is_between_string_constant(items: list[object], i: int) -> bool:
        return (ReferenceExpressionParserBehavior.previous_item_is_string_constant(items, i)
                and ReferenceExpressionParserBehavior.next_item_is_string_constant(items, i))

    @staticmethod
    def is_decimal_separator_delimiter(builder: StringBuilder, decimalSeparator: str) -> bool:
        return decimalSeparator in builder.to_string()

    def is_delimiter(self, c: str, expression: str, position: int, builder: StringBuilder) -> bool:
        decimal_separator = formatterpal.get_decimal_separator_current()
        group_separator = formatterpal.get_number_group_separator_current()

        if c != group_separator and c != decimal_separator:
            return False

        return (ReferenceExpressionParserBehavior.is_decimal_separator_delimiter(builder, decimal_separator)
                or ReferenceExpressionParserBehavior.is_group_separator_delimiter(
                    c, expression, position, group_separator))

    @staticmethod
    def is_double_constant(item: object) -> bool:
        return isinstance(item, DoubleConstant)

    @staticmethod
    def is_double_constant_between_parentheses(items: list[object], index: int) -> bool:
        if index == 0:
            return False

        if index == len(items) - 1:
            return False

        if not 0 <= index < len(items):
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')")

        if not ReferenceExpressionParserBehavior.is_double_constant(items[index]):
            return False

        if not ReferenceExpressionParserBehavior.is_left_parenthesis_operator(items[index - 1]):
            return False

        if not ReferenceExpressionParserBehavior.is_right_parenthesis_operator(items[index + 1]):
            return False

        return True

    @staticmethod
    def is_group_separator_delimiter(c: str, expression: str, position: int, groupSeparator: str) -> bool:
        if c != groupSeparator:
            return False

        group_size = formatterpal.get_number_group_size_current()
        if group_size == 0:
            return False

        # C# string length and indexing count UTF-16 code units.
        units = expression.encode("utf-16-le", "surrogatepass")
        length = len(units) // 2

        if position + group_size >= length:
            return True

        for i in range(group_size):
            k = position + i + 1
            if not 0 <= k < length:
                raise IndexError("Index was outside the bounds of the array.")
            next_char = chr(units[2 * k] | (units[2 * k + 1] << 8))
            if not next_char.isdecimal():
                return True

        return False

    @staticmethod
    def is_left_parenthesis_operator(item: object) -> bool:
        return isinstance(item, LeftParenthesisOperator)

    @staticmethod
    def is_percent_operator(item: object) -> bool:
        return isinstance(item, UnaryPercentOperator)

    @staticmethod
    def is_right_parenthesis_operator(item: object) -> bool:
        return isinstance(item, RightParenthesisOperator)

    @staticmethod
    def is_subtraction_operator(item: object) -> bool:
        return isinstance(item, SubtractionOperator)

    @staticmethod
    def is_unary_minus_operator(item: object) -> bool:
        return isinstance(item, UnaryMinusOperator)

    @staticmethod
    def is_unary_operator(item: object) -> bool:
        return isinstance(item, UnaryOperator)

    @staticmethod
    def next_item_is_string_constant(items: list[object], i: int) -> bool:
        from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant

        if i == len(items) - 1:
            return False

        if not 0 <= i + 1 < len(items):
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')")

        return isinstance(items[i + 1], StringConstant)

    def normalize_execution_queue(self, queue: ExecutionQueue, context: FieldContext, expression: str) -> ExecutionQueue:
        return queue

    def normalize_expression(self, expression: list[object], context: FieldContext) -> list[object]:
        if not self.__allow_leading_string_constants:
            from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant

            if len(expression) > 0 and isinstance(expression[0], StringConstant):
                return None

        expression = ReferenceExpressionParserBehavior.replace_parentheses(expression)
        expression = ReferenceExpressionParserBehavior.remove_operators(expression)
        expression = ReferenceExpressionParserBehavior.remove_string_constants(expression)
        expression = ReferenceExpressionParserBehavior.add_sum_operator(expression)

        self.expression_has_leading_minus_operator = (
            len(expression) > 0 and isinstance(expression[0], UnaryMinusOperator))

        return expression

    @staticmethod
    def previous_item_is_string_constant(items: list[object], i: int) -> bool:
        from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant

        if i == 0:
            return False

        if not 0 <= i - 1 < len(items):
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')")

        return isinstance(items[i - 1], StringConstant)

    @staticmethod
    def remove_operators(items: list[object]) -> list[object]:
        if len(items) == 0:
            return items

        result: list[object] = []
        for i, item in enumerate(items):
            op = item if isinstance(item, Operator) else None

            if (op is not None
                    and not op.is_unary
                    and ReferenceExpressionParserBehavior.is_between_string_constant(items, i)):
                continue

            result.append(item)

        return result

    @staticmethod
    def remove_string_constants(items: list[object]) -> list[object]:
        from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant

        if len(items) == 0:
            return items

        result: list[object] = []
        for item in items:
            if not isinstance(item, StringConstant):
                result.append(item)

        return result

    @staticmethod
    def replace_parentheses(items: list[object]) -> list[object]:
        if len(items) < 3:
            return items

        result: list[object] = []

        i = 0
        while i < len(items):
            item = items[i]

            if ReferenceExpressionParserBehavior.is_double_constant_between_parentheses(items, i):
                result[len(result) - 1] = UnaryMinusOperator(True)
                i += 1

            result.append(item)

            i += 1

        return result