# generated from process group imagetype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ImageType(IntEnum):

    NO_IMAGE = 0
    NoImage = NO_IMAGE
    UNKNOWN = 1
    Unknown = UNKNOWN
    EMF = 2
    Emf = EMF
    WMF = 3
    Wmf = WMF
    PICT = 4
    Pict = PICT
    JPEG = 5
    Jpeg = JPEG
    PNG = 6
    Png = PNG
    BMP = 7
    Bmp = BMP
    EPS = 8
    Eps = EPS
    WEB_P = 9
    WebP = WEB_P
    GIF = 10
    Gif = GIF

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ImageType.name = _api.names({'BMP': 'Bmp', 'EMF': 'Emf', 'EPS': 'Eps', 'GIF': 'Gif', 'JPEG': 'Jpeg', 'NO_IMAGE': 'NoImage', 'PICT': 'Pict', 'PNG': 'Png', 'UNKNOWN': 'Unknown', 'WEB_P': 'WebP', 'WMF': 'Wmf'})
