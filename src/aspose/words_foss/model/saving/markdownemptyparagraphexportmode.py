# generated from process group markdownemptyparagraphexportmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MarkdownEmptyParagraphExportMode(IntEnum):

    EMPTY_LINE = 0
    EmptyLine = EMPTY_LINE
    MARKDOWN_HARD_LINE_BREAK = 1
    MarkdownHardLineBreak = MARKDOWN_HARD_LINE_BREAK
    NONE = 2
    None_ = NONE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MarkdownEmptyParagraphExportMode.name = _api.names({'EMPTY_LINE': 'EmptyLine', 'MARKDOWN_HARD_LINE_BREAK': 'MarkdownHardLineBreak', 'NONE': 'None_'})
