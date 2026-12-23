# generated from process group filltype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class FillType(IntEnum):

    SOLID = 1
    Solid = SOLID
    PATTERNED = 2
    Patterned = PATTERNED
    GRADIENT = 3
    Gradient = GRADIENT
    TEXTURED = 4
    Textured = TEXTURED
    BACKGROUND = 5
    Background = BACKGROUND
    PICTURE = 6
    Picture = PICTURE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


FillType.name = _api.names({'BACKGROUND': 'Background', 'GRADIENT': 'Gradient', 'PATTERNED': 'Patterned', 'PICTURE': 'Picture', 'SOLID': 'Solid', 'TEXTURED': 'Textured'})
