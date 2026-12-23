# generated from process group cssdeclarationorigin
from __future__ import annotations
from enum import IntEnum

class CssDeclarationOrigin(IntEnum):

    Author = 0
    User = 1
    UserAgent = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
