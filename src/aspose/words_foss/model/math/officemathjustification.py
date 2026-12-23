# generated from process group officemathjustification
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class OfficeMathJustification(IntEnum):

    CENTER_GROUP = 1
    CenterGroup = CENTER_GROUP
    CENTER = 2
    Center = CENTER
    LEFT = 3
    Left = LEFT
    RIGHT = 4
    Right = RIGHT
    INLINE = 7
    Inline = INLINE
    DEFAULT = 1
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


OfficeMathJustification.name = _api.names({'CENTER': 'Center', 'CENTER_GROUP': 'CenterGroup', 'DEFAULT': 'Default', 'INLINE': 'Inline', 'LEFT': 'Left', 'RIGHT': 'Right'})
