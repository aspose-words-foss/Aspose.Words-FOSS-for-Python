# generated from process group compressionlevel
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class CompressionLevel(IntEnum):

    NORMAL = 0
    Normal = NORMAL
    MAXIMUM = 1
    Maximum = MAXIMUM
    FAST = 2
    Fast = FAST
    SUPER_FAST = 3
    SuperFast = SUPER_FAST

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


CompressionLevel.name = _api.names({'FAST': 'Fast', 'MAXIMUM': 'Maximum', 'NORMAL': 'Normal', 'SUPER_FAST': 'SuperFast'})
