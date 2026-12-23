# generated from process group listtrailingcharacter
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ListTrailingCharacter(IntEnum):

    TAB = 0
    Tab = TAB
    SPACE = 1
    Space = SPACE
    NOTHING = 2
    Nothing = NOTHING

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ListTrailingCharacter.name = _api.names({'NOTHING': 'Nothing', 'SPACE': 'Space', 'TAB': 'Tab'})
