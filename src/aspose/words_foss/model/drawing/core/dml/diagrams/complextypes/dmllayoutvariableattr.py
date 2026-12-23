# generated from process group dmllayoutvariableattr
from __future__ import annotations
from enum import IntEnum

class DmlLayoutVariableAttr(IntEnum):

    OrgChart = 0
    ChildMax = 1
    ChildPref = 2
    BulletEnabled = 3
    Direction = 4
    HierBranchStyle = 5
    AnimOne = 6
    AnimLevel = 7
    ResizeHandles = 8

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
