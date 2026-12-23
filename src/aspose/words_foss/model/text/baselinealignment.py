# generated from process group baselinealignment
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class BaselineAlignment(IntEnum):

    TOP = 0
    Top = TOP
    CENTER = 1
    Center = CENTER
    BASELINE = 2
    Baseline = BASELINE
    BOTTOM = 3
    Bottom = BOTTOM
    AUTO = 4
    Auto = AUTO

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


BaselineAlignment.name = _api.names({'AUTO': 'Auto', 'BASELINE': 'Baseline', 'BOTTOM': 'Bottom', 'CENTER': 'Center', 'TOP': 'Top'})
