# generated from process group ooxmlcompliance
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class OoxmlCompliance(IntEnum):

    ECMA376_2006 = 0
    Ecma376_2006 = ECMA376_2006
    ISO29500_2008_TRANSITIONAL = 1
    Iso29500_2008_Transitional = ISO29500_2008_TRANSITIONAL
    ISO29500_2008_STRICT = 2
    Iso29500_2008_Strict = ISO29500_2008_STRICT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


OoxmlCompliance.name = _api.names({'ECMA376_2006': 'Ecma376_2006', 'ISO29500_2008_STRICT': 'Iso29500_2008_Strict', 'ISO29500_2008_TRANSITIONAL': 'Iso29500_2008_Transitional'})
