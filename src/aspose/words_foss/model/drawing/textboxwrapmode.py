# generated from process group textboxwrapmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TextBoxWrapMode(IntEnum):

    SQUARE = 0
    Square = SQUARE
    NONE = 2
    None_ = NONE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TextBoxWrapMode.name = _api.names({'NONE': 'None_', 'SQUARE': 'Square'})
