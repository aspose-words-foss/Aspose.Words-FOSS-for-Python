from __future__ import annotations
from aspose.words_foss.model.fields.expressions.constants.constant import Constant
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
    from aspose.words_foss.model.fields.expressions.constants.datetimeconstant import DateTimeConstant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions import expressionevaluator
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.expressions.fieldcontext import FieldContext
    from aspose.words_foss.model.fields.format.fieldformattingresult import FieldFormattingResult
    from aspose.words_foss.model.fields.ifieldresultformatter import IFieldResultFormatter
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
else:
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')
    DateTimeConstant = _lazy_import(globals(), 'DateTimeConstant', 'aspose.words_foss.model.fields.expressions.constants.datetimeconstant', 'DateTimeConstant')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    expressionevaluator = _lazy_import(globals(), 'expressionevaluator', 'aspose.words_foss.model.fields.expressions', 'expressionevaluator')
    FieldContext = _lazy_import(globals(), 'FieldContext', 'aspose.words_foss.model.fields.expressions.fieldcontext', 'FieldContext')


class StringConstant(Constant):
    def __init__(self, value: str) -> None:
        super().__init__()
        self.__value: str = value

    @property
    def constant_type(self) -> ConstantType:
        return ConstantType.String

    def try_convert_to_double(self) -> tuple[bool, float]:
        constant = DoubleConstant.try_parse(self.__value)
        if constant is not None:
            value = constant.value_double
            return True, value
        return False, 0.0

    def try_format_date_time(self, format: str, eastAsianLanguageId: int, resultFormatter: IFieldResultFormatter) -> str:
        value = DateTimeConstant.try_parse(self.__value)
        if value is not None:
            return value.try_format_date_time(format, eastAsianLanguageId, resultFormatter)
        return None

    def try_format_number(self, format: RichString, field: Field) -> FieldFormattingResult:
        value = expressionevaluator.evaluate_reference_expression(FieldContext(field), self.__value)
        if value is not None:
            return value.try_format_number(format, field)
        return None

    @property
    def value_string(self) -> str:
        return self.__value