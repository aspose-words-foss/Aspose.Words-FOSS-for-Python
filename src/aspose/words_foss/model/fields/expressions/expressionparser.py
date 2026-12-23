from __future__ import annotations

from enum import IntEnum
from typing import overload

from aspose.words_foss.model.fields.expressions.functions.absfunction import AbsFunction
from aspose.words_foss.model.fields.expressions.functions.andfunction import AndFunction
from aspose.words_foss.model.fields.expressions.functions.averagefunction import AverageFunction
from aspose.words_foss.model.fields.expressions.functions.countfunction import CountFunction
from aspose.words_foss.model.fields.expressions.functions.definedfunction import DefinedFunction
from aspose.words_foss.model.fields.expressions.functions.falsefunction import FalseFunction
from aspose.words_foss.model.fields.expressions.functions.iffunction import IfFunction
from aspose.words_foss.model.fields.expressions.functions.intfunction import IntFunction
from aspose.words_foss.model.fields.expressions.functions.maxfunction import MaxFunction
from aspose.words_foss.model.fields.expressions.functions.minfunction import MinFunction
from aspose.words_foss.model.fields.expressions.functions.modfunction import ModFunction
from aspose.words_foss.model.fields.expressions.functions.notfunction import NotFunction
from aspose.words_foss.model.fields.expressions.functions.orfunction import OrFunction
from aspose.words_foss.model.fields.expressions.functions.productfunction import ProductFunction
from aspose.words_foss.model.fields.expressions.functions.roundfunction import RoundFunction
from aspose.words_foss.model.fields.expressions.functions.signfunction import SignFunction
from aspose.words_foss.model.fields.expressions.functions.sumfunction import SumFunction
from aspose.words_foss.model.fields.expressions.functions.truefunction import TrueFunction
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.expressions.expressioncontext import ExpressionContext
    from aspose.words_foss.model.fields.expressions.fieldcontext import FieldContext
    from aspose.words_foss.model.fields.expressions.iexpressionparserbehavior import IExpressionParserBehavior
    from aspose.words_foss.model.fields.expressions.executionqueue import ExecutionQueue
    from aspose.words_foss.model.fields.expressions.operators.operatorstack import OperatorStack
    from aspose.words_foss.model.fields.expressions.operators.operator import Operator
    from aspose.words_foss.model.fields.expressions.iexecutionitem import IExecutionItem
    from aspose.words_foss.model.fields.expressions.functions.function import Function
    from aspose.words_foss.model.fields.expressions.functions.functionparameter import FunctionParameter
    from aspose.words_foss.model.fields.expressions.references.cellreference import CellReference
    from aspose.words_foss.model.fields.expressions.expressionevaluator import evaluate_expression
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
    from aspose.words_foss.model.fields.expressions.operators.unaryminusoperator import UnaryMinusOperator
    from aspose.words_foss.model.fields.expressions.operators.additionoperator import AdditionOperator
    from aspose.words_foss.model.fields.expressions.operators.subtractionoperator import SubtractionOperator
    from aspose.words_foss.model.fields.expressions.operators.unarypercentoperator import UnaryPercentOperator
    from aspose.words_foss.model.fields.expressions.operators.multiplicationoperator import MultiplicationOperator
    from aspose.words_foss.model.fields.expressions.operators.divisionoperator import DivisionOperator
    from aspose.words_foss.model.fields.expressions.operators.exponentiationoperator import ExponentiationOperator
    from aspose.words_foss.model.fields.expressions.operators.equalityoperator import EqualityOperator
    from aspose.words_foss.model.fields.expressions.operators.greaterthanorequaltooperator import GreaterThanOrEqualToOperator
    from aspose.words_foss.model.fields.expressions.operators.greaterthanoperator import GreaterThanOperator
    from aspose.words_foss.model.fields.expressions.operators.lessthanorequaltooperator import LessThanOrEqualToOperator
    from aspose.words_foss.model.fields.expressions.operators.inequalityoperator import InequalityOperator
    from aspose.words_foss.model.fields.expressions.operators.lessthanoperator import LessThanOperator
    from aspose.words_foss.model.fields.expressions.operators.leftparenthesisoperator import LeftParenthesisOperator
    from aspose.words_foss.model.fields.expressions.operators.rightparenthesisoperator import RightParenthesisOperator
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ExpressionContext = _lazy_import(globals(), 'ExpressionContext', 'aspose.words_foss.model.fields.expressions.expressioncontext', 'ExpressionContext')
    ExecutionQueue = _lazy_import(globals(), 'ExecutionQueue', 'aspose.words_foss.model.fields.expressions.executionqueue', 'ExecutionQueue')
    OperatorStack = _lazy_import(globals(), 'OperatorStack', 'aspose.words_foss.model.fields.expressions.operators.operatorstack', 'OperatorStack')
    Operator = _lazy_import(globals(), 'Operator', 'aspose.words_foss.model.fields.expressions.operators.operator', 'Operator')
    IExecutionItem = _lazy_import(globals(), 'IExecutionItem', 'aspose.words_foss.model.fields.expressions.iexecutionitem', 'IExecutionItem')
    FunctionParameter = _lazy_import(globals(), 'FunctionParameter', 'aspose.words_foss.model.fields.expressions.functions.functionparameter', 'FunctionParameter')
    CellReference = _lazy_import(globals(), 'CellReference', 'aspose.words_foss.model.fields.expressions.references.cellreference', 'CellReference')
    evaluate_expression = _lazy_import(globals(), 'evaluate_expression', 'aspose.words_foss.model.fields.expressions.expressionevaluator', 'evaluate_expression')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')
    UnaryMinusOperator = _lazy_import(globals(), 'UnaryMinusOperator', 'aspose.words_foss.model.fields.expressions.operators.unaryminusoperator', 'UnaryMinusOperator')
    AdditionOperator = _lazy_import(globals(), 'AdditionOperator', 'aspose.words_foss.model.fields.expressions.operators.additionoperator', 'AdditionOperator')
    SubtractionOperator = _lazy_import(globals(), 'SubtractionOperator', 'aspose.words_foss.model.fields.expressions.operators.subtractionoperator', 'SubtractionOperator')
    UnaryPercentOperator = _lazy_import(globals(), 'UnaryPercentOperator', 'aspose.words_foss.model.fields.expressions.operators.unarypercentoperator', 'UnaryPercentOperator')
    MultiplicationOperator = _lazy_import(globals(), 'MultiplicationOperator', 'aspose.words_foss.model.fields.expressions.operators.multiplicationoperator', 'MultiplicationOperator')
    DivisionOperator = _lazy_import(globals(), 'DivisionOperator', 'aspose.words_foss.model.fields.expressions.operators.divisionoperator', 'DivisionOperator')
    ExponentiationOperator = _lazy_import(globals(), 'ExponentiationOperator', 'aspose.words_foss.model.fields.expressions.operators.exponentiationoperator', 'ExponentiationOperator')
    EqualityOperator = _lazy_import(globals(), 'EqualityOperator', 'aspose.words_foss.model.fields.expressions.operators.equalityoperator', 'EqualityOperator')
    GreaterThanOrEqualToOperator = _lazy_import(globals(), 'GreaterThanOrEqualToOperator', 'aspose.words_foss.model.fields.expressions.operators.greaterthanorequaltooperator', 'GreaterThanOrEqualToOperator')
    GreaterThanOperator = _lazy_import(globals(), 'GreaterThanOperator', 'aspose.words_foss.model.fields.expressions.operators.greaterthanoperator', 'GreaterThanOperator')
    LessThanOrEqualToOperator = _lazy_import(globals(), 'LessThanOrEqualToOperator', 'aspose.words_foss.model.fields.expressions.operators.lessthanorequaltooperator', 'LessThanOrEqualToOperator')
    InequalityOperator = _lazy_import(globals(), 'InequalityOperator', 'aspose.words_foss.model.fields.expressions.operators.inequalityoperator', 'InequalityOperator')
    LessThanOperator = _lazy_import(globals(), 'LessThanOperator', 'aspose.words_foss.model.fields.expressions.operators.lessthanoperator', 'LessThanOperator')
    LeftParenthesisOperator = _lazy_import(globals(), 'LeftParenthesisOperator', 'aspose.words_foss.model.fields.expressions.operators.leftparenthesisoperator', 'LeftParenthesisOperator')
    RightParenthesisOperator = _lazy_import(globals(), 'RightParenthesisOperator', 'aspose.words_foss.model.fields.expressions.operators.rightparenthesisoperator', 'RightParenthesisOperator')


