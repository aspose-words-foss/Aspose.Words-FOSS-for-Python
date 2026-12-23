# generated from process group endnoteposition
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class EndnotePosition(IntEnum):

    END_OF_SECTION = 0
    EndOfSection = END_OF_SECTION
    END_OF_DOCUMENT = 3
    EndOfDocument = END_OF_DOCUMENT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


EndnotePosition.name = _api.names({'END_OF_DOCUMENT': 'EndOfDocument', 'END_OF_SECTION': 'EndOfSection'})
