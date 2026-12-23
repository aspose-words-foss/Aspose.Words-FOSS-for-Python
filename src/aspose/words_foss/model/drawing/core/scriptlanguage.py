# generated from process group scriptlanguage
from __future__ import annotations
from enum import IntEnum

class ScriptLanguage(IntEnum):

    None_ = -1
    JavaScript = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
