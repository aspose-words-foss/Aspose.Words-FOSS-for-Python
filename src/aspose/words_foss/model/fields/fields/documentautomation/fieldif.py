from __future__ import annotations

import re


from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.expressions.icomparisonexpression import IComparisonExpression
from aspose.words_foss.model.fields.fields.mailmerge.imergefieldsurrogate import IMergeFieldSurrogate
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.expressions.comparisonevaluator import ComparisonEvaluator
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.fields.fieldchildupdatestage import FieldChildUpdateStage
    from aspose.words_foss.model.fields.fieldcode.fieldcode import FieldCode
    from aspose.words_foss.model.fields.fields.documentautomation.fieldifcomparisonresult import FieldIfComparisonResult
    from aspose.words_foss.model.fields.fields.documentautomation.fieldifhyperlinkformattingmodifier import FieldIfHyperlinkFormattingModifier
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.update.fieldupdatestrategy import FieldUpdateStrategy
    from aspose.words_foss.model.fields.fieldcode.ifieldargument import IFieldArgument
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.document.wordutil import trim_double_quotes
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    ComparisonEvaluator = _lazy_import(globals(), 'ComparisonEvaluator', 'aspose.words_foss.model.fields.expressions.comparisonevaluator', 'ComparisonEvaluator')
    FieldChildUpdateStage = _lazy_import(globals(), 'FieldChildUpdateStage', 'aspose.words_foss.model.fields.fieldchildupdatestage', 'FieldChildUpdateStage')
    FieldIfComparisonResult = _lazy_import(globals(), 'FieldIfComparisonResult', 'aspose.words_foss.model.fields.fields.documentautomation.fieldifcomparisonresult', 'FieldIfComparisonResult')
    FieldIfHyperlinkFormattingModifier = _lazy_import(globals(), 'FieldIfHyperlinkFormattingModifier', 'aspose.words_foss.model.fields.fields.documentautomation.fieldifhyperlinkformattingmodifier', 'FieldIfHyperlinkFormattingModifier')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    FieldUpdateStrategy = _lazy_import(globals(), 'FieldUpdateStrategy', 'aspose.words_foss.model.fields.update.fieldupdatestrategy', 'FieldUpdateStrategy')
    trim_double_quotes = _lazy_import(globals(), 'trim_double_quotes', 'aspose.words_foss.model.document.wordutil', 'trim_double_quotes')


