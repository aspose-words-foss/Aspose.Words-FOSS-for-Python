# generated from process group dmlconstrainttype
from __future__ import annotations
from enum import IntEnum

class DmlConstraintType(IntEnum):

    None_ = 0
    AlignmentOffset = 1
    Bottom = 2
    BeginningMargin = 3
    BeginPadding = 4
    BendingDistance = 5
    BottomMargin = 6
    BottomOffset = 7
    ConnectionDistance = 8
    CenterX = 9
    CenterXOffset = 10
    CenterY = 11
    CenterYOffset = 12
    Diameter = 13
    EndMargin = 14
    EndPadding = 15
    Height = 16
    ArrowheadHeight = 17
    HeightOffset = 18
    Left = 19
    LeftMargin = 20
    LeftOffset = 21
    PrimaryFontSize = 22
    PyramidAccentRatio = 23
    Right = 24
    RightMargin = 25
    RightOffset = 26
    SecondaryFontSize = 27
    SecondarySiblingSpacing = 28
    SiblingSpacing = 29
    Spacing = 30
    StemThickness = 31
    Top = 32
    TopMargin = 33
    TopOffset = 34
    UserA = 35
    UserB = 36
    UserC = 37
    UserD = 38
    UserE = 39
    UserF = 40
    UserG = 41
    UserH = 42
    UserI = 43
    UserJ = 44
    UserK = 45
    UserL = 46
    UserM = 47
    UserN = 48
    UserO = 49
    UserP = 50
    UserQ = 51
    UserR = 52
    UserS = 53
    UserT = 54
    UserU = 55
    UserV = 56
    UserW = 57
    UserX = 58
    UserY = 59
    UserZ = 60
    Width = 61
    ArrowheadWidth = 62
    WidthOffset = 63

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
