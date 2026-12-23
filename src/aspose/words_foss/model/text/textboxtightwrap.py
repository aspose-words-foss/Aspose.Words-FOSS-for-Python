# generated from process group textboxtightwrap
from __future__ import annotations
from enum import IntEnum

class TextboxTightWrap(IntEnum):

    None_ = 0
    AllLines = 1
    FirstAndLastLine = 2
    FirstLineOnly = 3
    LastLineOnly = 4
    Default = 0

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
