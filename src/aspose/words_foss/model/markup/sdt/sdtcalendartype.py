# generated from process group sdtcalendartype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class SdtCalendarType(IntEnum):

    DEFAULT = 0
    Default = DEFAULT
    GREGORIAN = 0
    Gregorian = GREGORIAN
    GREGORIAN_ARABIC = 1
    GregorianArabic = GREGORIAN_ARABIC
    GREGORIAN_ME_FRENCH = 2
    GregorianMeFrench = GREGORIAN_ME_FRENCH
    GREGORIAN_US = 3
    GregorianUs = GREGORIAN_US
    GREGORIAN_XLIT_ENGLISH = 4
    GregorianXlitEnglish = GREGORIAN_XLIT_ENGLISH
    GREGORIAN_XLIT_FRENCH = 5
    GregorianXlitFrench = GREGORIAN_XLIT_FRENCH
    HEBREW = 6
    Hebrew = HEBREW
    HIJRI = 7
    Hijri = HIJRI
    JAPAN = 8
    Japan = JAPAN
    KOREA = 9
    Korea = KOREA
    NONE = 10
    None_ = NONE
    SAKA = 11
    Saka = SAKA
    TAIWAN = 12
    Taiwan = TAIWAN
    THAI = 13
    Thai = THAI

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


SdtCalendarType.name = _api.names({'DEFAULT': 'Default', 'GREGORIAN': 'Gregorian', 'GREGORIAN_ARABIC': 'GregorianArabic', 'GREGORIAN_ME_FRENCH': 'GregorianMeFrench', 'GREGORIAN_US': 'GregorianUs', 'GREGORIAN_XLIT_ENGLISH': 'GregorianXlitEnglish', 'GREGORIAN_XLIT_FRENCH': 'GregorianXlitFrench', 'HEBREW': 'Hebrew', 'HIJRI': 'Hijri', 'JAPAN': 'Japan', 'KOREA': 'Korea', 'NONE': 'None_', 'SAKA': 'Saka', 'TAIWAN': 'Taiwan', 'THAI': 'Thai'})
