# generated from process group textboxanchor
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TextBoxAnchor(IntEnum):

    TOP = 0
    Top = TOP
    MIDDLE = 1
    Middle = MIDDLE
    BOTTOM = 2
    Bottom = BOTTOM
    TOP_CENTERED = 3
    TopCentered = TOP_CENTERED
    MIDDLE_CENTERED = 4
    MiddleCentered = MIDDLE_CENTERED
    BOTTOM_CENTERED = 5
    BottomCentered = BOTTOM_CENTERED
    TOP_BASELINE = 6
    TopBaseline = TOP_BASELINE
    BOTTOM_BASELINE = 7
    BottomBaseline = BOTTOM_BASELINE
    TOP_CENTERED_BASELINE = 8
    TopCenteredBaseline = TOP_CENTERED_BASELINE
    BOTTOM_CENTERED_BASELINE = 9
    BottomCenteredBaseline = BOTTOM_CENTERED_BASELINE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TextBoxAnchor.name = _api.names({'BOTTOM': 'Bottom', 'BOTTOM_BASELINE': 'BottomBaseline', 'BOTTOM_CENTERED': 'BottomCentered', 'BOTTOM_CENTERED_BASELINE': 'BottomCenteredBaseline', 'MIDDLE': 'Middle', 'MIDDLE_CENTERED': 'MiddleCentered', 'TOP': 'Top', 'TOP_BASELINE': 'TopBaseline', 'TOP_CENTERED': 'TopCentered', 'TOP_CENTERED_BASELINE': 'TopCenteredBaseline'})
