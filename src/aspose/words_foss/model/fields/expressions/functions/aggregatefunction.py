from __future__ import annotations
from aspose.words_foss.model.fields.expressions.functions.function import Function
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.nullabledouble import NullableDouble
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantcollection import ConstantCollection
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
    from aspose.words_foss.model.fields.expressions.constants.nullconstant import NullConstant
else:
    NullableDouble = _lazy_import(globals(), 'NullableDouble', 'aspose.foundation.common.nullabledouble', 'NullableDouble')
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')
    NullConstant = _lazy_import(globals(), 'NullConstant', 'aspose.words_foss.model.fields.expressions.constants.nullconstant', 'NullConstant')


class AggregateFunction(Function):

    def apply(self, currentValue: NullableDouble, parameterValue: float) -> NullableDouble:
        return currentValue

    def apply_number_of_decimal_places(self, currentNumberOfDecimalPlaces: int, parameter: DoubleConstant) -> int:
        # If field format does not specified, MS Word uses maximum number of decimal places from arguments of most aggregate function for result.
        return max(currentNumberOfDecimalPlaces, parameter.number_of_digits_after_decimal_point)

    @property
    def count_null_values(self) -> bool:
        return True

    def evaluate_core(self, parameters: ConstantCollection) -> Constant:
        value = self.initial_value
        count = 0

        number_of_decimal_places = 0

        for original_parameter in parameters:
            parameter = (
                original_parameter
                if original_parameter.constant_type != ConstantType.NullCellReference
                else self.null_cell_reference_substitution
            )

            if parameter.constant_type == ConstantType.Null:
                if self.count_null_values:
                    count += 1

                continue

            count += 1

            if not isinstance(parameter, DoubleConstant):
                return ErrorConstant.create_syntax_error()

            number_of_decimal_places = self.apply_number_of_decimal_places(
                number_of_decimal_places, parameter)
            value = self.apply(value, parameter.value_double)

        value = self.finalize_calculation(value, count)
        if value.has_value:
            return DoubleConstant.create_from(parameters, value.value, number_of_decimal_places)

        return NullConstant.Instance

    def finalize_calculation(self, currentValue: NullableDouble, parameterCount: int) -> NullableDouble:
        return currentValue

    @property
    def initial_value(self) -> NullableDouble:
        return NullableDouble(0.0)

    @property
    def is_aggregate(self) -> bool:
        return True

    def is_parameter_type_valid(self, constantType: ConstantType) -> bool:
        # Aggregate function self checks parameters types (see method EvaluateCore)
        return True

    @property
    def null_cell_reference_substitution(self) -> Constant:
        return NullConstant.Instance

    @property
    def parameter_count_max(self) -> int:
        return 2147483647

    @property
    def parameter_count_min(self) -> int:
        return 1