# generated from process group verticalalignment
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class VerticalAlignment(IntEnum):

    NONE = 0
    None_ = NONE
    TOP = 1
    Top = TOP
    CENTER = 2
    Center = CENTER
    BOTTOM = 3
    Bottom = BOTTOM
    INSIDE = 4
    Inside = INSIDE
    OUTSIDE = 5
    Outside = OUTSIDE
    INLINE = -1
    Inline = INLINE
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


VerticalAlignment.name = _api.names({'BOTTOM': 'Bottom', 'CENTER': 'Center', 'DEFAULT': 'Default', 'INLINE': 'Inline', 'INSIDE': 'Inside', 'NONE': 'None_', 'OUTSIDE': 'Outside', 'TOP': 'Top'})
