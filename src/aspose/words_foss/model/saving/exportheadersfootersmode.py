# generated from process group exportheadersfootersmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ExportHeadersFootersMode(IntEnum):

    NONE = 0
    None_ = NONE
    PER_SECTION = 1
    PerSection = PER_SECTION
    FIRST_SECTION_HEADER_LAST_SECTION_FOOTER = 2
    FirstSectionHeaderLastSectionFooter = FIRST_SECTION_HEADER_LAST_SECTION_FOOTER
    FIRST_PAGE_HEADER_FOOTER_PER_SECTION = 3
    FirstPageHeaderFooterPerSection = FIRST_PAGE_HEADER_FOOTER_PER_SECTION

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ExportHeadersFootersMode.name = _api.names({'FIRST_PAGE_HEADER_FOOTER_PER_SECTION': 'FirstPageHeaderFooterPerSection', 'FIRST_SECTION_HEADER_LAST_SECTION_FOOTER': 'FirstSectionHeaderLastSectionFooter', 'NONE': 'None_', 'PER_SECTION': 'PerSection'})
