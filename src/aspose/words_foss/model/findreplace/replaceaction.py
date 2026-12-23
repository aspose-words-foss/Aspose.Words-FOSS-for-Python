# generated from process group replaceaction
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ReplaceAction(IntEnum):

    REPLACE = 0
    Replace = REPLACE
    SKIP = 1
    Skip = SKIP
    STOP = 2
    Stop = STOP

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ReplaceAction.name = _api.names({'REPLACE': 'Replace', 'SKIP': 'Skip', 'STOP': 'Stop'})
