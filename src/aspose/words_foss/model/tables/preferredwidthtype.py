# generated from process group preferredwidthtype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class PreferredWidthType(IntEnum):

    AUTO = 1
    Auto = AUTO
    PERCENT = 2
    Percent = PERCENT
    POINTS = 3
    Points = POINTS

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


PreferredWidthType.name = _api.names({'AUTO': 'Auto', 'PERCENT': 'Percent', 'POINTS': 'Points'})
