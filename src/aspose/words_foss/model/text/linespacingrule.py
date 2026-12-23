# generated from process group linespacingrule
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class LineSpacingRule(IntEnum):

    AT_LEAST = 0
    AtLeast = AT_LEAST
    EXACTLY = 1
    Exactly = EXACTLY
    MULTIPLE = 2
    Multiple = MULTIPLE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


LineSpacingRule.name = _api.names({'AT_LEAST': 'AtLeast', 'EXACTLY': 'Exactly', 'MULTIPLE': 'Multiple'})
