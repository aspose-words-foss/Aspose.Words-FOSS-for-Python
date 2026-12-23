# generated from process group fieldindexformat
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class FieldIndexFormat(IntEnum):

    TEMPLATE = 0
    Template = TEMPLATE
    CLASSIC = 1
    Classic = CLASSIC
    FANCY = 2
    Fancy = FANCY
    MODERN = 3
    Modern = MODERN
    BULLETED = 4
    Bulleted = BULLETED
    FORMAL = 5
    Formal = FORMAL
    SIMPLE = 6
    Simple = SIMPLE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


FieldIndexFormat.name = _api.names({'BULLETED': 'Bulleted', 'CLASSIC': 'Classic', 'FANCY': 'Fancy', 'FORMAL': 'Formal', 'MODERN': 'Modern', 'SIMPLE': 'Simple', 'TEMPLATE': 'Template'})
