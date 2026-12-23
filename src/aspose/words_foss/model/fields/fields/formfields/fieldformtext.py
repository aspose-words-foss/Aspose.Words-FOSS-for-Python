from __future__ import annotations
import math

from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.numberformattingoptions import NumberFormattingOptions
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
    from aspose.words_foss.model.fields.fields.equationsandformulas.fieldformula import FieldFormula
    from aspose.words_foss.model.fields.fieldresult.fieldresultapplier import FieldResultApplier
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.fieldresult.noderangefieldresult import NodeRangeFieldResult
    from aspose.words_foss.model.fields.fieldresult.noderangeresultapplier import NodeRangeResultApplier
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.text.specialchar import SpecialChar
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
    from aspose.words_foss.model.fields.formfields.textformfieldtype import TextFormFieldType
else:
    NumberFormattingOptions = _lazy_import(globals(), 'NumberFormattingOptions', 'aspose.foundation.base.numberformattingoptions', 'NumberFormattingOptions')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')
    FieldFormula = _lazy_import(globals(), 'FieldFormula', 'aspose.words_foss.model.fields.fields.equationsandformulas.fieldformula', 'FieldFormula')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FormField = _lazy_import(globals(), 'FormField', 'aspose.words_foss.model.fields.formfields.formfield', 'FormField')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    NodeRangeFieldResult = _lazy_import(globals(), 'NodeRangeFieldResult', 'aspose.words_foss.model.fields.fieldresult.noderangefieldresult', 'NodeRangeFieldResult')
    NodeRangeResultApplier = _lazy_import(globals(), 'NodeRangeResultApplier', 'aspose.words_foss.model.fields.fieldresult.noderangeresultapplier', 'NodeRangeResultApplier')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    SpecialChar = _lazy_import(globals(), 'SpecialChar', 'aspose.words_foss.model.text.specialchar', 'SpecialChar')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')
    TextFormFieldType = _lazy_import(globals(), 'TextFormFieldType', 'aspose.words_foss.model.fields.formfields.textformfieldtype', 'TextFormFieldType')


def _utf16_units(text: str) -> list[str]:
    # C# string indexing and Length work on UTF-16 code units.
    units: list[str] = []
    for ch in text:
        code = ord(ch)
        if code > 0xFFFF:
            code -= 0x10000
            units.append(chr(0xD800 + (code >> 10)))
            units.append(chr(0xDC00 + (code & 0x3FF)))
        else:
            units.append(ch)
    return units


class FieldFormText(Field):
    __inner_field_argument_index: int = 0

    @staticmethod
    def apply_max_length(result: str, maxLength: int) -> str:
        if not result:
            return result

        if maxLength <= 0:
            return result

        units = _utf16_units(result)
        if maxLength >= len(units):
            return result

        return "".join(units[:maxLength])

    def before_unlink(self) -> None:
        form_field = self.start.form_field
        if form_field is None:
            return

        bookmark_start = form_field.bookmark_start
        if bookmark_start is None:
            return

        self.start.insert_previous(bookmark_start)

    def build_default_text_field_update_action(self, formField: FormField) -> FieldUpdateAction:
        result_range = self.build_default_text_input_result_range(formField.max_length)
        return FieldUpdateActionApplyResult(self, NodeRangeFieldResult(result_range))

    def build_default_text_input_result_range(self, maxLength: int) -> NodeRange:
        result = self.apply_max_length(FormField.DefaultTextInputValue, maxLength)

        para = Paragraph(self.document)

        for unit in _utf16_units(result):
            para.append_child(SpecialChar(self.document, unit, RunPr()))

        return NodeRange(para.first_child, para.last_child)

    def build_result_applier(self, result: str) -> FieldResultApplier:
        if result != FormField.DefaultTextInputValue:
            return super().build_result_applier(result)

        result_range = self.build_default_text_input_result_range(0)
        return NodeRangeResultApplier(self, result_range)

    def update_core(self) -> FieldUpdateAction:
        form_field = self.start.form_field

        # WORDSNET-8618 we assume that document is not correctly formed
        if form_field is None:
            return None

        text_input_type = form_field.text_input_type

        if text_input_type in (TextFormFieldType.CurrentDate, TextFormFieldType.CurrentTime):
            # Current date and time format is stored in the inner field code and the result is formatted
            # when the inner field is updated so we only need to copy the value into the outer form field.
            if self.update_context.first_child is None:
                return self.build_default_text_field_update_action(form_field)

            result = self.update_context.first_child.field.result
            result = self.apply_max_length(result, form_field.max_length)
            return FieldUpdateActionApplyResult(self, result, False)

        if text_input_type == TextFormFieldType.Calculated:
            field_formula = None
            first_child = self.update_context.first_child
            if first_child is not None and isinstance(first_child.field, FieldFormula):
                field_formula = first_child.field

            string_result = self.field_code_cache.get_argument_as_string(
                self.__inner_field_argument_index, True, True)
            double_result = math.nan

            # WORDSNET-12301 we should accept FORMULA field result directly as double.
            if field_formula is not None:
                formula_result = field_formula.evaluate()

                # WORDSNET-14703 MS Word does not pass errors from formula field.
                if isinstance(formula_result, ErrorConstant):
                    return self.build_default_text_field_update_action(form_field)

                if isinstance(formula_result, DoubleConstant):
                    double_result = formula_result.value_double
                elif isinstance(formula_result, StringConstant):
                    string_result = formula_result.value_string

            if math.isnan(double_result):
                double_result = formatterpal.try_parse_double_invariant(string_result)

            if not math.isnan(double_result):
                field_options = self.fetch_document().field_options
                formatting_options = (
                    field_options.get_number_formatting_options()
                    | NumberFormattingOptions.IgnoreUnmatchedDigitPlaceholder
                    | NumberFormattingOptions.IsMultiplyPercent
                )
                string_result = formatterpal.number_to_str_ms_word(
                    double_result,
                    form_field.text_input_format,
                    formatting_options)

            return FieldUpdateActionApplyResult(self, string_result, False)

        if text_input_type in (TextFormFieldType.Regular, TextFormFieldType.Number):
            result = form_field.text_input_default
            if result:
                result = self.apply_max_length(result, form_field.max_length)

                return FieldUpdateActionApplyResult(self, result, False)

            return self.build_default_text_field_update_action(form_field)

        # All other text input types are not calculated.
        return None