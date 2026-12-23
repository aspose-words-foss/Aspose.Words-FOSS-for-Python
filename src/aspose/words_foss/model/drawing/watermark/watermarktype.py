# generated from process group watermarktype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class WatermarkType(IntEnum):

    TEXT = 0
    Text = TEXT
    IMAGE = 1
    Image = IMAGE
    NONE = 2
    None_ = NONE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


WatermarkType.name = _api.names({'IMAGE': 'Image', 'NONE': 'None_', 'TEXT': 'Text'})
