from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlbooleanoperator import DmlBooleanOperator
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraintattributes import DmlConstraintAttributes
else:
    DmlBooleanOperator = _lazy_import(globals(), 'DmlBooleanOperator', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlbooleanoperator', 'DmlBooleanOperator')
    DmlConstraintAttributes = _lazy_import(globals(), 'DmlConstraintAttributes', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraintattributes', 'DmlConstraintAttributes')


class DmlConstraint:
    def __init__(self) -> None:
        self.__operator = DmlBooleanOperator.None_
        self.__value = 0.0
        self.__factor = 1.0
        self.__constraint_attributes = DmlConstraintAttributes()
        self.__constraint_reference_attributes = DmlConstraintAttributes()

    @property
    def constraint_attributes(self) -> DmlConstraintAttributes:
        return self.__constraint_attributes

    @constraint_attributes.setter
    def constraint_attributes(self, value: DmlConstraintAttributes) -> None:
        self.__constraint_attributes = value

    @property
    def constraint_reference_attributes(self) -> DmlConstraintAttributes:
        return self.__constraint_reference_attributes

    @constraint_reference_attributes.setter
    def constraint_reference_attributes(self, value: DmlConstraintAttributes) -> None:
        self.__constraint_reference_attributes = value

    def deep_copy(self) -> DmlConstraint:
        return copy.copy(self)

    @property
    def factor(self) -> float:
        return self.__factor

    @factor.setter
    def factor(self, value: float) -> None:
        self.__factor = value

    @property
    def operator(self) -> DmlBooleanOperator:
        return self.__operator

    @operator.setter
    def operator(self, value: DmlBooleanOperator) -> None:
        self.__operator = value

    @property
    def value(self) -> float:
        return self.__value

    @value.setter
    def value(self, value: float) -> None:
        self.__value = value