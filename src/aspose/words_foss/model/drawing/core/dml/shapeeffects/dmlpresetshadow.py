# generated from process group dmlpresetshadow
from __future__ import annotations
from enum import IntEnum

class DmlPresetShadow(IntEnum):

    TopLeftDropShadow = 0
    TopLeftLargeDropShadow = 1
    BackLeftLongPerspectiveShadow = 2
    BackRightLongPerspectiveShadow = 3
    TopLeftDoubleDropShadow = 4
    BottomRightSmallDropShadow = 5
    FrontLeftLongPerspectiveShadow = 6
    FrontRightLongPerspectiveShadow = 7
    OuterBoxShadow3D = 8
    InnerBoxShadow3D = 9
    BackCenterPerspectiveShadow = 10
    TopRightDropShadow = 11
    FrontBottomShadow = 12
    BackLeftPerspectiveShadow = 13
    BackRightPerspectiveShadow = 14
    BottomLeftDropShadow = 15
    BottomRightDropShadow = 16
    FrontLeftPerspectiveShadow = 17
    FrontRightPerspectiveShadow = 18
    TopLeftSmallDropShadow = 19

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
