# generated from process group dmltextshapetype
from __future__ import annotations
from enum import IntEnum

class DmlTextShapeType(IntEnum):

    None_ = 0
    TextNoShape = 1
    TextPlain = 2
    TextStop = 3
    TextTriangle = 4
    TextTriangleInverted = 5
    TextChevron = 6
    TextChevronInverted = 7
    TextRingInside = 8
    TextRingOutside = 9
    TextArchUp = 10
    TextArchDown = 11
    TextCircle = 12
    TextButton = 13
    TextArchUpPour = 14
    TextArchDownPour = 15
    TextCirclePour = 16
    TextButtonPour = 17
    TextCurveUp = 18
    TextCurveDown = 19
    TextCanUp = 20
    TextCanDown = 21
    TextWave1 = 22
    TextWave2 = 23
    TextDoubleWave1 = 24
    TextWave4 = 25
    TextInflate = 26
    TextDeflate = 27
    TextInflateBottom = 28
    TextDeflateBottom = 29
    TextInflateTop = 30
    TextDeflateTop = 31
    TextDeflateInflate = 32
    TextDeflateInflateDeflate = 33
    TextFadeRight = 34
    TextFadeLeft = 35
    TextFadeUp = 36
    TextFadeDown = 37
    TextSlantUp = 38
    TextSlantDown = 39
    TextCascadeUp = 40
    TextCascadeDown = 41

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
