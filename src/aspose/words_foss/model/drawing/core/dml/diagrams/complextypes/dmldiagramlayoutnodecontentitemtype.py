# generated from process group dmldiagramlayoutnodecontentitemtype
from __future__ import annotations
from enum import IntEnum

class DmlDiagramLayoutNodeContentItemType(IntEnum):

    Algorithm = 0
    Choose = 1
    ConstraintList = 2
    LayoutNode = 3
    Shape = 4
    ForEach = 5
    LayoutVariablePropertySet = 6
    NumericRuleList = 7
    PresentationOf = 8

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
