# generated from process group fieldupdateculturesource
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class FieldUpdateCultureSource(IntEnum):

    CURRENT_THREAD = 0
    CurrentThread = CURRENT_THREAD
    FIELD_CODE = 1
    FieldCode = FIELD_CODE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


FieldUpdateCultureSource.name = _api.names({'CURRENT_THREAD': 'CurrentThread', 'FIELD_CODE': 'FieldCode'})
