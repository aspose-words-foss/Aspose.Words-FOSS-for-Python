from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldcode import FieldCode
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.expressions.comparisonevaluator import ComparisonEvaluator
    from aspose.words_foss.model.fields.fieldcode.fieldcodecomparison import FieldCodeComparison
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
else:
    ComparisonEvaluator = _lazy_import(globals(), 'ComparisonEvaluator', 'aspose.words_foss.model.fields.expressions.comparisonevaluator', 'ComparisonEvaluator')
    FieldCodeComparison = _lazy_import(globals(), 'FieldCodeComparison', 'aspose.words_foss.model.fields.fieldcode.fieldcodecomparison', 'FieldCodeComparison')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')


class FieldCompare(Field):
    __left_expression_argument_index: int = 0
    __comparison_operator_argument_index: int = 1
    __right_expression_argument_index: int = 2

    @property
    def comparison_operator(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__comparison_operator_argument_index)

    @comparison_operator.setter
    def comparison_operator(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__comparison_operator_argument_index, value)

    @property
    def left_expression(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__left_expression_argument_index, False)

    @left_expression.setter
    def left_expression(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__left_expression_argument_index, value)

    @property
    def right_expression(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__right_expression_argument_index, False)

    @right_expression.setter
    def right_expression(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__right_expression_argument_index, value)

    def update_core(self) -> FieldUpdateAction:
        field_code = FieldCodeComparison(self.field_code_cache)

        result = ComparisonEvaluator.evaluate(self, field_code)

        if not result.is_error:
            return FieldUpdateActionApplyResult(self, result)
        else:
            return FieldUpdateActionInsertErrorMessage(self, result.value_string)