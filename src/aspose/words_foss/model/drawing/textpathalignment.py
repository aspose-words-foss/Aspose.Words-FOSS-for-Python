# generated from process group textpathalignment
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TextPathAlignment(IntEnum):

    STRETCH = 0
    Stretch = STRETCH
    CENTER = 1
    Center = CENTER
    LEFT = 2
    Left = LEFT
    RIGHT = 3
    Right = RIGHT
    LETTER_JUSTIFY = 4
    LetterJustify = LETTER_JUSTIFY
    WORD_JUSTIFY = 5
    WordJustify = WORD_JUSTIFY

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TextPathAlignment.name = _api.names({'CENTER': 'Center', 'LEFT': 'Left', 'LETTER_JUSTIFY': 'LetterJustify', 'RIGHT': 'Right', 'STRETCH': 'Stretch', 'WORD_JUSTIFY': 'WordJustify'})
