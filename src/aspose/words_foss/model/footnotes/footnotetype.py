# generated from process group footnotetype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class FootnoteType(IntEnum):

    FOOTNOTE = 0
    Footnote = FOOTNOTE
    ENDNOTE = 1
    Endnote = ENDNOTE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


FootnoteType.name = _api.names({'ENDNOTE': 'Endnote', 'FOOTNOTE': 'Footnote'})
