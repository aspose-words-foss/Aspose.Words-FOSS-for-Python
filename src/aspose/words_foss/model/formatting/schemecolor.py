# generated from process group schemecolor
from __future__ import annotations
from enum import IntEnum

class SchemeColor(IntEnum):

    Accent1 = 0
    Accent2 = 1
    Accent3 = 2
    Accent4 = 3
    Accent5 = 4
    Accent6 = 5
    Background1 = 6
    Background2 = 7
    Dark1 = 8
    Dark2 = 9
    FollowedHyperlink = 10
    Hyperlink = 11
    Light1 = 12
    Light2 = 13
    Style = 14
    Text1 = 15
    Text2 = 16
    Default = 15

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
