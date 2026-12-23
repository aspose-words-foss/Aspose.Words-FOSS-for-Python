# generated from process group htmlofficemathoutputmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class HtmlOfficeMathOutputMode(IntEnum):

    IMAGE = 0
    Image = IMAGE
    MATH_ML = 1
    MathML = MATH_ML
    TEXT = 2
    Text = TEXT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


HtmlOfficeMathOutputMode.name = _api.names({'IMAGE': 'Image', 'MATH_ML': 'MathML', 'TEXT': 'Text'})
