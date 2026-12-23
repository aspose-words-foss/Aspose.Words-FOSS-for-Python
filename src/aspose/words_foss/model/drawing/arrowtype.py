# generated from process group arrowtype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ArrowType(IntEnum):

    NONE = 0
    None_ = NONE
    ARROW = 1
    Arrow = ARROW
    STEALTH = 2
    Stealth = STEALTH
    DIAMOND = 3
    Diamond = DIAMOND
    OVAL = 4
    Oval = OVAL
    OPEN = 5
    Open = OPEN
    DEFAULT = 0
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ArrowType.name = _api.names({'ARROW': 'Arrow', 'DEFAULT': 'Default', 'DIAMOND': 'Diamond', 'NONE': 'None_', 'OPEN': 'Open', 'OVAL': 'Oval', 'STEALTH': 'Stealth'})
