# generated from process group editas
from __future__ import annotations
from enum import IntEnum

class EditAs(IntEnum):

    Group = -1
    Canvas = 0
    OrganizationalChart = 1
    Radial = 2
    Cycle = 3
    Pyramid = 4
    Venn = 5
    Target = 6

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
