# generated from process group footnoteposition
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class FootnotePosition(IntEnum):

    BOTTOM_OF_PAGE = 1
    BottomOfPage = BOTTOM_OF_PAGE
    BENEATH_TEXT = 2
    BeneathText = BENEATH_TEXT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


FootnotePosition.name = _api.names({'BENEATH_TEXT': 'BeneathText', 'BOTTOM_OF_PAGE': 'BottomOfPage'})
