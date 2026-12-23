# generated from process group sectionstart
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class SectionStart(IntEnum):

    CONTINUOUS = 0
    Continuous = CONTINUOUS
    NEW_COLUMN = 1
    NewColumn = NEW_COLUMN
    NEW_PAGE = 2
    NewPage = NEW_PAGE
    EVEN_PAGE = 3
    EvenPage = EVEN_PAGE
    ODD_PAGE = 4
    OddPage = ODD_PAGE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


SectionStart.name = _api.names({'CONTINUOUS': 'Continuous', 'EVEN_PAGE': 'EvenPage', 'NEW_COLUMN': 'NewColumn', 'NEW_PAGE': 'NewPage', 'ODD_PAGE': 'OddPage'})
