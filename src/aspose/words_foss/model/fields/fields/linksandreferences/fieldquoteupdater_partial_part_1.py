from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.text.run import Run
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.format.resultformat.charformat.charformatprovider import CharFormatProvider
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.fieldcode.fieldcodeparser import FieldCodeParser
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.fieldresult.noderangefieldresult import NodeRangeFieldResult
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CharFormatProvider = _lazy_import(globals(), 'CharFormatProvider', 'aspose.words_foss.model.fields.format.resultformat.charformat.charformatprovider', 'CharFormatProvider')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FieldCodeParser = _lazy_import(globals(), 'FieldCodeParser', 'aspose.words_foss.model.fields.fieldcode.fieldcodeparser', 'FieldCodeParser')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    NodeRangeFieldResult = _lazy_import(globals(), 'NodeRangeFieldResult', 'aspose.words_foss.model.fields.fieldresult.noderangefieldresult', 'NodeRangeFieldResult')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldquoteupdater import FieldQuoteUpdater
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction


class FieldQuoteUpdater_partial_part_1:
    def append_argument(self, builder: FieldQuoteUpdater.ResultBuilder, argument: FieldArgument) -> None:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldquoteupdater import FieldQuoteUpdater

        table = FieldQuoteUpdater.find_table(argument.range)
        if table is not None:
            # Skip leading unquoted tables.
            if builder.is_empty:
                return

            self.append_table_content(builder, table)
            return

        FieldQuoteUpdater_partial_part_1.append_argument_range(builder, argument)

    @staticmethod
    def append_argument_range(builder: FieldQuoteUpdater.ResultBuilder, argument: FieldArgument) -> None:
        builder.append(argument.range)

        if not argument.is_in_double_quotes:
            return

        first = builder.get_result_by_source(argument.range.start.node)
        if not isinstance(first, Run):
            first = None
        last = builder.get_result_by_source(argument.range.end.node)
        if not isinstance(last, Run):
            last = None

        FieldQuoteUpdater_partial_part_1.trim_double_quote(first, True)
        FieldQuoteUpdater_partial_part_1.trim_double_quote(last, False)

    @staticmethod
    def collect_char_by_code(charCode: int, parseErrorResult: FieldQuoteUpdater.ExtractResult, ch: FieldQuoteUpdater.CharHolder) -> FieldQuoteUpdater.ExtractResult:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldquoteupdater import FieldQuoteUpdater

        if charCode == -2147483648:
            return parseErrorResult

        ch.value = chr(charCode & 0xFFFF)
        if ch.value == controlchar.ParagraphBreakChar:
            return FieldQuoteUpdater.ExtractResult.ErrorParagraphBreakChar

        return FieldQuoteUpdater.ExtractResult.Extracted

    @staticmethod
    def collect_char_by_decimal_code(text: str, ch: FieldQuoteUpdater.CharHolder) -> FieldQuoteUpdater.ExtractResult:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldquoteupdater import FieldQuoteUpdater

        if not stringutil.has_chars(text) or not stringutil.is_digit(ord(text[0])):
            return FieldQuoteUpdater.ExtractResult.Skipped

        max_char_code_length = 3
        char_code_length = min(len(text), max_char_code_length)
        char_code_text = text[:char_code_length] if len(text) > char_code_length else text
        char_code = formatterpal.try_parse_int(char_code_text)
        return FieldQuoteUpdater_partial_part_1.collect_char_by_code(
            char_code, FieldQuoteUpdater.ExtractResult.ErrorDigitExpected, ch)

    @staticmethod
    def collect_char_by_hexadecimal_code(text: str, ch: FieldQuoteUpdater.CharHolder) -> FieldQuoteUpdater.ExtractResult:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldquoteupdater import FieldQuoteUpdater

        hex_prefix = FieldQuoteUpdater._FieldQuoteUpdater__hex_prefix
        if not stringutil.starts_with_ordinal_ignore_case(text, hex_prefix):
            return FieldQuoteUpdater.ExtractResult.Skipped

        hex_prefix_length = len(hex_prefix)
        if len(text) == hex_prefix_length:
            return FieldQuoteUpdater.ExtractResult.ErrorDigitExpected

        max_char_code_length = 4
        char_code_length = min(len(text) - hex_prefix_length, max_char_code_length)
        char_code = formatterpal.try_parse_hex(text[hex_prefix_length:hex_prefix_length + char_code_length])
        return FieldQuoteUpdater_partial_part_1.collect_char_by_code(
            char_code, FieldQuoteUpdater.ExtractResult.ErrorInvalidHexDigit, ch)

    def collect_result(self) -> None:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldquoteupdater import FieldQuoteUpdater

        self._FieldQuoteUpdater__error_text = None
        self._FieldQuoteUpdater__result = None

        field = self._FieldQuoteUpdater__field
        field.field_code_cache.isolate_elements()

        # Use global variable for C++ porting. If use local variable parent node of result is garbaged and NullReferenceException is thrown in C++.
        self._FieldQuoteUpdater__builder = FieldQuoteUpdater.ResultBuilder(
            field.document, field.start.parent_paragraph)

        # WORDSNET-19717 It seems like the QUOTE field still applies CHARFORMAT to encoded chars, but not to text parts.
        format_provider = CharFormatProvider(field)
        format_source = format_provider.get_source_node()

        for argument in field.field_code_cache.arguments:
            # If the argument text is enclosed in double quotes or the argument represents a single field's result range
            # pass the text part without any changes.
            if argument.is_in_double_quotes or argument.is_single_field_result:
                FieldQuoteUpdater_partial_part_1.append_argument_range(self._FieldQuoteUpdater__builder, argument)
                continue

            ch = FieldQuoteUpdater.CharHolder()
            result = FieldQuoteUpdater_partial_part_1.try_extract_char(argument, ch)
            if result == FieldQuoteUpdater.ExtractResult.Extracted:
                # Append extracted char.
                run = Run(field.document, ch.value, format_source.run_pr)
                self._FieldQuoteUpdater__builder.append(run)
            elif result == FieldQuoteUpdater.ExtractResult.Skipped:
                # The text part does not represent a char code.
                self.append_argument(self._FieldQuoteUpdater__builder, argument)
            else:
                self._FieldQuoteUpdater__error_text = FieldQuoteUpdater_partial_part_1.get_error_text(result)
                return

        if self._FieldQuoteUpdater__builder.is_empty:
            return

        self._FieldQuoteUpdater__result = self._FieldQuoteUpdater__builder.get_result_range()

    @staticmethod
    def get_error_text(errorResult: FieldQuoteUpdater.ExtractResult) -> str:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldquoteupdater import FieldQuoteUpdater

        if errorResult == FieldQuoteUpdater.ExtractResult.ErrorDigitExpected:
            return "Error! Digit expected."
        if errorResult == FieldQuoteUpdater.ExtractResult.ErrorInvalidHexDigit:
            return "Error! Not a valid Hex digit."
        if errorResult == FieldQuoteUpdater.ExtractResult.ErrorParagraphBreakChar:
            return "Error! Cannot insert return character."
        raise ArgumentOutOfRangeException("errorResult")

    @staticmethod
    def trim_double_quote(run: Run, start: bool) -> None:
        if run is None or not run.text:
            return

        text = run.text
        index = 0 if start else len(text) - 1
        if not FieldCodeParser.is_double_quote(text[index]):
            return

        run.text = text[:index] + text[index + 1:]

    @staticmethod
    def try_extract_char(argument: FieldArgument, ch: FieldQuoteUpdater.CharHolder) -> FieldQuoteUpdater.ExtractResult:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldquoteupdater import FieldQuoteUpdater

        argument_text = argument.get_normalized_text()

        # Try to parse a hexadecimal char code.
        result = FieldQuoteUpdater_partial_part_1.collect_char_by_hexadecimal_code(argument_text, ch)
        if result != FieldQuoteUpdater.ExtractResult.Skipped:
            return result

        # Try to parse a decimal char code.
        return FieldQuoteUpdater_partial_part_1.collect_char_by_decimal_code(argument_text, ch)

    def update(self) -> FieldUpdateAction:
        self.collect_result()

        field = self._FieldQuoteUpdater__field

        if self._FieldQuoteUpdater__error_text is not None:
            return FieldUpdateActionInsertErrorMessage(field, self._FieldQuoteUpdater__error_text)

        if self._FieldQuoteUpdater__result is not None:
            return FieldUpdateActionApplyResult(field, NodeRangeFieldResult(self._FieldQuoteUpdater__result))

        return FieldUpdateActionApplyResult(field, "")