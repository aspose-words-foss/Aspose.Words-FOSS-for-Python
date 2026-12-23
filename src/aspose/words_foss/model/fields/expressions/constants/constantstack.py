from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
else:
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')


class ConstantStack:
    def __init__(self) -> None:
        self.__stack: list[Constant] = []

    @property
    def count(self) -> int:
        return len(self.__stack)

    def pop(self) -> Constant:
        if len(self.__stack) == 0:
            return ErrorConstant.create_syntax_error()
        return self.__stack.pop()

    def push(self, constant: Constant) -> None:
        self.__stack.append(constant)