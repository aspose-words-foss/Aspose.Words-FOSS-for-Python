# generated from process group htmlelementdisplaystate
from __future__ import annotations
from enum import IntEnum

class HtmlElementDisplayState(IntEnum):

    Visible = 0
    Hidden = 1
    None_ = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
