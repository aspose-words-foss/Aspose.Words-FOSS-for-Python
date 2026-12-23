# generated from process group word97color
from __future__ import annotations
from enum import IntEnum

class Word97Color(IntEnum):

    Auto = 0
    Black = 1
    Blue = 2
    Cyan = 3
    Green = 4
    Magenta = 5
    Red = 6
    Yellow = 7
    White = 8
    DarkBlue = 9
    DarkCyan = 10
    DarkGreen = 11
    DarkMagenta = 12
    DarkRed = 13
    DarkYellow = 14
    DarkGray = 15
    LightGray = 16

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
