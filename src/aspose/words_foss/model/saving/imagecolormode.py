# generated from process group imagecolormode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ImageColorMode(IntEnum):

    NONE = 0
    None_ = NONE
    GRAYSCALE = 1
    Grayscale = GRAYSCALE
    BLACK_AND_WHITE = 2
    BlackAndWhite = BLACK_AND_WHITE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ImageColorMode.name = _api.names({'BLACK_AND_WHITE': 'BlackAndWhite', 'GRAYSCALE': 'Grayscale', 'NONE': 'None_'})
