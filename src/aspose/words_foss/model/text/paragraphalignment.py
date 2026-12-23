# generated from process group paragraphalignment
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ParagraphAlignment(IntEnum):

    LEFT = 0
    Left = LEFT
    CENTER = 1
    Center = CENTER
    RIGHT = 2
    Right = RIGHT
    JUSTIFY = 3
    Justify = JUSTIFY
    DISTRIBUTED = 4
    Distributed = DISTRIBUTED
    ARABIC_MEDIUM_KASHIDA = 5
    ArabicMediumKashida = ARABIC_MEDIUM_KASHIDA
    ARABIC_HIGH_KASHIDA = 7
    ArabicHighKashida = ARABIC_HIGH_KASHIDA
    ARABIC_LOW_KASHIDA = 8
    ArabicLowKashida = ARABIC_LOW_KASHIDA
    THAI_DISTRIBUTED = 9
    ThaiDistributed = THAI_DISTRIBUTED
    MATH_ELEMENT_CENTER_AS_GROUP = 10
    MathElementCenterAsGroup = MATH_ELEMENT_CENTER_AS_GROUP

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ParagraphAlignment.name = _api.names({'ARABIC_HIGH_KASHIDA': 'ArabicHighKashida', 'ARABIC_LOW_KASHIDA': 'ArabicLowKashida', 'ARABIC_MEDIUM_KASHIDA': 'ArabicMediumKashida', 'CENTER': 'Center', 'DISTRIBUTED': 'Distributed', 'JUSTIFY': 'Justify', 'LEFT': 'Left', 'MATH_ELEMENT_CENTER_AS_GROUP': 'MathElementCenterAsGroup', 'RIGHT': 'Right', 'THAI_DISTRIBUTED': 'ThaiDistributed'})
