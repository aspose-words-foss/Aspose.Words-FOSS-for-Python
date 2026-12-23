from __future__ import annotations
from aspose.words_foss.model.fields.expressions.functions.function import Function
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.booleanconstant import BooleanConstant
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantcollection import ConstantCollection
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
else:
    BooleanConstant = _lazy_import(globals(), 'BooleanConstant', 'aspose.words_foss.model.fields.expressions.constants.booleanconstant', 'BooleanConstant')


class IfFunction(Function):
    def evaluate_core(self, parameters: ConstantCollection) -> Constant:
        if isinstance(parameters[0], BooleanConstant):
            return parameters[1] if parameters[0].value_boolean else parameters[2]
        return parameters[1]

    def is_parameter_type_valid(self, constantType: ConstantType) -> bool:
        return True

    @property
    def parameter_count_max(self) -> int:
        return 3

    @property
    def parameter_count_min(self) -> int:
        return 3