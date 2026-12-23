# generated from process group bidicharactertype
from __future__ import annotations
from enum import IntEnum

class BidiCharacterType(IntEnum):

    L = 0
    R = 1
    AL = 2
    EN = 3
    ES = 4
    ET = 5
    AN = 6
    CS = 7
    NSM = 8
    BN = 9
    B = 10
    S = 11
    WS = 12
    ON = 13
    PDF = 14
    LRE = 15
    LRO = 16
    RLE = 17
    RLO = 18

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
