# generated from process group imagepixelformat
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ImagePixelFormat(IntEnum):

    FORMAT_16BPP_RGB_555 = 0
    Format16BppRgb555 = FORMAT_16BPP_RGB_555
    FORMAT_16BPP_RGB_565 = 1
    Format16BppRgb565 = FORMAT_16BPP_RGB_565
    FORMAT_16BPP_ARGB_1555 = 2
    Format16BppArgb1555 = FORMAT_16BPP_ARGB_1555
    FORMAT_24BPP_RGB = 3
    Format24BppRgb = FORMAT_24BPP_RGB
    FORMAT_32BPP_RGB = 4
    Format32BppRgb = FORMAT_32BPP_RGB
    FORMAT_32BPP_ARGB = 5
    Format32BppArgb = FORMAT_32BPP_ARGB
    FORMAT_32BPP_P_ARGB = 6
    Format32BppPArgb = FORMAT_32BPP_P_ARGB
    FORMAT_48BPP_RGB = 7
    Format48BppRgb = FORMAT_48BPP_RGB
    FORMAT_64BPP_ARGB = 8
    Format64BppArgb = FORMAT_64BPP_ARGB
    FORMAT_64BPP_P_ARGB = 9
    Format64BppPArgb = FORMAT_64BPP_P_ARGB
    FORMAT_1BPP_INDEXED = 10
    Format1bppIndexed = FORMAT_1BPP_INDEXED

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ImagePixelFormat.name = _api.names({'FORMAT_16BPP_ARGB_1555': 'Format16BppArgb1555', 'FORMAT_16BPP_RGB_555': 'Format16BppRgb555', 'FORMAT_16BPP_RGB_565': 'Format16BppRgb565', 'FORMAT_1BPP_INDEXED': 'Format1bppIndexed', 'FORMAT_24BPP_RGB': 'Format24BppRgb', 'FORMAT_32BPP_ARGB': 'Format32BppArgb', 'FORMAT_32BPP_P_ARGB': 'Format32BppPArgb', 'FORMAT_32BPP_RGB': 'Format32BppRgb', 'FORMAT_48BPP_RGB': 'Format48BppRgb', 'FORMAT_64BPP_ARGB': 'Format64BppArgb', 'FORMAT_64BPP_P_ARGB': 'Format64BppPArgb'})
