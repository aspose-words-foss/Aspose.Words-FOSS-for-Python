# generated from process group chartaxistype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ChartAxisType(IntEnum):

    CATEGORY = 0
    Category = CATEGORY
    SERIES = 1
    Series = SERIES
    VALUE = 2
    Value = VALUE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ChartAxisType.name = _api.names({'CATEGORY': 'Category', 'SERIES': 'Series', 'VALUE': 'Value'})
