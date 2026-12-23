from __future__ import annotations
from aspose.words_foss.model.fields.expressions.iexecutionitem import IExecutionItem
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantcollection import ConstantCollection
    from aspose.words_foss.model.fields.expressions.constants.constantstack import ConstantStack
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
    from aspose.words_foss.model.fields.expressions.executionitemcollection import ExecutionItemCollection
else:
    ConstantCollection = _lazy_import(globals(), 'ConstantCollection', 'aspose.words_foss.model.fields.expressions.constants.constantcollection', 'ConstantCollection')
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')
    ExecutionItemCollection = _lazy_import(globals(), 'ExecutionItemCollection', 'aspose.words_foss.model.fields.expressions.executionitemcollection', 'ExecutionItemCollection')


class Function(IExecutionItem):
    def __init__(self) -> None:
        self.__parameters = ExecutionItemCollection()

    def evaluate(self, calculationStack: ConstantStack) -> Constant:
        if self.parameters.count < self.parameter_count_min or self.parameters.count > self.parameter_count_max:
            return ErrorConstant.create_syntax_error()

        evaluated_parameters = ConstantCollection()

        for parameter in self.parameters:
            evaluated_parameter = parameter.evaluate(None)

            if evaluated_parameter.is_error and not self.is_defined_function:
                return evaluated_parameter

            # WORDSNET-10008 If parameters can not be parsed as double, we should return bookmark error.
            if evaluated_parameter.constant_type == ConstantType.String and not self.is_parameter_type_valid(ConstantType.String):
                return ErrorConstant.create_bookmark_error(evaluated_parameter.value_string)

            evaluated_parameters.add(evaluated_parameter)

        return self.evaluate_core(evaluated_parameters)

    def evaluate_core(self, parameters: ConstantCollection) -> Constant:
        raise NotImplementedError

    @property
    def is_aggregate(self) -> bool:
        return False

    @property
    def is_defined_function(self) -> bool:
        return False

    def is_parameter_type_valid(self, constantType: ConstantType) -> bool:
        raise NotImplementedError

    @property
    def parameter_count_max(self) -> int:
        raise NotImplementedError

    @property
    def parameter_count_min(self) -> int:
        raise NotImplementedError

    @property
    def parameters(self) -> ExecutionItemCollection:
        return self.__parameters