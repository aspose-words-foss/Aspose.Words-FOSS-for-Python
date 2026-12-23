# generated from process group outlinelevel
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class OutlineLevel(IntEnum):

    LEVEL1 = 0
    Level1 = LEVEL1
    LEVEL2 = 1
    Level2 = LEVEL2
    LEVEL3 = 2
    Level3 = LEVEL3
    LEVEL4 = 3
    Level4 = LEVEL4
    LEVEL5 = 4
    Level5 = LEVEL5
    LEVEL6 = 5
    Level6 = LEVEL6
    LEVEL7 = 6
    Level7 = LEVEL7
    LEVEL8 = 7
    Level8 = LEVEL8
    LEVEL9 = 8
    Level9 = LEVEL9
    BODY_TEXT = 9
    BodyText = BODY_TEXT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


OutlineLevel.name = _api.names({'BODY_TEXT': 'BodyText', 'LEVEL1': 'Level1', 'LEVEL2': 'Level2', 'LEVEL3': 'Level3', 'LEVEL4': 'Level4', 'LEVEL5': 'Level5', 'LEVEL6': 'Level6', 'LEVEL7': 'Level7', 'LEVEL8': 'Level8', 'LEVEL9': 'Level9'})
