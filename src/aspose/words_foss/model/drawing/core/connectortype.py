# generated from process group connectortype
from __future__ import annotations
from enum import IntEnum

class ConnectorType(IntEnum):

    Straight = 0
    Bent = 1
    Curved = 2
    None_ = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
