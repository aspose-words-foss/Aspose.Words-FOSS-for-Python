# generated from process group calendartype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class CalendarType(IntEnum):

    GREGORIAN = 0
    Gregorian = GREGORIAN
    HIJRI = 1
    Hijri = HIJRI
    HEBREW = 2
    Hebrew = HEBREW
    SAKA_ERA = 3
    SakaEra = SAKA_ERA
    UM_AL_QURA = 4
    UmAlQura = UM_AL_QURA

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


CalendarType.name = _api.names({'GREGORIAN': 'Gregorian', 'HEBREW': 'Hebrew', 'HIJRI': 'Hijri', 'SAKA_ERA': 'SakaEra', 'UM_AL_QURA': 'UmAlQura'})
