# generated from process group txtexportheadersfootersmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TxtExportHeadersFootersMode(IntEnum):

    NONE = 0
    None_ = NONE
    PRIMARY_ONLY = 1
    PrimaryOnly = PRIMARY_ONLY
    ALL_AT_END = 2
    AllAtEnd = ALL_AT_END

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TxtExportHeadersFootersMode.name = _api.names({'ALL_AT_END': 'AllAtEnd', 'NONE': 'None_', 'PRIMARY_ONLY': 'PrimaryOnly'})
