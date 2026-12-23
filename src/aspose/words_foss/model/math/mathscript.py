# generated from process group mathscript
from __future__ import annotations
from enum import IntEnum

class MathScript(IntEnum):

    Roman = 0
    Script = 1
    Fraktur = 2
    DoubleStruck = 3
    SansSerif = 4
    Monospace = 5
    Default = 0

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
