# generated from process group txttrailingspacesoptions
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TxtTrailingSpacesOptions(IntEnum):

    TRIM = 0
    Trim = TRIM
    PRESERVE = 1
    Preserve = PRESERVE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TxtTrailingSpacesOptions.name = _api.names({'PRESERVE': 'Preserve', 'TRIM': 'Trim'})
