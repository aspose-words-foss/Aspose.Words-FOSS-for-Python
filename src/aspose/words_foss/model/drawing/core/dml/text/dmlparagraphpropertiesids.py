# generated from process group dmlparagraphpropertiesids
from __future__ import annotations
from enum import IntEnum

class DmlParagraphPropertiesIds(IntEnum):

    Level = 0
    Alignment = 1
    DefaultTabSize = 2
    IsEastAsianLineBreakAllowed = 3
    FontAlignment = 4
    IsHangingPunctuationAllowed = 5
    TextIdentation = 6
    IsLatinLineBreakAllowed = 7
    LeftMargin = 8
    RightMargin = 9
    RightToLeftFlowDirection = 10
    DefaultRunProperties = 11
    LineSpacing = 12
    SpaceAfter = 13
    SpaceBefore = 14
    Bullet = 15
    BulletSize = 16
    BulletColor = 17
    BulletFont = 18
    TabList = 19
    Extensions = 20

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
