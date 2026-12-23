# generated from process group arrowwidth
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ArrowWidth(IntEnum):

    NARROW = 0
    Narrow = NARROW
    MEDIUM = 1
    Medium = MEDIUM
    WIDE = 2
    Wide = WIDE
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


ArrowWidth.name = _api.names({'DEFAULT': 'Default', 'MEDIUM': 'Medium', 'NARROW': 'Narrow', 'WIDE': 'Wide'})
