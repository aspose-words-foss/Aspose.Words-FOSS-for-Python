# generated from process group revisionsview
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class RevisionsView(IntEnum):

    ORIGINAL = 0
    Original = ORIGINAL
    FINAL = 1
    Final = FINAL

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


RevisionsView.name = _api.names({'FINAL': 'Final', 'ORIGINAL': 'Original'})
