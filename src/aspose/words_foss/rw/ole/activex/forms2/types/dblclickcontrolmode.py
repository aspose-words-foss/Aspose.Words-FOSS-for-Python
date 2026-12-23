# generated from process group dblclickcontrolmode
from __future__ import annotations
from enum import IntEnum

class DblClickControlMode(IntEnum):

    SelectText = 0
    EditCode = 1
    EditProperties = 2
    Inherit = 254

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
