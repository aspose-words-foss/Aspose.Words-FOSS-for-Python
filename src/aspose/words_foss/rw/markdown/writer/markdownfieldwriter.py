from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.fonts import fontutil
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.rw.markdown.writer.markdownemphaseswriter import MarkdownEmphasesWriter
    from aspose.words_foss.rw.txt.writer.txtcontentlines import TxtContentLines
    from aspose.words_foss.rw.txt.writer.txtwriterbase import TxtWriterBase
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    MarkdownEmphasesWriter = _lazy_import(globals(), 'MarkdownEmphasesWriter', 'aspose.words_foss.rw.markdown.writer.markdownemphaseswriter', 'MarkdownEmphasesWriter')
    TxtContentLines = _lazy_import(globals(), 'TxtContentLines', 'aspose.words_foss.rw.txt.writer.txtcontentlines', 'TxtContentLines')
    TxtWriterBase = _lazy_import(globals(), 'TxtWriterBase', 'aspose.words_foss.rw.txt.writer.txtwriterbase', 'TxtWriterBase')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.rw.markdown.writer.markdownlinkdefinitionwriter import MarkdownLinkDefinitionWriter
    from aspose.words_foss.rw.markdown.writer.markdownwriter import MarkdownWriter
    from aspose.words_foss.model.text.run import Run


def _utf16_units(text: str):
    # C# iterates a string by UTF-16 code units; a character outside the BMP is two.
    for c in text:
        code = ord(c)
        if code > 0xFFFF:
            code -= 0x10000
            yield chr(0xD800 + (code >> 10))
            yield chr(0xDC00 + (code & 0x3FF))
        else:
            yield c


def _is_white_space(c: str) -> bool:
    # char.IsWhiteSpace: Python's isspace also takes U+001C..U+001F, which .NET does not.
    return c.isspace() and not ("\x1c" <= c <= "\x1f")


class MarkdownFieldWriter:
    def __init__(self, fieldStart: FieldStart, writer: MarkdownWriter) -> None:
        self.__is_field_result = False
        self.__field_start = None
        self.__field_result: TxtContentLines = TxtContentLines()
        argumentutil.check_not_null(fieldStart, "FieldStart")
        self.field_start = fieldStart
        self.__emphases_writer: MarkdownEmphasesWriter = MarkdownEmphasesWriter(
            self.__field_result,
            None,
            writer,
        )

    def append_next_sibling_emphases(self, fieldChar: FieldChar) -> None:
        emphasis_src = (
            None
            if fieldChar is None
            else fieldChar.next_sibling_of_types(NodeType.Run, NodeType.Footnote)
        )
        self.__emphases_writer.append_emphases(emphasis_src)

    def append_text(self, text: str) -> None:
        if text is None:
            return
        for c in _utf16_units(text):
            if self.is_field_result and not _is_white_space(c):
                self.__emphases_writer.flush_pending_opening_emphases()
            self.field_result.append(fontutil.unicode_to_symbol(c))

    def append_to_field_result(self, text: str) -> None:
        self.field_result.append(text)

    @staticmethod
    def create(fieldStart: FieldStart, linkDefinitionWriter: MarkdownLinkDefinitionWriter, writer: MarkdownWriter) -> MarkdownFieldWriter:
        from aspose.words_foss.rw.markdown.writer.markdownhyperlinkwriter import MarkdownHyperlinkWriter

        field_type = fieldStart.field_type
        if field_type == FieldType.FieldRef or field_type == FieldType.FieldHyperlink:
            return MarkdownHyperlinkWriter(fieldStart, linkDefinitionWriter, writer)
        if field_type == FieldType.FieldPageRef:
            # Simple check for nested ref fields to avoid escaping in the child field.
            field_writer = writer.field_writer
            if field_writer is not None and MarkdownFieldWriter.is_ref_field(field_writer.field_start):
                return MarkdownFieldWriter(fieldStart, writer)
            return MarkdownHyperlinkWriter(fieldStart, linkDefinitionWriter, writer)
        return MarkdownFieldWriter(fieldStart, writer)

    @property
    def field_result(self) -> StringBuilder:
        return self.__field_result.current_line

    @property
    def field_start(self) -> FieldStart:
        return self.__field_start

    @field_start.setter
    def field_start(self, value: FieldStart) -> None:
        self.__field_start = value

    def flush_text(self) -> str:
        text = self.on_field_end(None)
        self.field_result.length = 0
        return text

    @property
    def is_field_result(self) -> bool:
        return self.__is_field_result

    @is_field_result.setter
    def is_field_result(self, value: bool) -> None:
        self.__is_field_result = value

    @staticmethod
    def is_ref_field(fieldStart: FieldStart) -> bool:
        field_type = fieldStart.field_type
        return (
            field_type == FieldType.FieldRef
            or field_type == FieldType.FieldHyperlink
            or field_type == FieldType.FieldPageRef
        )

    def on_field_end(self, fieldEnd: FieldEnd) -> str:
        self.append_next_sibling_emphases(None)
        return self.text

    def on_field_separator(self, fieldSeparator: FieldSeparator) -> None:
        self.is_field_result = True
        # WORDSNET-23165 By default, lets ignore text in FieldCode part.
        self.__field_result.clear()

    def on_run(self, run: Run) -> None:
        text = TxtWriterBase.get_text(run)
        if self.is_field_result:
            self.__emphases_writer.append_emphases(run)
        self.append_text(text)

    @property
    def text(self) -> str:
        return self.field_result.to_string()