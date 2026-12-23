# generated from process group crcencoding
from __future__ import annotations
from enum import IntEnum

class CrcEncoding(IntEnum):

    CRC16 = 0
    CRC32 = 1
    CRC_CCITT = 2
    CRC_CCITT_Reverse = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
