# generated from process group vbareferencetype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class VbaReferenceType(IntEnum):

    REGISTERED = 13
    Registered = REGISTERED
    PROJECT = 14
    Project = PROJECT
    ORIGINAL = 51
    Original = ORIGINAL
    CONTROL = 47
    Control = CONTROL

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


VbaReferenceType.name = _api.names({'CONTROL': 'Control', 'ORIGINAL': 'Original', 'PROJECT': 'Project', 'REGISTERED': 'Registered'})
