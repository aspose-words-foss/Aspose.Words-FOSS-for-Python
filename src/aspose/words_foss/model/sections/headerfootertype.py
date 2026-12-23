# generated from process group headerfootertype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class HeaderFooterType(IntEnum):

    HEADER_EVEN = 0
    HeaderEven = HEADER_EVEN
    HEADER_PRIMARY = 1
    HeaderPrimary = HEADER_PRIMARY
    FOOTER_EVEN = 2
    FooterEven = FOOTER_EVEN
    FOOTER_PRIMARY = 3
    FooterPrimary = FOOTER_PRIMARY
    HEADER_FIRST = 4
    HeaderFirst = HEADER_FIRST
    FOOTER_FIRST = 5
    FooterFirst = FOOTER_FIRST

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


HeaderFooterType.name = _api.names({'FOOTER_EVEN': 'FooterEven', 'FOOTER_FIRST': 'FooterFirst', 'FOOTER_PRIMARY': 'FooterPrimary', 'HEADER_EVEN': 'HeaderEven', 'HEADER_FIRST': 'HeaderFirst', 'HEADER_PRIMARY': 'HeaderPrimary'})
