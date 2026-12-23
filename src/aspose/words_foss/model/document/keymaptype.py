# generated from process group keymaptype
from __future__ import annotations
from enum import IntEnum

class KeyMapType(IntEnum):

    None_ = 0
    Mask = 1
    AllocatedCommand = 2
    FixedCommand = 3
    Macro = 4
    InsertCharacter = 5
    LegacyMacro = 6

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
