from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantstack import ConstantStack
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
    from aspose.words_foss.model.fields.expressions.executionqueue import ExecutionQueue
else:
    ConstantStack = _lazy_import(globals(), 'ConstantStack', 'aspose.words_foss.model.fields.expressions.constants.constantstack', 'ConstantStack')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')


def calculate(queue: ExecutionQueue) -> Constant:
    calculation_stack = ConstantStack()

    if queue.count == 0:
        return ErrorConstant("!Unexpected End of Formula")

    while queue.count > 0:
        item = queue.dequeue()

        result = item.evaluate(calculation_stack)

        # If the item evaluates to an error, stop the evaluation immediately.
        if result.is_error:
            return result

        calculation_stack.push(result)

    calculation_result = calculation_stack.pop()
    if calculation_stack.count > 0:
        return ErrorConstant("!Missing Operator")

    return calculation_result