# generated from process group cellmerge
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class CellMerge(IntEnum):

    NONE = 0
    None_ = NONE
    FIRST = 1
    First = FIRST
    PREVIOUS = 2
    Previous = PREVIOUS

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


CellMerge.name = _api.names({'FIRST': 'First', 'NONE': 'None_', 'PREVIOUS': 'Previous'})
