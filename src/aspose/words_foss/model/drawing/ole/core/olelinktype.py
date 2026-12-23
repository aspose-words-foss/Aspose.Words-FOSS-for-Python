# generated from process group olelinktype
from __future__ import annotations
from enum import IntEnum

class OleLinkType(IntEnum):

    Picture = 0
    Bitmap = 1
    Html = 2
    Rtf = 3
    Text = 4
    Unicode = 5
    Default = 0

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
