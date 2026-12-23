# generated from process group zipentrysource
from __future__ import annotations
from enum import IntEnum

class ZipEntrySource(IntEnum):

    None_ = 0
    FileSystem = 1
    Stream = 2
    ZipFile = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
