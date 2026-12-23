# generated from process group fontfamily
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class FontFamily(IntEnum):

    AUTO = 0
    Auto = AUTO
    ROMAN = 1
    Roman = ROMAN
    SWISS = 2
    Swiss = SWISS
    MODERN = 3
    Modern = MODERN
    SCRIPT = 4
    Script = SCRIPT
    DECORATIVE = 5
    Decorative = DECORATIVE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


FontFamily.name = _api.names({'AUTO': 'Auto', 'DECORATIVE': 'Decorative', 'MODERN': 'Modern', 'ROMAN': 'Roman', 'SCRIPT': 'Script', 'SWISS': 'Swiss'})
