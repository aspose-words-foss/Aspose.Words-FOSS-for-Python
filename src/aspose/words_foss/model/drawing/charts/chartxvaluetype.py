# generated from process group chartxvaluetype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ChartXValueType(IntEnum):

    STRING = 0
    String = STRING
    DOUBLE = 1
    Double = DOUBLE
    DATE_TIME = 2
    DateTime = DATE_TIME
    TIME = 3
    Time = TIME
    MULTILEVEL = 4
    Multilevel = MULTILEVEL

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ChartXValueType.name = _api.names({'DATE_TIME': 'DateTime', 'DOUBLE': 'Double', 'MULTILEVEL': 'Multilevel', 'STRING': 'String', 'TIME': 'Time'})
