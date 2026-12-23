# generated from process group fieldifcomparisonresult
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class FieldIfComparisonResult(IntEnum):

    ERROR = 0
    Error = ERROR
    TRUE = 1
    True_ = TRUE
    FALSE = 2
    False_ = FALSE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


FieldIfComparisonResult.name = _api.names({'ERROR': 'Error', 'FALSE': 'False_', 'TRUE': 'True_'})
