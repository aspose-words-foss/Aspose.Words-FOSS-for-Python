# generated from process group dmlaxistype
from __future__ import annotations
from enum import IntEnum

class DmlAxisType(IntEnum):

    Ancestor = 0
    AncestorOrSelf = 1
    Child = 2
    Descendant = 3
    DescendantOrSelf = 4
    Follow = 5
    FollowSibling = 6
    None_ = 7
    Parent = 8
    Preceding = 9
    PrecedingSibling = 10
    Root = 11
    Self = 12

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
