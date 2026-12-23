# generated from process group zip64mode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class Zip64Mode(IntEnum):

    NEVER = 0
    Never = NEVER
    IF_NECESSARY = 1
    IfNecessary = IF_NECESSARY
    ALWAYS = 2
    Always = ALWAYS

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


Zip64Mode.name = _api.names({'ALWAYS': 'Always', 'IF_NECESSARY': 'IfNecessary', 'NEVER': 'Never'})
