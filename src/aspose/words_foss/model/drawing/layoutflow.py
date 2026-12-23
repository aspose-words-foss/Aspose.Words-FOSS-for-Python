# generated from process group layoutflow
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class LayoutFlow(IntEnum):

    HORIZONTAL = 0
    Horizontal = HORIZONTAL
    TOP_TO_BOTTOM_IDEOGRAPHIC = 1
    TopToBottomIdeographic = TOP_TO_BOTTOM_IDEOGRAPHIC
    BOTTOM_TO_TOP = 2
    BottomToTop = BOTTOM_TO_TOP
    TOP_TO_BOTTOM = 3
    TopToBottom = TOP_TO_BOTTOM
    HORIZONTAL_IDEOGRAPHIC = 4
    HorizontalIdeographic = HORIZONTAL_IDEOGRAPHIC
    VERTICAL = 5
    Vertical = VERTICAL

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


LayoutFlow.name = _api.names({'BOTTOM_TO_TOP': 'BottomToTop', 'HORIZONTAL': 'Horizontal', 'HORIZONTAL_IDEOGRAPHIC': 'HorizontalIdeographic', 'TOP_TO_BOTTOM': 'TopToBottom', 'TOP_TO_BOTTOM_IDEOGRAPHIC': 'TopToBottomIdeographic', 'VERTICAL': 'Vertical'})