class ExpressionParser:
    class CharType(IntEnum):
        Normal = 0
        WhiteSpace = 1
        Delimiter = 2
        Currency = 3

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    def __init__(self, fieldContext: FieldContext, builder: IExpressionParserBehavior) -> None:
        self.__expression_context: ExpressionContext = None
        self.__field_context: FieldContext = fieldContext
        self.__builder: IExpressionParserBehavior = builder
        self.__execution_queue: ExecutionQueue = None
        self.__deferred_execution_queue: ExecutionQueue = None
        self.__operator_stack: OperatorStack = None
        self.__defer_execution_items: bool = False

    def build_execution_queue(self, expression: list[object]) -> ExecutionQueue:
        self.__execution_queue = ExecutionQueue()
        self.__deferred_execution_queue = ExecutionQueue()
        self.__operator_stack = OperatorStack()
        self.__defer_execution_items = False

        if len(expression) > 0:
            first = expression[0]
            first_operator = first if isinstance(first, Operator) else None
            if first_operator is not None and isinstance(first, IExecutionItem) and not first_operator.is_unary:
                return None

        for item in expression:
            operator = item if isinstance(item, Operator) else None
            if operator is not None:
                if not self.process_operator(operator):
                    return None
                continue

            execution_item = item if isinstance(item, IExecutionItem) else None
            if execution_item is not None:
                self.process_operand(execution_item)
                continue


        # If execution items are deferred at this point then being parsed expression has invalid syntax,
        # because of unclosed parenthesis.
        if self.__defer_execution_items:
            return None

        # There is no need to call ProcessDeferredExecutionQueue forcibly because the only way
        # deferred execution queue may be not empty at this point is that operator stack is not empty.
        # But this case is handled below.
        while self.__operator_stack.count > 0:
            operator = self.__operator_stack.pop()

            # if operator doesn't implement IExecutionItem, then being parsed expression has invalid syntax.
            # return None, that indicates syntax error.
            execution_item = operator if isinstance(operator, IExecutionItem) else None
            if execution_item is not None:
                self.enqueue_execution_item(execution_item)
            else:
                return None

        return self.__execution_queue

    @staticmethod
    def concatenate_number_and_function_parameters(numberParameter: str, functionParameter: FunctionParameter) -> str:
        separator = ("" if (stringutil.contains_only_whitespaces(numberParameter)
                            or stringutil.contains_only_whitespaces(functionParameter.parameter_value))
                     else formatterpal.get_number_group_separator_current())
        return numberParameter + separator + functionParameter.parameter_value

    def enqueue_execution_item(self, executionItem: IExecutionItem) -> None:
        if self.__defer_execution_items:
            self.__deferred_execution_queue.enqueue(executionItem)
        else:
            self.process_deferred_execution_queue()
            self.__execution_queue.enqueue(executionItem)

    @overload
    def evaluate_and_add_function_parameter(self, function: Function, startIndex: int, /) -> None: ...
    @overload
    def evaluate_and_add_function_parameter(self, function: Function, parameterExpression: str, /) -> None: ...
    def evaluate_and_add_function_parameter(self, function: Function, startIndex: int | str, /) -> None:
        if isinstance(startIndex, str):
            parameter_expression = startIndex
        else:
            parameter_expression = self.__expression_context.expression[
                startIndex:self.__expression_context.position].strip()

        # Try to parse a cell reference.
        if function.is_aggregate:
            cell_reference = CellReference.try_parse(self.__field_context, parameter_expression)
            if cell_reference is not None:
                function.parameters.add(cell_reference)
                return

        parameter = evaluate_expression(self.__field_context, parameter_expression)
        function.parameters.add(parameter)

    def get_char_type(self, c: str, builder: StringBuilder) -> ExpressionParser.CharType:
        if c.isspace():
            group_separator = formatterpal.get_number_group_separator_current()
            if c != group_separator:
                return ExpressionParser.CharType.WhiteSpace

        if self.is_delimiter(c, builder):
            return ExpressionParser.CharType.Delimiter

        # TODO: multiple char currency support
        currency_symbol = formatterpal.get_currency_symbol_current()
        if len(currency_symbol.encode("utf-16-le", "surrogatepass")) == 2 and c == currency_symbol:
            return ExpressionParser.CharType.Currency

        return ExpressionParser.CharType.Normal

    def get_substring_before_delimiter(self) -> str:
        builder = StringBuilder()
        white_space = False
        normal = False

        while self.__expression_context.position < len(self.__expression_context.expression):
            c = self.__expression_context.current_char
            char_type = self.get_char_type(c, builder)

            break_loop = False
            if char_type == ExpressionParser.CharType.Normal:
                if not white_space:
                    normal = True
                    builder.append(c)
                else:
                    break_loop = True
            elif char_type == ExpressionParser.CharType.WhiteSpace:
                if normal:
                    white_space = True
            elif char_type == ExpressionParser.CharType.Delimiter:
                break_loop = True
            elif char_type == ExpressionParser.CharType.Currency:
                builder.append(c)
            else:
                raise ArgumentOutOfRangeException()

            if break_loop:
                break

            self.__expression_context.next_char()

        return builder.to_string().strip()

    @staticmethod
    def is_culture_dependent_delimiter(c: str) -> bool:
        if (c != '.') and (c != ','):
            return False

        decimal_separator = formatterpal.get_decimal_separator_current()
        group_separator = formatterpal.get_number_group_separator_current()

        return (decimal_separator != c) and (group_separator != c)

    def is_delimiter(self, c: str, builder: StringBuilder) -> bool:
        if c in ('+', '-', '*', '/', '^', '>', '<', '=', '%', '(', ')', '\\'):
            return True

        if (self.__builder.is_delimiter(c, self.__expression_context.expression,
                                        self.__expression_context.position, builder)
                or ExpressionParser.is_culture_dependent_delimiter(c)):
            self.__expression_context.next_char()
            return True

        return False

    @staticmethod
    def is_unary_minus_operator_at_index(expression: list[object], index: int) -> bool:
        item = expression[index] if index < len(expression) else None
        return isinstance(item, UnaryMinusOperator)

    @staticmethod
    def join_sequenced_unary_minus_operators(expression: list[object]) -> list[object]:
        result: list[object] = []

        i = 0
        while i < len(expression):
            if (ExpressionParser.is_unary_minus_operator_at_index(expression, i)
                    and ExpressionParser.is_unary_minus_operator_at_index(expression, i + 1)):
                # Skip both minus operators
                i += 2
                continue

            result.append(expression[i])
            i += 1

        return result

    @overload
    @staticmethod
    def parse(fieldContext: FieldContext, expression: str, builder: IExpressionParserBehavior, /) -> ExecutionQueue: ...
    @overload
    @staticmethod
    def parse(self, exp: str, /) -> ExecutionQueue: ...
    @staticmethod
    def parse(fieldContext: FieldContext | str, expression: str = ..., builder: IExpressionParserBehavior = ..., /) -> ExecutionQueue:
        if isinstance(fieldContext, ExpressionParser):
            return fieldContext.__parse(expression)
        parser = ExpressionParser(fieldContext, builder)
        return parser.__parse(expression)

    def __parse(self, exp: str) -> ExecutionQueue:
        expression = self.parse_expression(exp)
        if expression is None:
            return None

        expression = self.__builder.normalize_expression(expression, self.__field_context)
        if expression is None:
            return None

        expression = ExpressionParser.join_sequenced_unary_minus_operators(expression)

        queue = self.build_execution_queue(expression)
        if queue is None:
            return None

        return self.__builder.normalize_execution_queue(queue, self.__field_context, exp)

    @staticmethod
    def parse_constant(operand: str) -> IExecutionItem:
        return DoubleConstant.try_parse(operand)

    def parse_expression(self, expression: str) -> list[object]:
        self.__expression_context = ExpressionContext(expression)
        result: list[object] = []
        is_first_operator = True

        while not self.__expression_context.is_eof:
            # Skip an optional equality sign at the beginning of the expression.
            if (self.__expression_context.position == 0) and (self.__expression_context.current_char == '='):
                self.__expression_context.next_char()

                # WORDSNET-5301 Conditional field is "< =" instead of "<=" in expression.
                if self.__expression_context.is_eof:
                    return None

            self.__expression_context.skip_whitespace()

            if self.__expression_context.is_eof or self.__expression_context.current_char == '\\':
                break

            operator = self.parse_operator(is_first_operator)
            if operator is not None:
                result.append(operator)
                is_first_operator = not operator.is_right_parenthesis
            else:
                operand = self.parse_operand()
                result.append(operand)
                is_first_operator = False

        return result

    @staticmethod
    def parse_function(operand: str) -> Function:
        factories = {
            "ABS": AbsFunction,
            "AND": AndFunction,
            "AVERAGE": AverageFunction,
            "COUNT": CountFunction,
            "DEFINED": DefinedFunction,
            "FALSE": FalseFunction,
            "IF": IfFunction,
            "INT": IntFunction,
            "MAX": MaxFunction,
            "MIN": MinFunction,
            "MOD": ModFunction,
            "NOT": NotFunction,
            "OR": OrFunction,
            "PRODUCT": ProductFunction,
            "ROUND": RoundFunction,
            "SIGN": SignFunction,
            "SUM": SumFunction,
            "TRUE": TrueFunction,
        }
        factory = factories.get(operand.upper())
        return factory() if factory is not None else None

    def parse_function_parameters(self, function: Function) -> None:
        no_string = True
        nesting_level = 0

        list_separator = formatterpal.get_list_separator_current()
        number_group_separator = formatterpal.get_number_group_separator_current()

        all_special_chars = ['"', '(', ')', list_separator]

        check_numbers = list_separator == number_group_separator

        quote_char = ['"']

        self.__expression_context.next_char()
        start_index = self.__expression_context.position
        number_parameter = ''
        special_chars = all_special_chars
        while not self.__expression_context.is_eof:
            # tries to find a next special char
            if not self.__expression_context.find_any(special_chars):
                break

            current = self.__expression_context.current_char
            if current == '"':
                # all special chars before the next quote are ignored, so we don't need to look for them
                special_chars = quote_char if no_string else all_special_chars
                no_string = not no_string
            elif current == '(':
                nesting_level += 1
            elif current == ')':
                if nesting_level == 0:
                    if check_numbers:
                        number_parameter = self.process_parameter(function, start_index, number_parameter)
                    else:
                        self.evaluate_and_add_function_parameter(function, start_index)

                    self.__expression_context.next_char()
                    if stringutil.has_chars(number_parameter):
                        self.evaluate_and_add_function_parameter(function, number_parameter)

                    return
                else:
                    nesting_level -= 1
            else:
                # in case of any list separator chars
                if nesting_level == 0:
                    if check_numbers:
                        number_parameter = self.process_parameter(function, start_index, number_parameter)
                    else:
                        self.evaluate_and_add_function_parameter(function, start_index)

                    start_index = self.__expression_context.position + 1

            self.__expression_context.next_char()

        if stringutil.has_chars(number_parameter):
            self.evaluate_and_add_function_parameter(function, number_parameter)

        self.evaluate_and_add_function_parameter(function, start_index)

    def parse_operand(self) -> IExecutionItem:
        operand = self.get_substring_before_delimiter()

        function_item = self.parse_function(operand)
        if function_item is not None:
            # WORDSNET-13860 Whitespace between function name and opening parenthesis.
            self.__expression_context.skip_whitespace()

            if (not self.__expression_context.is_eof) and (self.__expression_context.current_char == '('):
                self.parse_function_parameters(function_item)

            return function_item

        # A numeric constant?
        execution_item = self.parse_constant(operand)
        if execution_item is not None:
            return execution_item

        # Nothing worked above, so treat it as a string constant.
        return StringConstant(operand)

    def parse_operator(self, isFirstOperator: bool) -> Operator:
        ctx = self.__expression_context

        if ctx.compare_and_advance_if_successful("+"):
            return AdditionOperator()

        if ctx.compare_and_advance_if_successful("-"):
            if isFirstOperator:
                return UnaryMinusOperator()
            else:
                return SubtractionOperator()

        if ctx.compare_and_advance_if_successful("%"):
            return UnaryPercentOperator()

        if ctx.compare_and_advance_if_successful("*"):
            return MultiplicationOperator()

        if ctx.compare_and_advance_if_successful("/"):
            return DivisionOperator()

        if ctx.compare_and_advance_if_successful("^"):
            return ExponentiationOperator()

        if ctx.compare_and_advance_if_successful("="):
            return EqualityOperator()

        if ctx.compare_and_advance_if_successful(">="):
            return GreaterThanOrEqualToOperator()

        if ctx.compare_and_advance_if_successful(">"):
            return GreaterThanOperator()

        if ctx.compare_and_advance_if_successful("<="):
            return LessThanOrEqualToOperator()

        if ctx.compare_and_advance_if_successful("<>"):
            return InequalityOperator()

        if ctx.compare_and_advance_if_successful("<"):
            return LessThanOperator()

        if ctx.compare_and_advance_if_successful("("):
            return LeftParenthesisOperator()

        if ctx.compare_and_advance_if_successful(")"):
            return RightParenthesisOperator()

        return None

    def process_deferred_execution_queue(self) -> None:
        while self.__deferred_execution_queue.count != 0:
            self.__execution_queue.enqueue(self.__deferred_execution_queue.dequeue())

    def process_operand(self, operand: IExecutionItem) -> None:
        # Parentheses can not contain not double constant operand to be interpreted as unary minus operator.
        if self.__defer_execution_items and not isinstance(operand, DoubleConstant):
            self.__defer_execution_items = False

        self.enqueue_execution_item(operand)

    def process_operator(self, operator: Operator) -> bool:
        if operator.is_left_parenthesis:
            # If execution items are deferred already then deferred execution items must be flushed because parentheses
            # may be interpreted as unary minus operator only when contain nothing but double constant optionally in
            # conjunction with unary non-minus operators, that is they can not contain nested parentheses in this case.
            if self.__defer_execution_items:
                self.process_deferred_execution_queue()
            else:
                self.__defer_execution_items = True

        if (self.__operator_stack.count == 0) or operator.is_left_parenthesis:
            self.__operator_stack.push(operator)
            return True

        if operator.is_right_parenthesis:
            while self.__operator_stack.count > 0:
                stack_operator = self.__operator_stack.pop()
                if not stack_operator.is_left_parenthesis:
                    execution_item = stack_operator if isinstance(stack_operator, IExecutionItem) else None

                    if execution_item is not None:
                        self.enqueue_execution_item(execution_item)
                    else:
                        return False
                else:
                    if self.__defer_execution_items:
                        # Parentheses are interpreted as unary minus operator, so add it.
                        self.__defer_execution_items = False
                        self.enqueue_execution_item(UnaryMinusOperator(True))

                    return True

            return True

        # Parentheses can not contain not unary or unary minus operator to be interpreted as unary minus operator.
        if self.__defer_execution_items and (not operator.is_unary or operator.is_unary_minus):
            self.__defer_execution_items = False

        while self.__operator_stack.count > 0:
            if operator.order >= self.__operator_stack.peek().order:
                self.enqueue_execution_item(self.__operator_stack.pop())
            else:
                break

        self.__operator_stack.push(operator)
        return True

    def process_parameter(self, function: Function, startIndex: int, numberParameter: str) -> str:
        parameter_expression = self.__expression_context.expression[
            startIndex:self.__expression_context.position]
        function_parameter = FunctionParameter(parameter_expression)
        # check whether parameter is not a number
        if not function_parameter.is_number:
            # WORDSNET-19391 Handle a situation when list separator == group separator and the expression continues.
            if function_parameter.contains_operator and function_parameter.number_of_digits_at_start == 3:
                return self.concatenate_number_and_function_parameters(numberParameter, function_parameter)

            if stringutil.has_chars(numberParameter):
                self.evaluate_and_add_function_parameter(function, numberParameter)

            self.evaluate_and_add_function_parameter(function, function_parameter.parameter_value)
            return ''

        # check whether parameter isn't a next number part but a start of next number.
        if (function_parameter.is_space_before or function_parameter.is_currency_at_start
                or function_parameter.is_negative or function_parameter.length_of_integer_part < 3):
            if stringutil.has_chars(numberParameter):
                self.evaluate_and_add_function_parameter(function, numberParameter)

            numberParameter = function_parameter.parameter_value
        else:
            numberParameter = self.concatenate_number_and_function_parameters(numberParameter, function_parameter)

        # check whether parameter is a last part of number
        if (function_parameter.is_currency_at_end or function_parameter.is_fractional
                or function_parameter.is_space_after):
            self.evaluate_and_add_function_parameter(function, numberParameter)
            return ''

        return numberParameter
