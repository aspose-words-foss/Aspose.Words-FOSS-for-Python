# generated from process group textdmleffect
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TextDmlEffect(IntEnum):

    GLOW = 0
    Glow = GLOW
    FILL = 1
    Fill = FILL
    SHADOW = 2
    Shadow = SHADOW
    OUTLINE = 3
    Outline = OUTLINE
    EFFECT_3D = 4
    Effect3D = EFFECT_3D
    REFLECTION = 5
    Reflection = REFLECTION

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TextDmlEffect.name = _api.names({'EFFECT_3D': 'Effect3D', 'FILL': 'Fill', 'GLOW': 'Glow', 'OUTLINE': 'Outline', 'REFLECTION': 'Reflection', 'SHADOW': 'Shadow'})
