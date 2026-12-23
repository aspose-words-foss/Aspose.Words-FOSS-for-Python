# generated from process group dmltextbodypropertiesdefaultsids
from __future__ import annotations
from enum import IntEnum

class DmlTextBodyPropertiesDefaultsIds(IntEnum):

    Anchor = 0
    AnchorCenter = 1
    AreFirstAndLastParagraphsUseSpacing = 2
    ColumnNumber = 3
    ColumnOrder = 4
    ForceAntiAlias = 5
    FromWordArt = 6
    IsTextUpright = 7
    Rotation = 8
    HasDefaultRotation = 9
    SpaceBetweenColumns = 10
    TextHorizontalOverflow = 11
    TextVerticalOverflow = 12
    TextOrientation = 13
    TextWrappingType = 14
    UseCompatibleLineSpacing = 15
    LeftInset = 16
    TopInset = 17
    RightInset = 18
    BottomInset = 19

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
