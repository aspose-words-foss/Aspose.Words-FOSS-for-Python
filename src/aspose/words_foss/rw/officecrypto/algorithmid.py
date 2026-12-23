# generated from process group algorithmid
from __future__ import annotations
from enum import IntEnum

class AlgorithmId(IntEnum):

    Rc4 = 26625
    Aes128 = 26126
    Aes192 = 26127
    Aes256 = 26128

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
