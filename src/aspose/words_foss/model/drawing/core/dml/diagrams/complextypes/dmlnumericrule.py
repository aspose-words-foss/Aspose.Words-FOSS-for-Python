from __future__ import annotations

import copy
import math
import sys

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraintattributes import DmlConstraintAttributes
else:
    DmlConstraintAttributes = _lazy_import(globals(), 'DmlConstraintAttributes', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraintattributes', 'DmlConstraintAttributes')


class DmlNumericRule:
    def __init__(self) -> None:
        self.__value: float = math.nan
        self.__factor: float = math.nan
        self.__max: float = sys.float_info.max
        self.__constraint_attributes: DmlConstraintAttributes = DmlConstraintAttributes()

    @property
    def constraint_attributes(self) -> DmlConstraintAttributes:
        return self.__constraint_attributes

    @constraint_attributes.setter
    def constraint_attributes(self, value: DmlConstraintAttributes) -> None:
        self.__constraint_attributes = value

    def deep_copy(self) -> DmlNumericRule:
        return copy.copy(self)

    @property
    def factor(self) -> float:
        return self.__factor

    @factor.setter
    def factor(self, value: float) -> None:
        self.__factor = value

    @property
    def max(self) -> float:
        return self.__max

    @max.setter
    def max(self, value: float) -> None:
        self.__max = value

    @property
    def value(self) -> float:
        return self.__value

    @value.setter
    def value(self, value: float) -> None:
        self.__value = value