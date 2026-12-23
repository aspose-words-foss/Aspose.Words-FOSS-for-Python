# generated from process group chapterpageseparator
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ChapterPageSeparator(IntEnum):

    HYPHEN = 0
    Hyphen = HYPHEN
    PERIOD = 1
    Period = PERIOD
    COLON = 2
    Colon = COLON
    EM_DASH = 3
    EmDash = EM_DASH
    EN_DASH = 4
    EnDash = EN_DASH

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ChapterPageSeparator.name = _api.names({'COLON': 'Colon', 'EM_DASH': 'EmDash', 'EN_DASH': 'EnDash', 'HYPHEN': 'Hyphen', 'PERIOD': 'Period'})
