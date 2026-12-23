from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation.base import debug
from aspose.words_foss.model.text.controlchar import LineBreakChar
from aspose.words_foss.rw.markdown.writer.markdownfieldwriter import MarkdownFieldWriter
from aspose.words_foss.rw.markdown.markdownutil import HardLineBreakSlashChar
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.markdown.autolinkinlineblock import AutolinkInlineBlock
    from dotnet.globalization import CompareOptions
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink import FieldCodeHyperlink
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.rw.markdown.linkdestinationblock import LinkDestinationBlock
    from aspose.words_foss.rw.markdown.linktextblock import LinkTextBlock
    from aspose.words_foss.rw.markdown.writer.markdownlinkdefinitionwriter import MarkdownLinkDefinitionWriter
    from aspose.words_foss.model.saving.markdownlinkexportmode import MarkdownLinkExportMode
    from aspose.words_foss.rw.markdown.markdownutil import escape_double_quotes
    from aspose.words_foss.rw.markdown.markdownutil import escape_markup_symbols
    from aspose.words_foss.rw.markdown.markdownutil import escape_square_brackets
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    AutolinkInlineBlock = _lazy_import(globals(), 'AutolinkInlineBlock', 'aspose.words_foss.rw.markdown.autolinkinlineblock', 'AutolinkInlineBlock')
    CompareOptions = _lazy_import(globals(), 'CompareOptions', 'dotnet.globalization', 'CompareOptions')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    FieldCodeHyperlink = _lazy_import(globals(), 'FieldCodeHyperlink', 'aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink', 'FieldCodeHyperlink')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    LinkDestinationBlock = _lazy_import(globals(), 'LinkDestinationBlock', 'aspose.words_foss.rw.markdown.linkdestinationblock', 'LinkDestinationBlock')
    LinkTextBlock = _lazy_import(globals(), 'LinkTextBlock', 'aspose.words_foss.rw.markdown.linktextblock', 'LinkTextBlock')
    MarkdownLinkDefinitionWriter = _lazy_import(globals(), 'MarkdownLinkDefinitionWriter', 'aspose.words_foss.rw.markdown.writer.markdownlinkdefinitionwriter', 'MarkdownLinkDefinitionWriter')
    MarkdownLinkExportMode = _lazy_import(globals(), 'MarkdownLinkExportMode', 'aspose.words_foss.model.saving.markdownlinkexportmode', 'MarkdownLinkExportMode')
    escape_double_quotes = _lazy_import(globals(), 'escape_double_quotes', 'aspose.words_foss.rw.markdown.markdownutil', 'escape_double_quotes')
    escape_markup_symbols = _lazy_import(globals(), 'escape_markup_symbols', 'aspose.words_foss.rw.markdown.markdownutil', 'escape_markup_symbols')
    escape_square_brackets = _lazy_import(globals(), 'escape_square_brackets', 'aspose.words_foss.rw.markdown.markdownutil', 'escape_square_brackets')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.writer.markdownwriter import MarkdownWriter


