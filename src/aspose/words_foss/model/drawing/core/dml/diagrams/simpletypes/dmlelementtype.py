# generated from process group dmlelementtype
from __future__ import annotations
from enum import IntEnum

class DmlElementType(IntEnum):

    All = 0
    Assistant = 1
    Document = 2
    Node = 3
    NonAssistant = 4
    NonNormal = 5
    Normal = 6
    ParentTransition = 7
    Presentation = 8
    SiblingTransition = 9

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
