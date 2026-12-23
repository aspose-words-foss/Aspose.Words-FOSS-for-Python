# generated from process group tiffcompression
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TiffCompression(IntEnum):

    NONE = 0
    None_ = NONE
    RLE = 1
    Rle = RLE
    LZW = 2
    Lzw = LZW
    CCITT3 = 3
    Ccitt3 = CCITT3
    CCITT4 = 4
    Ccitt4 = CCITT4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TiffCompression.name = _api.names({'CCITT3': 'Ccitt3', 'CCITT4': 'Ccitt4', 'LZW': 'Lzw', 'NONE': 'None_', 'RLE': 'Rle'})
