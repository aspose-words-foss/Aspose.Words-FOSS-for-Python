# generated from process group nodechangingaction
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class NodeChangingAction(IntEnum):

    INSERT = 0
    Insert = INSERT
    REMOVE = 1
    Remove = REMOVE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


NodeChangingAction.name = _api.names({'INSERT': 'Insert', 'REMOVE': 'Remove'})
