# generated from process group sdtwebextensionrelationship
from __future__ import annotations
from enum import IntEnum

class SdtWebExtensionRelationship(IntEnum):

    None_ = 0
    CreatedByWebExtension = 1
    LinkedToWebExtension = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
