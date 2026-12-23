from __future__ import annotations

import enum


class Orientation(enum.IntEnum):
    """Position of the first stored row and column of a TIFF image (tag ORIENTATION).

    Values are the TIFF codes. As in C#, a cast of any integer succeeds: an
    integer that names no member gives a nameless pseudo-member equal to it.
    """

    TOPLEFT = 1
    TOPRIGHT = 2
    BOTRIGHT = 3
    BOTLEFT = 4
    LEFTTOP = 5
    RIGHTTOP = 6
    RIGHTBOT = 7
    LEFTBOT = 8

    @classmethod
    def _missing_(cls, value: object) -> Orientation | None:
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = None
        member._value_ = int(value)
        return member
