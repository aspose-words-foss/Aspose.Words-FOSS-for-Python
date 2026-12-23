# generated from process group screensize
from __future__ import annotations
from enum import IntEnum

class ScreenSize(IntEnum):

    Size544x376 = 0
    Size640x480 = 1
    Size720x512 = 2
    Size800x600 = 3
    Size1024x768 = 4
    Size1152x882 = 5
    Size1152x900 = 6
    Size1280x1024 = 7
    Size1600x1200 = 8
    Size1800x1440 = 9
    Size1920x1200 = 10

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
