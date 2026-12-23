# generated from process group findreplacedirection
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class FindReplaceDirection(IntEnum):

    FORWARD = 0
    Forward = FORWARD
    BACKWARD = 1
    Backward = BACKWARD

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


FindReplaceDirection.name = _api.names({'BACKWARD': 'Backward', 'FORWARD': 'Forward'})
