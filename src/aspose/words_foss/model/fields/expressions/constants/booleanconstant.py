from __future__ import annotations
from aspose.words_foss.model.fields.expressions.constants.constant import Constant
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
else:
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')


class BooleanConstant(Constant):
    def __init__(self, value: bool) -> None:
        super().__init__()
        self.__value: bool = value

    @property
    def constant_type(self) -> ConstantType:
        return ConstantType.Boolean

    @property
    def value_boolean(self) -> bool:
        return self.__value

    @property
    def value_double(self) -> float:
        return 1.0 if self.__value else 0.0

    @property
    def value_string(self) -> str:
        return "1" if self.__value else "0"