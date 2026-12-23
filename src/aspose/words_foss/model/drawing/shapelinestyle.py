# generated from process group shapelinestyle
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ShapeLineStyle(IntEnum):

    SINGLE = 0
    Single = SINGLE
    DOUBLE = 1
    Double = DOUBLE
    THICK_THIN = 2
    ThickThin = THICK_THIN
    THIN_THICK = 3
    ThinThick = THIN_THICK
    TRIPLE = 4
    Triple = TRIPLE
    DEFAULT = 0
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ShapeLineStyle.name = _api.names({'DEFAULT': 'Default', 'DOUBLE': 'Double', 'SINGLE': 'Single', 'THICK_THIN': 'ThickThin', 'THIN_THICK': 'ThinThick', 'TRIPLE': 'Triple'})
