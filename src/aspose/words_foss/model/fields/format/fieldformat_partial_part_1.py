from __future__ import annotations

import math
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.fields.format import generalformatutil
    from aspose.words_foss.model.numbering import numberconverter
    from aspose.words_foss.model.fields.fieldcode.strings import richstringutils
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.charcase import CharCase
    from aspose.foundation.numbering.textual.textualnumber import TextualNumber
    from aspose.words_foss.model.fields.format.resultformat.compositefieldresultformatprovider import CompositeFieldResultFormatProvider
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.format.fieldformattingresult import FieldFormattingResult
    from aspose.words_foss.model.fields.format.generalformat import GeneralFormat
    from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatprovider import IFieldResultFormatProvider
    from aspose.words_foss.model.fields.ifieldresultformatter import IFieldResultFormatter
    from aspose.words_foss.model.fields.format.resultformat.noproofingformat.noproofingformatprovider import NoProofingFormatProvider
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
    from aspose.words_foss.model.fields.fieldcode.strings.richstringbehaviour import RichStringBehaviour
    from aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder import RichStringBuilder
    from aspose.words_foss.model.text.runpr import RunPr
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    generalformatutil = _lazy_import(globals(), 'generalformatutil', 'aspose.words_foss.model.fields.format', 'generalformatutil')
    numberconverter = _lazy_import(globals(), 'numberconverter', 'aspose.words_foss.model.numbering', 'numberconverter')
    richstringutils = _lazy_import(globals(), 'richstringutils', 'aspose.words_foss.model.fields.fieldcode.strings', 'richstringutils')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CharCase = _lazy_import(globals(), 'CharCase', 'aspose.foundation.base.charcase', 'CharCase')
    TextualNumber = _lazy_import(globals(), 'TextualNumber', 'aspose.foundation.numbering.textual.textualnumber', 'TextualNumber')
    CompositeFieldResultFormatProvider = _lazy_import(globals(), 'CompositeFieldResultFormatProvider', 'aspose.words_foss.model.fields.format.resultformat.compositefieldresultformatprovider', 'CompositeFieldResultFormatProvider')
    FieldFormattingResult = _lazy_import(globals(), 'FieldFormattingResult', 'aspose.words_foss.model.fields.format.fieldformattingresult', 'FieldFormattingResult')
    GeneralFormat = _lazy_import(globals(), 'GeneralFormat', 'aspose.words_foss.model.fields.format.generalformat', 'GeneralFormat')
    IFieldResultFormatProvider = _lazy_import(globals(), 'IFieldResultFormatProvider', 'aspose.words_foss.model.fields.format.resultformat.ifieldresultformatprovider', 'IFieldResultFormatProvider')
    NoProofingFormatProvider = _lazy_import(globals(), 'NoProofingFormatProvider', 'aspose.words_foss.model.fields.format.resultformat.noproofingformat.noproofingformatprovider', 'NoProofingFormatProvider')
    RichString = _lazy_import(globals(), 'RichString', 'aspose.words_foss.model.fields.fieldcode.strings.richstring', 'RichString')
    RichStringBehaviour = _lazy_import(globals(), 'RichStringBehaviour', 'aspose.words_foss.model.fields.fieldcode.strings.richstringbehaviour', 'RichStringBehaviour')
    RichStringBuilder = _lazy_import(globals(), 'RichStringBuilder', 'aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder', 'RichStringBuilder')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldcode import FieldCode
    from aspose.words_foss.model.fields.format.generalformatcollection import GeneralFormatCollection


