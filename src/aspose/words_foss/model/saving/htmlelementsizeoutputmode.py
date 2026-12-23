# generated from process group htmlelementsizeoutputmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class HtmlElementSizeOutputMode(IntEnum):

    ALL = 0
    All = ALL
    RELATIVE_ONLY = 1
    RelativeOnly = RELATIVE_ONLY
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


HtmlElementSizeOutputMode.name = _api.names({'ALL': 'All', 'NONE': 'None_', 'RELATIVE_ONLY': 'RelativeOnly'})
