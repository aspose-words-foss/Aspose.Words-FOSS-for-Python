# generated from process group textwrapping
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TextWrapping(IntEnum):

    NONE = 0
    None_ = NONE
    AROUND = 1
    Around = AROUND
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


TextWrapping.name = _api.names({'AROUND': 'Around', 'DEFAULT': 'Default', 'NONE': 'None_'})
