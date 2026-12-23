# generated from process group viewtype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ViewType(IntEnum):

    NONE = 0
    None_ = NONE
    READING = 0
    Reading = READING
    PAGE_LAYOUT = 1
    PageLayout = PAGE_LAYOUT
    OUTLINE = 3
    Outline = OUTLINE
    NORMAL = 4
    Normal = NORMAL
    WEB = 5
    Web = WEB

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ViewType.name = _api.names({'NONE': 'None_', 'NORMAL': 'Normal', 'OUTLINE': 'Outline', 'PAGE_LAYOUT': 'PageLayout', 'READING': 'Reading', 'WEB': 'Web'})
