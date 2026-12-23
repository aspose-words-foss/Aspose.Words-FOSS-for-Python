# generated from process group applicationtype
from __future__ import annotations
from enum import IntEnum

class ApplicationType(IntEnum):

    Unknown = 0
    MsWord = 1
    WpsOffice = 2
    OpenOfficeWriter = 3
    MsWorks = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
