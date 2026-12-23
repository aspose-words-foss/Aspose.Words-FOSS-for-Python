# generated from process group dmlconnectiontype
from __future__ import annotations
from enum import IntEnum

class DmlConnectionType(IntEnum):

    ParentOf = 0
    PresentationOf = 1
    PresentationParentOf = 2
    UnknownRelationship = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
