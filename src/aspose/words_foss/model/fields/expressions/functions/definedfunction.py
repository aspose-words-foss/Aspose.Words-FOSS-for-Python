from __future__ import annotations
from aspose.words_foss.model.fields.expressions.functions.function import Function
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantcollection import ConstantCollection
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
    from aspose.words_foss.model.fields.expressions.constants.booleanconstant import BooleanConstant
else:
    BooleanConstant = _lazy_import(globals(), 'BooleanConstant', 'aspose.words_foss.model.fields.expressions.constants.booleanconstant', 'BooleanConstant')


class DefinedFunction(Function):
    def evaluate_core(self, parameters: ConstantCollection) -> Constant:
        return BooleanConstant(not parameters[0].is_error)

    @property
    def is_defined_function(self) -> bool:
        return True

    def is_parameter_type_valid(self, constantType: ConstantType) -> bool:
        return True

    @property
    def parameter_count_max(self) -> int:
        return 1

    @property
    def parameter_count_min(self) -> int:
        return 1