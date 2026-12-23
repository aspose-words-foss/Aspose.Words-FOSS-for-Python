# generated from process group dmlpointtype
from __future__ import annotations
from enum import IntEnum

class DmlPointType(IntEnum):

    AssistantElement = 0
    Document = 1
    Node = 2
    ParentTransition = 3
    Presentation = 4
    SiblingTransition = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
