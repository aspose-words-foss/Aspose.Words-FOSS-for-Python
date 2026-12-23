# generated from process group encryptionalgorithm
from __future__ import annotations
from enum import IntEnum

class EncryptionAlgorithm(IntEnum):

    None_ = 0
    PkzipWeak = 1
    Unsupported = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
