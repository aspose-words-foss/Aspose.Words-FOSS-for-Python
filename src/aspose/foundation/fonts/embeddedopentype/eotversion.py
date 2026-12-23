# generated from process group eotversion
from __future__ import annotations
from enum import IntEnum

class EotVersion(IntEnum):

    Unknown = 0
    Version10 = 65536
    Version21 = 131073
    Version22 = 131074

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
