# generated from process group zoomtype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ZoomType(IntEnum):

    CUSTOM = 0
    Custom = CUSTOM
    NONE = 0
    None_ = NONE
    FULL_PAGE = 1
    FullPage = FULL_PAGE
    PAGE_WIDTH = 2
    PageWidth = PAGE_WIDTH
    TEXT_FIT = 3
    TextFit = TEXT_FIT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ZoomType.name = _api.names({'CUSTOM': 'Custom', 'FULL_PAGE': 'FullPage', 'NONE': 'None_', 'PAGE_WIDTH': 'PageWidth', 'TEXT_FIT': 'TextFit'})
