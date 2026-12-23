# generated from process group digestalgorithm
from __future__ import annotations
from enum import IntEnum

class DigestAlgorithm(IntEnum):

    Unknown = 0
    Sha1 = 1
    Sha224 = 2
    Sha256 = 3
    Sha384 = 4
    Sha512 = 5
    MD2 = 6
    MD4 = 7
    MD5 = 8
    RipeMD160 = 9

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
