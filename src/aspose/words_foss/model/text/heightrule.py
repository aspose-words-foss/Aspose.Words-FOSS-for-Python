# generated from process group heightrule
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class HeightRule(IntEnum):

    AT_LEAST = 0
    AtLeast = AT_LEAST
    EXACTLY = 1
    Exactly = EXACTLY
    AUTO = 2
    Auto = AUTO

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


HeightRule.name = _api.names({'AT_LEAST': 'AtLeast', 'AUTO': 'Auto', 'EXACTLY': 'Exactly'})
