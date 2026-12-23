# generated from process group numeralformat
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class NumeralFormat(IntEnum):

    EUROPEAN = 0
    European = EUROPEAN
    ARABIC_INDIC = 1
    ArabicIndic = ARABIC_INDIC
    EASTERN_ARABIC_INDIC = 2
    EasternArabicIndic = EASTERN_ARABIC_INDIC
    CONTEXT = 3
    Context = CONTEXT
    SYSTEM = 4
    System = SYSTEM

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


NumeralFormat.name = _api.names({'ARABIC_INDIC': 'ArabicIndic', 'CONTEXT': 'Context', 'EASTERN_ARABIC_INDIC': 'EasternArabicIndic', 'EUROPEAN': 'European', 'SYSTEM': 'System'})
