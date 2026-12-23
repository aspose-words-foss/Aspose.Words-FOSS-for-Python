# generated from process group chartyvaluetype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ChartYValueType(IntEnum):

    DOUBLE = 0
    Double = DOUBLE
    DATE_TIME = 1
    DateTime = DATE_TIME
    TIME = 2
    Time = TIME

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ChartYValueType.name = _api.names({'DATE_TIME': 'DateTime', 'DOUBLE': 'Double', 'TIME': 'Time'})
