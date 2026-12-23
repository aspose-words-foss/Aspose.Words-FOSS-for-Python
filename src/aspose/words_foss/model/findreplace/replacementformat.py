# generated from process group replacementformat
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ReplacementFormat(IntEnum):

    TEXT = 0
    Text = TEXT
    MARKDOWN = 1
    Markdown = MARKDOWN
    HTML = 2
    Html = HTML

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ReplacementFormat.name = _api.names({'HTML': 'Html', 'MARKDOWN': 'Markdown', 'TEXT': 'Text'})
