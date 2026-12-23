# generated from process group namestring
from __future__ import annotations
from enum import IntEnum

class NameString(IntEnum):

    CopyrightNotice = 0
    FamilyName = 1
    SubFamilyName = 2
    FontId = 3
    FullFontName = 4
    Version = 5
    PostSciptName = 6
    Trademark = 7
    Manufacturer = 8
    Designed = 9
    Description = 10

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
