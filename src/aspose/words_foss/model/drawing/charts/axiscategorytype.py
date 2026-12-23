# generated from process group axiscategorytype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class AxisCategoryType(IntEnum):

    AUTOMATIC = 0
    Automatic = AUTOMATIC
    CATEGORY = 1
    Category = CATEGORY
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


AxisCategoryType.name = _api.names({'AUTOMATIC': 'Automatic', 'CATEGORY': 'Category', 'TIME': 'Time'})