class FieldFormat_partial_part_1:
    @property
    def date_time_format(self) -> str:
        from aspose.words_foss.model.fields.format.fieldformat import FieldFormat

        return self.field_code.get_switch_argument_as_string(FieldFormat.DateTimeFormatSwitch)

    @date_time_format.setter
    def date_time_format(self, value: str) -> None:
        from aspose.words_foss.model.fields.format.fieldformat import FieldFormat

        self.field_code.set_switch(FieldFormat.DateTimeFormatSwitch, value)

    @property
    def field_code(self) -> FieldCode:
        return self._FieldFormat__field.field_code_cache

    def format_result(self, value: Constant) -> tuple[bool, FieldFormattingResult]:
        result = None
        preserve_rich_formatting = False

        is_formatted_as_number, result = self.try_convert_number(value)
        if not is_formatted_as_number:
            is_formatted_as_number, result, preserve_rich_formatting = self.try_format_number(value)
        if not is_formatted_as_number:
            is_formatted_as_number, result = self.try_format_page_number(value)

        is_formatted_as_date_time = False
        if not is_formatted_as_number:
            is_formatted_as_date_time, result = self.try_format_date_time(value)

            # WORDSNET-7807 Try to applay numeric format to DateTime value.
            if is_formatted_as_date_time:
                result = self.try_apply_numeric_format_to_date_time(result)

        is_formatted_as_string, result = self.try_format_string(result)

        formatting_result = (
            None if result is None
            else FieldFormattingResult(result, preserve_rich_formatting)
        )
        return (is_formatted_as_number or is_formatted_as_date_time or is_formatted_as_string), formatting_result

    @staticmethod
    def format_string(value: RichString, format: GeneralFormat, charCase: CharCase, resultFormatter: IFieldResultFormatter) -> RichString:
        if resultFormatter is not None:
            result = resultFormatter.format(value.to_system_string(), format)
            if result is not None:
                return RichString.create_from_string(result)

        return richstringutils.format_char_case(value, charCase)

    @property
    def general_formats(self) -> GeneralFormatCollection:
        if self._FieldFormat__general_formats is None:
            from aspose.words_foss.model.fields.format.generalformatcollection import GeneralFormatCollection

            self._FieldFormat__general_formats = GeneralFormatCollection(self.field_code)
        return self._FieldFormat__general_formats

    def get_field_result_format_provider(self) -> IFieldResultFormatProvider:
        from aspose.words_foss.model.fields import fieldutil
        from aspose.words_foss.model.fields.format.resultformat.charformat.charformatprovider import CharFormatProvider
        from aspose.words_foss.model.fields.format.resultformat.mergeformat.mergeformatprovider import MergeFormatProvider

        field = self._FieldFormat__field
        provider = CompositeFieldResultFormatProvider()

        # WORDSNET-14698 MS Word applies result formats in order they are specified in the field code.
        # Applying particular format twice is redundant. That is why we iterate formats in backward direction
        # and use only latest instance of particular format.
        general_formats = self.general_formats
        for i in range(general_formats.count - 1, -1, -1):
            general_format = general_formats[i]
            if general_format == GeneralFormat.CharFormat:
                # CHARFORMAT - take formatting from the first meaningful run of field code.
                provider.insert_provider(CharFormatProvider(field))
            elif general_format == GeneralFormat.MergeFormat:
                # MERGEFORMAT - take formatting from the first meaningful run of field result.
                provider.insert_provider(MergeFormatProvider(field))

        if provider.is_empty:
            if isinstance(field, IFieldResultFormatProvider):
                provider.append_provider(field)
            elif not fieldutil.retain_original_formatting(field) and not self.numeric_format:
                provider.append_provider(CharFormatProvider(field))

        # WORDSNET-1586 Apply noproof attribute to mergefield field result.
        if fieldutil.disable_result_spell_checking(field.type_):
            provider.append_provider(NoProofingFormatProvider.Instance)

        return provider

    @property
    def numeric_format(self) -> str:
        from aspose.words_foss.model.fields.format.fieldformat import FieldFormat

        return self.field_code.get_switch_argument_as_string(FieldFormat.NumericFormatSwitch)

    @numeric_format.setter
    def numeric_format(self, value: str) -> None:
        from aspose.words_foss.model.fields.format.fieldformat import FieldFormat

        self.field_code.set_switch(FieldFormat.NumericFormatSwitch, value)

    @property
    def rich_numeric_format(self) -> RichString:
        from aspose.words_foss.model.fields.format.fieldformat import FieldFormat

        return self.field_code.get_switch_argument_as_rich_string(FieldFormat.NumericFormatSwitch)

    def try_apply_numeric_format_to_date_time(self, value: RichString) -> RichString:
        if RichStringBehaviour.is_null_or_empty_internal(value):
            return value

        numeric_format_string = self.general_formats.get_numeric_format_string()
        if stringutil.has_chars(numeric_format_string):
            from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant

            is_converted, numeric_formatted_result = self.try_convert_number(
                StringConstant(value.to_system_string()))
            if is_converted:
                return numeric_formatted_result

        return value

    def try_convert_number(self, value: Constant) -> tuple[bool, RichString]:
        result = None

        ok, double_value = value.try_convert_to_double()
        if not ok:
            return False, result

        # (long)doubleValue: truncates toward zero and saturates; NaN gives 0.
        if math.isnan(double_value):
            int_value = 0
        elif double_value >= 9223372036854775808.0:
            int_value = 9223372036854775807
        elif double_value <= -9223372036854775808.0:
            int_value = -9223372036854775808
        else:
            int_value = math.trunc(double_value)

        # Simply ignore formatting switch if the number is invalid.
        # WORDSNET-21047 MS Word does not allow numbers over 999999, but we DO.
        if int_value < 0:
            return False, result

        general_format = self.general_formats.get_numeric_format()
        if general_format != GeneralFormat.None_:
            result_formatter = self._FieldFormat__field.fetch_document().field_options.result_formatter
            if result_formatter is not None:
                formatted = result_formatter.format(double_value, general_format)
                result = RichString.create_from_string(formatted)
                if result is not None:
                    return True, result

            if general_format in (GeneralFormat.DBChar, GeneralFormat.SBChar):
                return False, result

            if general_format == GeneralFormat.DollarText:
                result = RichString.create_from_string(TextualNumber.to_dollar_text(double_value))
            else:
                result = RichString.create_from_string(
                    numberconverter.number_to_localized_string(
                        int_value,
                        generalformatutil.general_format_to_number_style(general_format),
                        False))
            return True, result

        return False, result

    def try_format_date_time(self, value: Constant) -> tuple[bool, RichString]:
        result = RichString.create_from_string(value.value_string)

        field = self._FieldFormat__field
        format_ = self.date_time_format
        is_date_time_format_specified = format_ is not None

        if not is_date_time_format_specified:
            format_ = field.get_default_date_time_format()

        if format_ is None:
            return False, result

        field_result_formatter = (
            field.fetch_document().field_options.result_formatter
            if is_date_time_format_specified else None
        )
        formatted_result = value.try_format_date_time(
            format_, field.field_code_cache.language_id_far_east, field_result_formatter)
        if formatted_result is not None:
            result = RichString.create_from_string(formatted_result)
            return True, result

        return False, result

    def try_format_number(self, value: Constant) -> tuple[bool, RichString, bool]:
        result = RichString.create_from_string(value.value_string)
        preserve_rich_formatting = False

        format_ = self.rich_numeric_format

        if RichStringBehaviour.is_null_or_empty_internal(format_):
            return False, result, preserve_rich_formatting

        format_ = format_.trim_format(fontattr.RsidR, fontattr.RsidRPr)

        formatted_result = value.try_format_number(format_, self._FieldFormat__field)
        if formatted_result is not None:
            result = formatted_result.text
            preserve_rich_formatting = formatted_result.preserve_rich_formatting
            return True, result, preserve_rich_formatting

        return False, result, preserve_rich_formatting

    def try_format_page_number(self, value: Constant) -> tuple[bool, RichString]:
        result = None

        ok, double_value = value.try_convert_to_double()
        if not ok:
            return False, result

        page_number_format_section = self._FieldFormat__field.get_page_number_format_section()
        if page_number_format_section is not None:
            # (int)doubleValue: truncates toward zero and saturates; NaN gives 0.
            if math.isnan(double_value):
                page_number = 0
            elif double_value >= 2147483647.0:
                page_number = 2147483647
            elif double_value <= -2147483648.0:
                page_number = -2147483648
            else:
                page_number = math.trunc(double_value)

            sect_pr = page_number_format_section.sect_pr
            result = RichString.create_from_string(
                numberconverter.number_to_string(
                    page_number, sect_pr.page_number_style_final, False))

            # Get a chapter number and include it to result, if it is required.
            chapter_number = self.get_chapter_number(page_number_format_section)
            if stringutil.has_chars(chapter_number):
                from aspose.words_foss.model.fields.format.fieldformat import FieldFormat

                separator = FieldFormat.get_chapter_page_separator_char(
                    sect_pr.chapter_page_separator_final)
                # C# Length counts UTF-16 code units.
                chapter_length = len(chapter_number.encode("utf-16-le", "surrogatepass")) // 2
                result = (
                    RichStringBuilder(chapter_length + 1 + result.length)
                    .append(chapter_number, RunPr())
                    .append(separator, RunPr())
                    .append_internal(result)
                    .to_rich_string()
                )

            return True, result

        return False, result

    def try_format_string(self, value: RichString) -> tuple[bool, RichString]:
        result = value
        is_formatted = False

        result_formatter = self._FieldFormat__field.fetch_document().field_options.result_formatter
        general_formats = self.general_formats
        for i in range(general_formats.count):
            general_format = general_formats[i]
            char_case = generalformatutil.general_format_to_char_case(general_format)
            if char_case != CharCase.Default:
                result = self.format_string(result, general_format, char_case, result_formatter)
                is_formatted = True

        return is_formatted, result