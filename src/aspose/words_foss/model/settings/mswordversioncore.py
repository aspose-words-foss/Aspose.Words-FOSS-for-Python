# generated from process group mswordversioncore
from __future__ import annotations
from enum import IntEnum

class MsWordVersionCore(IntEnum):

    Unspecified = 0
    Word1997 = 8
    Word2000 = 9
    Word2002 = 10
    Word2003 = 11
    Word2007 = 12
    Word2010 = 14
    Word2013 = 15
    Word2016 = 16
    Word2019 = 17

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
