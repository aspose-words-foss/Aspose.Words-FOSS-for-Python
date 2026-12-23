from __future__ import annotations

from typing import overload

from aspose.words_foss.model.fields.field import Field
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
    from aspose.words_foss.model.fields.expressions.expressionevaluator import evaluate_formula_expression
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.fieldcode.noderangefieldcodetokenizer import NodeRangeFieldCodeTokenizer
    from aspose.words_foss.model.fields.expressions.constants.nullconstant import NullConstant
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
else:
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')
    evaluate_formula_expression = _lazy_import(globals(), 'evaluate_formula_expression', 'aspose.words_foss.model.fields.expressions.expressionevaluator', 'evaluate_formula_expression')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    NodeRangeFieldCodeTokenizer = _lazy_import(globals(), 'NodeRangeFieldCodeTokenizer', 'aspose.words_foss.model.fields.fieldcode.noderangefieldcodetokenizer', 'NodeRangeFieldCodeTokenizer')
    NullConstant = _lazy_import(globals(), 'NullConstant', 'aspose.words_foss.model.fields.expressions.constants.nullconstant', 'NullConstant')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')


class FieldFormula(Field):
    @overload
    def evaluate(self) -> Constant: ...
    @overload
    def evaluate(self, expression: str, /) -> Constant: ...
    def evaluate(self, expression: str = ..., /) -> Constant:
        if expression is ...:
            # Formulas are a special kind of fields where we never care about extracting field code tokens
            # and should treat the whole code as a single string.
            field_code = NodeRangeFieldCodeTokenizer.get_code_as_string(self)
            # Remove '=' at the beginning.
            field_code = field_code.lstrip()[1:]

            return self.evaluate(field_code)

        result = evaluate_formula_expression(self, expression)

        if isinstance(result, StringConstant):
            if not result.value_string:
                return DoubleConstant(0.0)
            else:
                return ErrorConstant.create_syntax_error()
        elif isinstance(result, NullConstant):
            return StringConstant("")

        return result

    def update_core(self) -> FieldUpdateAction:
        result = self.evaluate()

        if not result.is_error:
            return FieldUpdateActionApplyResult(self, result)
        else:
            return FieldUpdateActionInsertErrorMessage(self, result.value_string)