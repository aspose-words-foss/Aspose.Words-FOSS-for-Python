from __future__ import annotations
from aspose.words_foss.model.fields.expressions.iexecutionitem import IExecutionItem
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
    from aspose.words_foss.model.fields.ifieldresultformatter import IFieldResultFormatter
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')


class Constant(IExecutionItem):
    @property
    def constant_type(self) -> ConstantType:
        raise NotImplementedError

    def evaluate(self, calculationStack: "ConstantStack") -> "Constant":
        # Just return itself.
        return self

    @property
    def is_error(self) -> bool:
        return self.constant_type == ConstantType.Error

    def try_convert_to_double(self) -> tuple[bool, float]:
        return (False, 0.0)

    def try_format_date_time(self, format: str, eastAsianLanguageId: int, resultFormatter: IFieldResultFormatter) -> str:
        return None

    def try_format_number(self, format: "RichString", field: "Field") -> "FieldFormattingResult":
        return None

    @property
    def value_boolean(self) -> bool:
        raise InvalidOperationException()

    @property
    def value_double(self) -> float:
        raise InvalidOperationException()

    @property
    def value_string(self) -> str:
        raise InvalidOperationException()