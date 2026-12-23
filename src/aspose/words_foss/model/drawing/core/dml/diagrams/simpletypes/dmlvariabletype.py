# generated from process group dmlvariabletype
from __future__ import annotations
from enum import IntEnum

class DmlVariableType(IntEnum):

    None_ = 0
    AnimLevel = 1
    AnimOne = 2
    BulletEnabled = 3
    ChildMax = 4
    ChildPref = 5
    Direction = 6
    HierBranchStyle = 7
    OrgChart = 8
    ResizeHandles = 9

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
