# generated from process group emfplusdualrenderingmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class EmfPlusDualRenderingMode(IntEnum):

    EMF_PLUS_WITH_FALLBACK = 0
    EmfPlusWithFallback = EMF_PLUS_WITH_FALLBACK
    EMF_PLUS = 1
    EmfPlus = EMF_PLUS
    EMF = 2
    Emf = EMF

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


EmfPlusDualRenderingMode.name = _api.names({'EMF': 'Emf', 'EMF_PLUS': 'EmfPlus', 'EMF_PLUS_WITH_FALLBACK': 'EmfPlusWithFallback'})
