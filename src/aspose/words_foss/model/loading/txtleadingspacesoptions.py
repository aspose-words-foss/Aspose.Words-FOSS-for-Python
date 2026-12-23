# generated from process group txtleadingspacesoptions
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TxtLeadingSpacesOptions(IntEnum):

    CONVERT_TO_INDENT = 0
    ConvertToIndent = CONVERT_TO_INDENT
    TRIM = 1
    Trim = TRIM
    PRESERVE = 2
    Preserve = PRESERVE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TxtLeadingSpacesOptions.name = _api.names({'CONVERT_TO_INDENT': 'ConvertToIndent', 'PRESERVE': 'Preserve', 'TRIM': 'Trim'})
