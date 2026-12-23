# generated from process group markdownlistexportmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MarkdownListExportMode(IntEnum):

    MARKDOWN_SYNTAX = 0
    MarkdownSyntax = MARKDOWN_SYNTAX
    PLAIN_TEXT = 1
    PlainText = PLAIN_TEXT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MarkdownListExportMode.name = _api.names({'MARKDOWN_SYNTAX': 'MarkdownSyntax', 'PLAIN_TEXT': 'PlainText'})
