# generated from process group unicodegeneralcategory
from __future__ import annotations
from enum import IntEnum

class UnicodeGeneralCategory(IntEnum):

    Lu = 0
    Ll = 1
    Lt = 2
    Lm = 3
    Lo = 4
    Mn = 5
    Mc = 6
    Me = 7
    Nd = 8
    Nl = 9
    No = 10
    Pc = 11
    Pd = 12
    Ps = 13
    Pe = 14
    Pi = 15
    Pf = 16
    Po = 17
    Sm = 18
    Sc = 19
    Sk = 20
    So = 21
    Zs = 22
    Zl = 23
    Zp = 24
    Cc = 25
    Cf = 26
    Cs = 27
    Co = 28
    Cn = 29

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
