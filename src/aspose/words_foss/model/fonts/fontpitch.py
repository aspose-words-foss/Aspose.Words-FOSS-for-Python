# generated from process group fontpitch
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class FontPitch(IntEnum):

    DEFAULT = 0
    Default = DEFAULT
    FIXED = 1
    Fixed = FIXED
    VARIABLE = 2
    Variable = VARIABLE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


FontPitch.name = _api.names({'DEFAULT': 'Default', 'FIXED': 'Fixed', 'VARIABLE': 'Variable'})
