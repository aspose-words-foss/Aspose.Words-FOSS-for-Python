# generated from process group txtofficemathexportmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TxtOfficeMathExportMode(IntEnum):

    TEXT = 0
    Text = TEXT
    LATEX = 3
    Latex = LATEX

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TxtOfficeMathExportMode.name = _api.names({'LATEX': 'Latex', 'TEXT': 'Text'})
