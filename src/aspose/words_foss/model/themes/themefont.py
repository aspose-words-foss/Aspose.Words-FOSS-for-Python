# generated from process group themefont
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ThemeFont(IntEnum):

    NONE = 0
    None_ = NONE
    MAJOR = 1
    Major = MAJOR
    MINOR = 2
    Minor = MINOR

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ThemeFont.name = _api.names({'MAJOR': 'Major', 'MINOR': 'Minor', 'NONE': 'None_'})