class FieldIf(Field, IMergeFieldSurrogate):
    __true_result_argument_index: int = 3
    __false_result_argument_index: int = 4
    __left_expression_argument_index: int = 0
    __comparison_operator_argument_index: int = 1
    __right_expression_argument_index: int = 2
    __true_text_argument_index: int = 3
    __false_text_argument_index: int = 4

    class FieldIfComparisonExpression(IComparisonExpression):
        class FieldIfArgumentsBundle:
            def __init__(self, leftExpressionArgument: FieldArgument, leftExpression: str, comparisonOperator: str, rightExpressionArgument: FieldArgument, rightExpression: str, trueResultArgument: FieldArgument, falseResultArgument: FieldArgument) -> None:
                self.__left_expression = leftExpression
                self.__comparison_operator = comparisonOperator
                self.__right_expression = rightExpression
                self.__true_result_argument = trueResultArgument
                self.__false_result_argument = falseResultArgument
                self.__left_expression_argument = leftExpressionArgument
                self.__right_expression_argument = rightExpressionArgument

            @property
            def comparison_operator(self) -> str:
                return self.__comparison_operator

            @property
            def false_result_argument(self) -> FieldArgument:
                return self.__false_result_argument

            @property
            def left_expression(self) -> str:
                return self.__left_expression

            @property
            def left_expression_argument(self) -> FieldArgument:
                return self.__left_expression_argument

            @property
            def right_expression(self) -> str:
                return self.__right_expression

            @property
            def right_expression_argument(self) -> FieldArgument:
                return self.__right_expression_argument

            @property
            def true_result_argument(self) -> FieldArgument:
                return self.__true_result_argument

        __match_number: re.Pattern[str] = re.compile(r"^[0-9]+$")

        def __init__(self, fieldCode: FieldCode) -> None:
            default_arguments = FieldIf.FieldIfComparisonExpression.FieldIfArgumentsBundle(
                fieldCode.get_argument(FieldIf._FieldIf__left_expression_argument_index),
                fieldCode.get_argument_as_string(FieldIf._FieldIf__left_expression_argument_index, False),
                fieldCode.get_argument_as_string(FieldIf._FieldIf__comparison_operator_argument_index, False),
                fieldCode.get_argument(FieldIf._FieldIf__right_expression_argument_index),
                fieldCode.get_argument_as_string(FieldIf._FieldIf__right_expression_argument_index, False),
                fieldCode.get_argument(FieldIf._FieldIf__true_result_argument_index),
                fieldCode.get_argument(FieldIf._FieldIf__false_result_argument_index))

            arguments = FieldIf.FieldIfComparisonExpression.try_missed_left_expression(fieldCode, default_arguments)
            if arguments is None:
                arguments = FieldIf.FieldIfComparisonExpression.try_missed_operator_and_right_expression(fieldCode, default_arguments)
            if arguments is None:
                arguments = default_arguments
            self.__arguments = arguments

        @property
        def comparison_operator(self) -> str:
            return self.__arguments.comparison_operator

        @property
        def false_result_argument(self) -> FieldArgument:
            return self.__arguments.false_result_argument

        @property
        def left_expression(self) -> str:
            return self.__arguments.left_expression

        @property
        def left_expression_argument(self) -> FieldArgument:
            return self.__arguments.left_expression_argument

        @property
        def right_expression(self) -> str:
            return self.__arguments.right_expression

        @property
        def right_expression_argument(self) -> FieldArgument:
            return self.__arguments.right_expression_argument

        @property
        def true_result_argument(self) -> FieldArgument:
            return self.__arguments.true_result_argument

        @staticmethod
        def try_missed_left_expression(fieldCode: FieldCode, defaultArguments: FieldIf.FieldIfComparisonExpression.FieldIfArgumentsBundle) -> FieldIf.FieldIfComparisonExpression.FieldIfArgumentsBundle:
            if len(fieldCode.arguments) < 2:
                return None

            if ComparisonEvaluator.is_operator_valid(defaultArguments.comparison_operator):
                return None

            if not ComparisonEvaluator.is_operator_valid(defaultArguments.left_expression):
                return None

            return FieldIf.FieldIfComparisonExpression.FieldIfArgumentsBundle(
                None,
                "",
                "=",
                None,
                "",
                fieldCode.get_argument(1),
                fieldCode.get_argument(1))

        @staticmethod
        def try_missed_operator_and_right_expression(fieldCode: FieldCode, defaultArguments: FieldIf.FieldIfComparisonExpression.FieldIfArgumentsBundle) -> FieldIf.FieldIfComparisonExpression.FieldIfArgumentsBundle:
            if len(fieldCode.arguments) < 2:
                return None

            if ComparisonEvaluator.is_operator_valid(defaultArguments.comparison_operator):
                return None

            if FieldIf.FieldIfComparisonExpression.__match_number.search(defaultArguments.left_expression) is not None:
                return None

            return FieldIf.FieldIfComparisonExpression.FieldIfArgumentsBundle(
                None,
                "",
                "=",
                None,
                "",
                fieldCode.get_argument(1),
                fieldCode.get_argument(1))

    def __init__(self, *args) -> None:
        self.__comparison_result = None
        super().__init__(*args)

    def can_work_as_merge_field(self) -> bool:
        return False

    @property
    def comparison_operator(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldIf.__comparison_operator_argument_index)

    @comparison_operator.setter
    def comparison_operator(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldIf.__comparison_operator_argument_index, value)

    def ensure_comparison_result(self) -> None:
        if self.__comparison_result is not None:
            return

        self.__comparison_result = self.evaluate_comparison_result()

    def evaluate_comparison_result(self) -> Constant:
        comparison = self.get_comparison_expression()
        return ComparisonEvaluator.evaluate(self, comparison)

    def evaluate_condition(self) -> FieldIfComparisonResult:
        result = self.evaluate_comparison_result()
        if result.is_error:
            return FieldIfComparisonResult.Error
        return FieldIfComparisonResult.True_ if result.value_boolean else FieldIfComparisonResult.False_

    @property
    def false_result_argument(self) -> FieldArgument:
        comparison_expression = self.get_comparison_expression()
        return comparison_expression.false_result_argument

    @property
    def false_text(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldIf.__false_text_argument_index)

    @false_text.setter
    def false_text(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldIf.__false_text_argument_index, value)

    def get_child_fields_update_strategy_in_argument(self, argument: IFieldArgument) -> FieldUpdateStrategy:
        stage = self.update_context.child_update_stage
        if stage == FieldChildUpdateStage.Permanent:
            if (argument is not self.true_result_argument) and (argument is not self.false_result_argument):
                return FieldUpdateStrategy.Update
            return FieldUpdateStrategy.Defer
        elif stage == FieldChildUpdateStage.Conditional:
            if (argument is not self.true_result_argument) and (argument is not self.false_result_argument):
                return FieldUpdateStrategy.Defer

            self.ensure_comparison_result()

            if (not self.__comparison_result.is_error) and (argument is self.result_argument):
                return FieldUpdateStrategy.Update
            return FieldUpdateStrategy.Reject
        else:
            raise ArgumentOutOfRangeException()

    def get_comparison_expression(self) -> FieldIf.FieldIfComparisonExpression:
        return FieldIf.FieldIfComparisonExpression(self.field_code_cache)

    def get_merge_field_name(self) -> str:
        field_name = self.true_result_argument.get_normalized_text()
        return trim_double_quotes(field_name).lstrip('{').rstrip('}')

    def get_result_modifier(self) -> INodeModifier:
        return FieldIfHyperlinkFormattingModifier(self.fetch_document())

    def invalidate_comparison_result(self) -> None:
        self.__comparison_result = None

    def is_merge_value_required(self) -> bool:
        return False

    @property
    def left_expression(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldIf.__left_expression_argument_index, False)

    @left_expression.setter
    def left_expression(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldIf.__left_expression_argument_index, value)

    def notify_child_field_updated(self, argument: IFieldArgument) -> None:
        comparison_expression = self.get_comparison_expression()
        if (argument is comparison_expression.left_expression_argument) or (argument is comparison_expression.right_expression_argument):
            self.invalidate_comparison_result()

        super().notify_child_field_updated(argument)

    def parse_field_code(self) -> None:
        # WORDSNET-12193 Ensures separator before parse field code.
        self.ensure_separator(True)

        super().parse_field_code()

    @property
    def result_argument(self) -> FieldArgument:

        if self.__comparison_result.value_boolean:
            return self.true_result_argument
        return self.false_result_argument

    @property
    def right_expression(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldIf.__right_expression_argument_index, False)

    @right_expression.setter
    def right_expression(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldIf.__right_expression_argument_index, value)

    @property
    def supports_conditional_update(self) -> bool:
        return not self.is_in_header_footer

    @property
    def true_result_argument(self) -> FieldArgument:
        comparison_expression = self.get_comparison_expression()
        return comparison_expression.true_result_argument

    @property
    def true_text(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldIf.__true_text_argument_index)

    @true_text.setter
    def true_text(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldIf.__true_text_argument_index, value)

    def update_core(self) -> FieldUpdateAction:
        self.ensure_comparison_result()

        if not self.__comparison_result.is_error:
            action = FieldUpdateActionApplyResult(self, self.result_argument)
        else:
            action = FieldUpdateActionInsertErrorMessage(self, self.__comparison_result.value_string)

        self.invalidate_comparison_result()  # Comparison result should not be used on next update if any.

        return action