class MarkdownHyperlinkWriter(MarkdownFieldWriter):
    __mail_to_prefix: str = "mailto:"

    def __init__(self, fieldStart: FieldStart, linkDefinitionWriter: MarkdownLinkDefinitionWriter, writer: MarkdownWriter) -> None:
        self.__field_code_hyperlink: FieldCodeHyperlink = None
        super().__init__(fieldStart, writer)
        self.__link_definition_writer: MarkdownLinkDefinitionWriter = linkDefinitionWriter
        self.__link_export_mode: MarkdownLinkExportMode = writer.save_options.link_export_mode
        self.__field_type: FieldType = fieldStart.field_type

    @property
    def is_valid_autolink(self) -> bool:

        display_text = self.field_result.to_string()
        target = self.__field_code_hyperlink.h_ref.to_string(False)

        # To be a valid Autolink, the target must be the same as display text.
        if target == display_text or (
            # The MailTo prefix can be omitted at the beginning of the target (see TestAutolinkP()).
            CultureInfo.invariant_culture.compare_info.is_prefix(
                target, self.__mail_to_prefix, CompareOptions.IgnoreCase)
            and target[len(self.__mail_to_prefix):] == display_text
        ):
            return AutolinkInlineBlock.is_valid(target, 0, len(target) - 1)

        return False

    def on_field_separator(self, fieldSeparator: FieldSeparator) -> None:
        text = self.field_result.to_string()
        if not stringutil.has_chars(text):
            return

        # NOTE: FieldCodeHyperlink.Parse() cannot understand double quotes and backslashes
        # in the screen tip, if they are not escaped. Backslashes are thrown out.
        # The screen tip is cut at the first unescaped double quote.
        self.__field_code_hyperlink = FieldCodeHyperlink.parse(text)

        # WORDSNET-25816 The trick with replacing FieldCodeHyperlink SubAddress by FieldRef Address
        # allows us to implement FieldRef support without introducing a new separate field writer.
        # WORDSNET-28104 Added the same trick for FieldPageRef.
        if (self.__field_type == FieldType.FieldRef) or (self.__field_type == FieldType.FieldPageRef):
            self.__field_code_hyperlink.sub_address = self.__field_code_hyperlink.address
            self.__field_code_hyperlink.address = ""

        self.__link_definition_writer.on_hyperlink(self.__field_code_hyperlink)

        super().on_field_separator(fieldSeparator)

    @property
    def text(self) -> str:
        # WORDSNET-26087 There is only a hidden text in FieldCode. We need a resilience for this case.
        hyperlink = self.__field_code_hyperlink
        if hyperlink is None:
            return ""

        if self.is_valid_autolink:
            return (AutolinkInlineBlock.OpeningDelimiter + self.field_result.to_string()
                    + AutolinkInlineBlock.ClosingDelimiter)

        display_text = escape_square_brackets(self.field_result.to_string())
        reference_string = MarkdownLinkDefinitionWriter.get_reference_string(hyperlink)
        href = hyperlink.h_ref.to_string(False)
        target = escape_markup_symbols(href)
        screen_tip = hyperlink.screen_tip
        title = ""
        if len(screen_tip) > 0:
            title = ' "' + escape_double_quotes(
                screen_tip.replace(LineBreakChar, HardLineBreakSlashChar)) + '"'

        if stringutil.has_chars(target) and CultureInfo.invariant_culture.compare_info.is_prefix(
                target, "#", CompareOptions.None_):
            # WORDSNET-24954 ToLowerInvariant() is a workaround for html import of mixed case links.
            # See TestExportMixedCaseLinks() for more details.
            target = CultureInfo.invariant_culture.text_info.to_lower(target)

        if not self.__link_definition_writer.has_full_reference_link_definition(
                reference_string, href, screen_tip):
            new_reference = LinkTextBlock.OpeningDelimiter + display_text + LinkTextBlock.ClosingDelimiter
            self.__link_definition_writer.set_reference(new_reference, href, screen_tip)

        # Exported as Inline if the corresponding option is set or if the reference link could not have been resolved.
        is_export_as_inline = (self.__link_export_mode == MarkdownLinkExportMode.Inline) or (
            not self.__link_definition_writer.has_collapsed_link_definition(href, screen_tip))
        # Exported as a shortcut if referenceLabel is empty or matches the display result text of the current field.
        is_export_as_shortcut = (reference_string == "") or (
            reference_string[1:len(reference_string) - 1] == display_text)

        if is_export_as_inline:
            return (LinkTextBlock.OpeningDelimiter + display_text + LinkTextBlock.ClosingDelimiter
                    + LinkDestinationBlock.OpeningDelimiter + target + title
                    + LinkDestinationBlock.ClosingDelimiter)
        if is_export_as_shortcut:
            return LinkTextBlock.OpeningDelimiter + display_text + LinkTextBlock.ClosingDelimiter
        return (LinkTextBlock.OpeningDelimiter + display_text + LinkTextBlock.ClosingDelimiter
                + reference_string)