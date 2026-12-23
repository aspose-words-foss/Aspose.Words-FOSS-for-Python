from __future__ import annotations

from typing import overload

from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.format.fieldformattingresult import FieldFormattingResult
    from aspose.words_foss.model.fields.fieldresult.fieldresult import FieldResult
    from aspose.words_foss.model.fields.fieldresult.fieldresultapplier import FieldResultApplier
    from aspose.words_foss.model.fields.fieldresult.ifieldresult import IFieldResult
    from aspose.words_foss.model.fields.fieldresult.noderangeresultapplier import NodeRangeResultApplier
    from aspose.words_foss.model.document.paragraphbreakcharreplacement import ParagraphBreakCharReplacement
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
    from aspose.words_foss.model.fields.fieldresult.textresultapplier import TextResultApplier
else:
    Constant = _lazy_import(globals(), 'Constant', 'aspose.words_foss.model.fields.expressions.constants.constant', 'Constant')
    FieldFormattingResult = _lazy_import(globals(), 'FieldFormattingResult', 'aspose.words_foss.model.fields.format.fieldformattingresult', 'FieldFormattingResult')
    FieldResult = _lazy_import(globals(), 'FieldResult', 'aspose.words_foss.model.fields.fieldresult.fieldresult', 'FieldResult')
    NodeRangeResultApplier = _lazy_import(globals(), 'NodeRangeResultApplier', 'aspose.words_foss.model.fields.fieldresult.noderangeresultapplier', 'NodeRangeResultApplier')
    ParagraphBreakCharReplacement = _lazy_import(globals(), 'ParagraphBreakCharReplacement', 'aspose.words_foss.model.document.paragraphbreakcharreplacement', 'ParagraphBreakCharReplacement')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')
    TextResultApplier = _lazy_import(globals(), 'TextResultApplier', 'aspose.words_foss.model.fields.fieldresult.textresultapplier', 'TextResultApplier')


class FieldUpdateActionApplyResult(FieldUpdateAction):
    @overload
    def __init__(self, field: Field, result: str, /) -> None: ...
    @overload
    def __init__(self, field: Field, result: str, formatResult: bool, /) -> None: ...
    @overload
    def __init__(self, field: Field, result: Constant, /) -> None: ...
    @overload
    def __init__(self, field: Field, result: Constant, formatResult: bool, /) -> None: ...
    @overload
    def __init__(self, field: Field, result: IFieldResult, /) -> None: ...
    @overload
    def __init__(self, field: Field, result: str, paragraphBreakCharReplacement: ParagraphBreakCharReplacement, /) -> None: ...
    @overload
    def __init__(self, field: Field, result: IFieldResult, formatResult: bool, /) -> None: ...
    def __init__(self, field: Field, result: str | Constant | IFieldResult, formatResult: bool | ParagraphBreakCharReplacement = ..., /) -> None:
        super().__init__(field)

        replacement = ParagraphBreakCharReplacement(0)
        if formatResult is ...:
            do_format = True
        elif isinstance(formatResult, ParagraphBreakCharReplacement):
            do_format = True
            replacement = formatResult
        else:
            do_format = bool(formatResult)

        if result is None:
            field_result = None
        elif isinstance(result, str):
            field_result = FieldResult(StringConstant(result))
        elif isinstance(result, Constant):
            field_result = FieldResult(result)
        else:
            field_result = result

        self.__result = field_result
        self.__format_result = do_format
        self.__paragraph_break_char_replacement = replacement

    def get_result_applier(self) -> FieldResultApplier:
        if self.__result is not None:
            result = self.__result.get_field_result_value()
            result_string = result.value_string

            if result_string is None:
                return TextResultApplier(self.field, '')

            formatting_result = FieldFormattingResult(result_string)
            is_formatted = False
            if self.__format_result:
                is_formatted, formatting_result = self.field.format.format_result(result)

            result_range = self.__result.get_field_result_range()
            if result_range is None or is_formatted:
                # Source formatting is unavailable or overridden by a field switch, use a text representation
                # of the calculated result.
                return TextResultApplier(self.field, formatting_result, self.__paragraph_break_char_replacement)
            else:
                # Copy formatted content.
                return NodeRangeResultApplier(self.field, result_range)
        else:
            # Set empty result.
            return TextResultApplier(self.field, '')

    def perform(self) -> None:
        result_applier = self.get_result_applier()
        result_applier.apply_result()

        self.field.update_context.join_old_result_nodes()