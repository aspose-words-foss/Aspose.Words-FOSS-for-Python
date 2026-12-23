# generated from process group dmlpresetcameratype
from __future__ import annotations
from enum import IntEnum

class DmlPresetCameraType(IntEnum):

    LegacyObliqueTopLeft = 0
    LegacyObliqueTop = 1
    LegacyObliqueTopRight = 2
    LegacyObliqueLeft = 3
    LegacyObliqueFront = 4
    LegacyObliqueRight = 5
    LegacyObliqueBottomLeft = 6
    LegacyObliqueBottom = 7
    LegacyObliqueBottomRight = 8
    LegacyPerspectiveTopLeft = 9
    LegacyPerspectiveTop = 10
    LegacyPerspectiveTopRight = 11
    LegacyPerspectiveLeft = 12
    LegacyPerspectiveFront = 13
    LegacyPerspectiveRight = 14
    LegacyPerspectiveBottomLeft = 15
    LegacyPerspectiveBottom = 16
    LegacyPerspectiveBottomRight = 17
    OrthographicFront = 18
    IsometricTopUp = 19
    IsometricTopDown = 20
    IsometricBottomUp = 21
    IsometricBottomDown = 22
    IsometricLeftUp = 23
    IsometricLeftDown = 24
    IsometricRightUp = 25
    IsometricRightDown = 26
    IsometricOffAxis1Left = 27
    IsometricOffAxis1Right = 28
    IsometricOffAxis1Top = 29
    IsometricOffAxis2Left = 30
    IsometricOffAxis2Right = 31
    IsometricOffAxis2Top = 32
    IsometricOffAxis3Left = 33
    IsometricOffAxis3Right = 34
    IsometricOffAxis3Bottom = 35
    IsometricOffAxis4Left = 36
    IsometricOffAxis4Right = 37
    IsometricOffAxis4Bottom = 38
    ObliqueTopLeft = 39
    ObliqueTop = 40
    ObliqueTopRight = 41
    ObliqueLeft = 42
    ObliqueRight = 43
    ObliqueBottomLeft = 44
    ObliqueBottom = 45
    ObliqueBottomRight = 46
    PerspectiveFront = 47
    PerspectiveLeft = 48
    PerspectiveRight = 49
    PerspectiveAbove = 50
    PerspectiveBelow = 51
    PerspectiveAboveLeftFacing = 52
    PerspectiveAboveRightFacing = 53
    PerspectiveContrastingLeftFacing = 54
    PerspectiveContrastingRightFacing = 55
    PerspectiveHeroicLeftFacing = 56
    PerspectiveHeroicRightFacing = 57
    PerspectiveHeroicExtremeLeftFacing = 58
    PerspectiveHeroicExtremeRightFacing = 59
    PerspectiveRelaxed = 60
    PerspectiveRelaxedModerately = 61

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
