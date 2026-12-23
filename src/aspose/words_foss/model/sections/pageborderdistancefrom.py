# generated from process group pageborderdistancefrom
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class PageBorderDistanceFrom(IntEnum):

    TEXT = 0
    Text = TEXT
    PAGE_EDGE = 1
    PageEdge = PAGE_EDGE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


PageBorderDistanceFrom.name = _api.names({'PAGE_EDGE': 'PageEdge', 'TEXT': 'Text'})
