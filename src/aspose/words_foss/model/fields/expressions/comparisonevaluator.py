from __future__ import annotations

import re
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.expressions.constants.booleanconstant import BooleanConstant
    from aspose.words_foss.model.fields.comparisonexpression import ComparisonExpression
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
    from aspose.words_foss.model.fields.expressions.fieldcontext import FieldContext
    from aspose.words_foss.model.fields.expressions.referenceexpressionresult import ReferenceExpressionResult
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
    from aspose.words_foss.model.fields.expressions import expressionevaluator
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.document import wordutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    BooleanConstant = _lazy_import(globals(), 'BooleanConstant', 'aspose.words_foss.model.fields.expressions.constants.booleanconstant', 'BooleanConstant')
    ComparisonExpression = _lazy_import(globals(), 'ComparisonExpression', 'aspose.words_foss.model.fields.comparisonexpression', 'ComparisonExpression')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')
    FieldContext = _lazy_import(globals(), 'FieldContext', 'aspose.words_foss.model.fields.expressions.fieldcontext', 'FieldContext')
    ReferenceExpressionResult = _lazy_import(globals(), 'ReferenceExpressionResult', 'aspose.words_foss.model.fields.expressions.referenceexpressionresult', 'ReferenceExpressionResult')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')
    expressionevaluator = _lazy_import(globals(), 'expressionevaluator', 'aspose.words_foss.model.fields.expressions', 'expressionevaluator')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.fields.expressions.icomparisonexpression import IComparisonExpression


def _utf16_units(text: str) -> str:
    # .NET strings are UTF-16: a character outside the BMP is two code units.
    units = []
    for ch in text:
        code = ord(ch)
        if code > 0xFFFF:
            code -= 0x10000
            units.append(chr(0xD800 + (code >> 10)))
            units.append(chr(0xDC00 + (code & 0x3FF)))
        else:
            units.append(ch)
    return "".join(units)


