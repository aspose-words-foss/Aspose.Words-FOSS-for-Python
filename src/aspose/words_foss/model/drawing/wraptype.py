# generated from process group wraptype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class WrapType(IntEnum):

    NONE = 3
    None_ = NONE
    INLINE = 0
    Inline = INLINE
    TOP_BOTTOM = 1
    TopBottom = TOP_BOTTOM
    SQUARE = 2
    Square = SQUARE
    TIGHT = 4
    Tight = TIGHT
    THROUGH = 5
    Through = THROUGH

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


WrapType.name = _api.names({'INLINE': 'Inline', 'NONE': 'None_', 'SQUARE': 'Square', 'THROUGH': 'Through', 'TIGHT': 'Tight', 'TOP_BOTTOM': 'TopBottom'})
