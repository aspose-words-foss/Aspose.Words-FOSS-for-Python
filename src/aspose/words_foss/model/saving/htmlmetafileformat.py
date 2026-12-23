# generated from process group htmlmetafileformat
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class HtmlMetafileFormat(IntEnum):

    PNG = 0
    Png = PNG
    SVG = 1
    Svg = SVG
    EMF_OR_WMF = 2
    EmfOrWmf = EMF_OR_WMF

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


HtmlMetafileFormat.name = _api.names({'EMF_OR_WMF': 'EmfOrWmf', 'PNG': 'Png', 'SVG': 'Svg'})
