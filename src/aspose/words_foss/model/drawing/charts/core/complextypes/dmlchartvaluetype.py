# generated from process group dmlchartvaluetype
from __future__ import annotations
from enum import IntEnum

class DmlChartValueType(IntEnum):

    None_ = 0
    String = 1
    Numeric = 2
    MultiLvlString = 3
    MultiLvlNumeric = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
