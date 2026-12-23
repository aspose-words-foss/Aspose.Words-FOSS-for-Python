from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.nodes.node import Node
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectArgumentBase(MathObject):
    DefaultArgumentSize: int = 0

    def __init__(self, type: MathObjectType) -> None:
        super().__init__()
        self.__arg_size: int = MathObjectArgumentBase.DefaultArgumentSize
        if type in (
            MathObjectType.Argument,
            MathObjectType.Degree,
            MathObjectType.Denominator,
            MathObjectType.FunctionName,
            MathObjectType.Limit,
            MathObjectType.Numerator,
            MathObjectType.SubscriptPart,
            MathObjectType.SuperscriptPart,
        ):
            self.__math_object_type: MathObjectType = type
        else:
            raise InvalidOperationException("Please report exception")

    @property
    def argument_size(self) -> int:
        return self.__arg_size

    @argument_size.setter
    def argument_size(self, value: int) -> None:
        fixed_value = -2 if value < -2 else (2 if value > 2 else value)
        if fixed_value != MathObjectArgumentBase.DefaultArgumentSize:
            self.__arg_size = fixed_value

    @property
    def can_be_argument(self) -> bool:
        return False

    def can_insert(self, node: Node) -> bool:
        return MathObject.can_be_math_argument(node)

    @property
    def math_object_type(self) -> MathObjectType:
        return self.__math_object_type

    @property
    def needs_math_object_argument_wrapper(self) -> bool:
        return False