# generated from process group documentrecoverymode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class DocumentRecoveryMode(IntEnum):

    NONE = 0
    None_ = NONE
    TRY_RECOVER = 1
    TryRecover = TRY_RECOVER

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


DocumentRecoveryMode.name = _api.names({'NONE': 'None_', 'TRY_RECOVER': 'TryRecover'})
