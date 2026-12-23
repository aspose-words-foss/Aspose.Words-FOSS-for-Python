# generated from process group arrowlength
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ArrowLength(IntEnum):

    SHORT = 0
    Short = SHORT
    MEDIUM = 1
    Medium = MEDIUM
    LONG = 2
    Long = LONG
    DEFAULT = 0
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ArrowLength.name = _api.names({'DEFAULT': 'Default', 'LONG': 'Long', 'MEDIUM': 'Medium', 'SHORT': 'Short'})
