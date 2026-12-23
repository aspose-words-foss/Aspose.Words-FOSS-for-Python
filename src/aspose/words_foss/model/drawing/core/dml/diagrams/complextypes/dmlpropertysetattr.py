# generated from process group dmlpropertysetattr
from __future__ import annotations
from enum import IntEnum

class DmlPropertySetAttr(IntEnum):

    PresAssocId = 0
    PresName = 1
    PresStyleLbl = 2
    PresStyleIdx = 3
    PresStyleCnt = 4
    LoTypeId = 5
    LoCatId = 6
    QsTypeId = 7
    QsCatId = 8
    CsTypeId = 9
    CsCatId = 10
    Coherent3DOff = 11
    PhldrT = 12
    Phldr = 13
    CustAng = 14
    CustFlipVert = 15
    CustFlipHor = 16
    CustSzX = 17
    CustSzY = 18
    CustScaleX = 19
    CustScaleY = 20
    CustT = 21
    CustLinFactX = 22
    CustLinFactY = 23
    CustLinFactNeighborX = 24
    CustLinFactNeighborY = 25
    CustRadScaleRad = 26
    CustRadScaleInc = 27

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
