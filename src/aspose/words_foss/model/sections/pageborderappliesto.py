# generated from process group pageborderappliesto
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class PageBorderAppliesTo(IntEnum):

    ALL_PAGES = 0
    AllPages = ALL_PAGES
    FIRST_PAGE = 1
    FirstPage = FIRST_PAGE
    OTHER_PAGES = 2
    OtherPages = OTHER_PAGES

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


PageBorderAppliesTo.name = _api.names({'ALL_PAGES': 'AllPages', 'FIRST_PAGE': 'FirstPage', 'OTHER_PAGES': 'OtherPages'})
