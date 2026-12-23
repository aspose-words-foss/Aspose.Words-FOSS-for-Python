# generated from process group nfibvalue
from __future__ import annotations
from enum import IntEnum

class NFibValue(IntEnum):

    Word60ForWin = 101
    Word60ForMac = 103
    Word95 = 104
    Value106 = 106
    Value191 = 191
    Word97Empty = 192
    Word97 = 193
    Word97BiDi = 194
    Word2000 = 217
    Word2002 = 257
    Word2003 = 268
    Word2007 = 274

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
