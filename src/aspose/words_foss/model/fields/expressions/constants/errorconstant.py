from __future__ import annotations

from aspose.words_foss.model.fields.expressions.constants.constant import Constant
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
else:
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')


class ErrorConstant(Constant):
    def __init__(self, errorMessage: str) -> None:
        super().__init__()
        self.__value_string = errorMessage

    @property
    def constant_type(self) -> ConstantType:
        return ConstantType.Error

    @staticmethod
    def create_bookmark_error(bookmarkName: str) -> ErrorConstant:
        return ErrorConstant(f"!Undefined Bookmark, {bookmarkName.upper()}")

    @staticmethod
    def create_syntax_error() -> ErrorConstant:
        return ErrorConstant("!Syntax Error")

    @property
    def value_string(self) -> str:
        return self.__value_string