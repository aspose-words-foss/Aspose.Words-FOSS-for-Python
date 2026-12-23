# generated from process group visitoraction
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class VisitorAction(IntEnum):

    CONTINUE = 0
    Continue = CONTINUE
    SKIP_THIS_NODE = 1
    SkipThisNode = SKIP_THIS_NODE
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


VisitorAction.name = _api.names({'CONTINUE': 'Continue', 'SKIP_THIS_NODE': 'SkipThisNode', 'STOP': 'Stop'})
