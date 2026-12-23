# generated from process group dml3deffectsrenderingmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class Dml3DEffectsRenderingMode(IntEnum):

    BASIC = 0
    Basic = BASIC
    ADVANCED = 1
    Advanced = ADVANCED

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


Dml3DEffectsRenderingMode.name = _api.names({'ADVANCED': 'Advanced', 'BASIC': 'Basic'})
