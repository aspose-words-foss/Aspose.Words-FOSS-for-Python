# generated from process group dmlalgorithmtype
from __future__ import annotations
from enum import IntEnum

class DmlAlgorithmType(IntEnum):

    Composite = 0
    Connector = 1
    Cycle = 2
    HierarchyChild = 3
    HierarchyRoot = 4
    Linear = 5
    Pyramid = 6
    Snake = 7
    Space = 8
    Text = 9

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