class ComparisonEvaluator:
    __word_wildcard: str = "*"
    __word_single_wildcard: str = "?"
    __regex_wildcard: str = ".*"
    __regex_single_wildcard: str = "."
    __regex_unicode_designator: str = r"\u"
    __regex_string_start_designator: str = r"\A"
    # .NET's \z (the very end of the string) is Python's \Z.
    __regex_string_end_designator: str = r"\Z"

    class ComparisonExpressionBag:
        def __init__(self, arg: IComparisonExpression) -> None:
            self.__is_left_expression_in_quotation_marks = False
            self.__is_right_expression_in_quotation_marks = False

            left_argument = arg.left_expression_argument
            if left_argument is not None:
                self.__left_expression = left_argument.get_normalized_text(True)
                self.__is_left_expression_in_quotation_marks = self.is_in_quotation_marks(
                    arg.left_expression, arg.left_expression_argument)
            else:
                # Left expression argument may be missed, i.e. IF = "right" "true" "false".
                self.__left_expression = arg.left_expression

            self.__comparison_operator = arg.comparison_operator

            right_argument = arg.right_expression_argument
            if right_argument is not None:
                self.__right_expression = right_argument.get_normalized_text(True)
                self.__is_right_expression_in_quotation_marks = self.is_in_quotation_marks(
                    arg.right_expression, arg.right_expression_argument)
            else:
                # Right expression argument may be missed, i.e. IF "right" "true" "false".
                self.__right_expression = arg.right_expression

        @property
        def comparison_operator(self) -> str:
            return self.__comparison_operator

        @staticmethod
        def is_in_quotation_marks(expression: str, argument: FieldArgument) -> bool:
            if not wordutil.is_in_quotation_marks(expression):
                return False

            if fieldutil.ends_with_field_end(argument.range):
                return False

            return True

        @property
        def is_left_expression_in_quotation_marks(self) -> bool:
            return self.__is_left_expression_in_quotation_marks

        @property
        def is_right_expression_in_quotation_marks(self) -> bool:
            return self.__is_right_expression_in_quotation_marks

        @property
        def left_expression(self) -> str:
            return self.__left_expression

        @property
        def right_expression(self) -> str:
            return self.__right_expression

    def __init__(self, field: Field, expression: ComparisonEvaluator.ComparisonExpressionBag) -> None:
        self.__expression: ComparisonEvaluator.ComparisonExpressionBag = expression
        self.__field_context: FieldContext = FieldContext(field)

    def compare_doubles(self, leftOperand: float, rightOperand: float) -> bool:
        comparison_operator = self.__expression.comparison_operator
        if comparison_operator == "=":
            return leftOperand == rightOperand
        if comparison_operator == "<>":
            return leftOperand != rightOperand
        if comparison_operator == ">":
            return leftOperand > rightOperand
        if comparison_operator == "<":
            return leftOperand < rightOperand
        if comparison_operator == ">=":
            return leftOperand >= rightOperand
        if comparison_operator == "<=":
            return leftOperand <= rightOperand
        raise ArgumentOutOfRangeException()

    def compare_strings(self, leftOperand: str, rightOperand: str, areWildcardsAllowed: bool) -> bool:
        # The comparison operator should be '=' or '<>' in order to use wildcards.
        areWildcardsAllowed = areWildcardsAllowed and (self.is_equality_operator or self.is_inequality_operator)

        # OOXML states that wildcards are only allowed in the left-hand expression, but Word (as well as its help)
        # shows only the right-hand expression may have them.
        has_wildcards = (self.__word_single_wildcard in rightOperand) or (self.__word_wildcard in rightOperand)

        if not areWildcardsAllowed or not has_wildcards:
            # WORDSNET-4640 Use the StringSort order for comparing.
            return self.compare_doubles(stringutil.compare_string_sort(leftOperand, rightOperand), 0)

        # WORDSNET-5692 Replacing self-written wildcard search algorithm with Regex-based one.
        # The pattern is dynamic, so it is compiled for this call only.
        pattern = ComparisonEvaluator.get_regex_pattern(rightOperand, leftOperand)
        return (re.search(pattern, _utf16_units(leftOperand)) is not None) == self.is_equality_operator

    @staticmethod
    def evaluate(field: Field, expression: IComparisonExpression) -> Constant:
        custom_evaluator = field.fetch_document().field_options.comparison_expression_evaluator
        if custom_evaluator is not None:
            result = custom_evaluator.evaluate(
                field,
                ComparisonExpression(
                    expression.left_expression,
                    expression.comparison_operator,
                    expression.right_expression,
                ),
            )

            if result is not None:
                if not result.error_message:
                    return BooleanConstant(result.result)
                return ErrorConstant(result.error_message)

        comparison_evaluator = ComparisonEvaluator(
            field,
            ComparisonEvaluator.ComparisonExpressionBag(expression),
        )

        return comparison_evaluator.evaluate_core()

    def evaluate_core(self) -> Constant:
        bag = self.__expression

        if bag.left_expression is None:
            return ErrorConstant("Error! Missing test condition.")

        if bag.comparison_operator is None:
            return BooleanConstant(True)

        if not ComparisonEvaluator.is_operator_valid(bag.comparison_operator):
            return ErrorConstant("Error! Unknown op code for conditional.")

        if bag.right_expression is None:
            return ErrorConstant("Error! Missing second part of test condition.")

        right_result = None
        left_result = None

        if bag.is_left_expression_in_quotation_marks and bag.is_right_expression_in_quotation_marks:
            left_result = StringConstant(bag.left_expression)
            right_result = StringConstant(bag.right_expression)
        elif bag.is_left_expression_in_quotation_marks:
            left_result = StringConstant(bag.left_expression)
            right_result = self.resolve_bookmark(bag.right_expression)
        elif bag.is_right_expression_in_quotation_marks:
            left_result = self.resolve_bookmark(bag.left_expression)
            if left_result is not None:
                right_result = StringConstant(bag.right_expression)
            else:
                left_result = expressionevaluator.evaluate_reference_expression(
                    self.__field_context,
                    bag.left_expression,
                    False,
                )

                right_result = expressionevaluator.evaluate_reference_expression(
                    self.__field_context,
                    bag.right_expression,
                )
        else:
            left_result_info = self.resolve_bookmark_or_evaluate_reference_expression(bag.left_expression)
            right_result_info = self.resolve_bookmark_or_evaluate_reference_expression(bag.right_expression)

            if (left_result_info is None or not left_result_info.has_leading_minus_operator
                    or right_result_info is None or not right_result_info.has_leading_minus_operator):
                if left_result_info is not None:
                    left_result = left_result_info.result

                if right_result_info is not None:
                    right_result = right_result_info.result

        left_result = ComparisonEvaluator.validate_result(left_result, bag.left_expression)
        right_result = ComparisonEvaluator.validate_result(right_result, bag.right_expression)

        is_left_result_string_constant = isinstance(left_result, StringConstant)
        is_right_result_string_constant = isinstance(right_result, StringConstant)
        if is_left_result_string_constant or is_right_result_string_constant:
            left_operand = left_result.value_string if is_left_result_string_constant else bag.left_expression
            right_operand = right_result.value_string if is_right_result_string_constant else bag.right_expression
            # char.IsDigit of a UTF-16 unit: a surrogate is never a digit.
            are_wildcards_allowed = (
                bag.is_right_expression_in_quotation_marks
                or not right_operand
                or not (ord(right_operand[0]) <= 0xFFFF and right_operand[0].isdecimal())
            )
            return BooleanConstant(self.compare_strings(left_operand, right_operand, are_wildcards_allowed))

        return BooleanConstant(self.compare_doubles(left_result.value_double, right_result.value_double))

    @staticmethod
    def get_regex_pattern(wordPattern: str, leftOperand: str) -> str:
        word_wildcard = ComparisonEvaluator.__word_wildcard
        word_single_wildcard = ComparisonEvaluator.__word_single_wildcard

        builder = StringBuilder(ComparisonEvaluator.__regex_string_start_designator)
        work_word_pattern = _utf16_units(wordPattern)
        word_pattern_length = len(work_word_pattern)
        left_length = len(_utf16_units(leftOperand))
        is_first_wildcard = True
        need_leave_loop = False
        loop_count = 0
        first_wildcard_index = work_word_pattern.find(word_wildcard)

        # If firstWildcard is in the center of the word (not first or last symbol)
        if 0 < first_wildcard_index < word_pattern_length - 1:
            # If after * there is any symbol and length of the leftOperand equal length of the part wordPattern before * then add symbol ?
            # that regex always will be false
            if left_length == first_wildcard_index:
                work_word_pattern = work_word_pattern.replace(word_wildcard, word_single_wildcard)
            # Word ignores only one symbol after Wildcard - equal simple *
            elif first_wildcard_index == word_pattern_length - 2:
                work_word_pattern = work_word_pattern[:word_pattern_length - 1]
            # WildcardIndex and index of last symbol leftOperand are the same
            elif first_wildcard_index == left_length - 1:
                # All symbols after Wildcard Word ignores in this case - remove these symbols for correct regex
                work_word_pattern = work_word_pattern[:first_wildcard_index + 1]
            # Create specific regex
            else:
                # If WildcardIndex > 0 need specific logic
                if first_wildcard_index > 1:
                    # Word ignores some symbols after *. Symbols count is count of symbols before *
                    # Example cvb*dfd equal cvb* or cvb*dfhgjkl equal cvb*gjkl
                    remove_count = len(work_word_pattern) - 1 - first_wildcard_index
                    if remove_count > first_wildcard_index:
                        remove_count = first_wildcard_index

                    work_word_pattern = (work_word_pattern[:first_wildcard_index + 1]
                                         + work_word_pattern[first_wildcard_index + 1 + remove_count:])
                else:
                    left_symbols_after_wildcard_count = left_length - first_wildcard_index - 1
                    word_pattern_symbols_after_wildcard_count = len(work_word_pattern) - first_wildcard_index - 1
                    # Get length of the part wordPattern after * - length of the part wordPattern after * position
                    remove_count = word_pattern_symbols_after_wildcard_count - left_symbols_after_wildcard_count

                    # First symbol after * always doesn't matter
                    if remove_count <= 0:
                        remove_count = 1

                    # Create strange regex
                    if first_wildcard_index + 1 + remove_count > len(work_word_pattern):
                        raise ArgumentOutOfRangeException("count")
                    work_word_pattern = (work_word_pattern[:first_wildcard_index + 1]
                                         + work_word_pattern[first_wildcard_index + 1 + remove_count:])

        # Prepare Regex
        for ch in work_word_pattern:
            if ch == word_wildcard:
                if is_first_wildcard:
                    builder.append(ComparisonEvaluator.__regex_wildcard)
                    is_first_wildcard = False
                else:
                    # Second and other "*" is simple symbols (not Wildcard)
                    builder.append(ComparisonEvaluator.__regex_unicode_designator)
                    builder.append(formatterpal.int_to_str_x_4(ord(ch)))

                # Only if wildcard at the end of string need leave loop
                need_leave_loop = loop_count == word_pattern_length - 1
            elif ch == word_single_wildcard:
                builder.append(ComparisonEvaluator.__regex_single_wildcard)
            else:
                builder.append(ComparisonEvaluator.__regex_unicode_designator)
                builder.append(formatterpal.int_to_str_x_4(ord(ch)))

            loop_count += 1
            if need_leave_loop:
                break

        builder.append(ComparisonEvaluator.__regex_string_end_designator)
        return builder.to_string()

    @property
    def is_equality_operator(self) -> bool:
        return self.__expression.comparison_operator == "="

    @property
    def is_inequality_operator(self) -> bool:
        return self.__expression.comparison_operator == "<>"

    @staticmethod
    def is_operator_valid(comparisonOperator: str) -> bool:
        return comparisonOperator in ("=", "<>", ">", "<", ">=", "<=")

    @staticmethod
    def is_valid_constant(constant: Constant) -> bool:
        if constant is None:
            return False

        if constant.is_error:
            return False

        if isinstance(constant, BooleanConstant):
            return False

        return True

    def resolve_bookmark(self, bookmarkName: str) -> StringConstant:
        bookmark = fieldutil.get_cached_bookmark(self.__field_context.field, bookmarkName)
        if bookmark is not None:
            return StringConstant(bookmark.get_text(True))
        return None

    def resolve_bookmark_or_evaluate_reference_expression(self, expression: str) -> ReferenceExpressionResult:
        bookmark = self.resolve_bookmark(expression)
        if bookmark is not None:
            expression = bookmark.value_string

        result = expressionevaluator.evaluate_reference_expression_with_info(
            self.__field_context,
            expression,
            True,
        )

        if result is not None:
            return result

        if bookmark is not None:
            return ReferenceExpressionResult(bookmark, False)

        return None

    @staticmethod
    def validate_result(constant: Constant, expression: str) -> Constant:
        if ComparisonEvaluator.is_valid_constant(constant):
            return constant
        return StringConstant(expression)