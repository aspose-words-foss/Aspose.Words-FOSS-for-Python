# generated from process group fielddatabasetableformat
from __future__ import annotations
from enum import IntEnum

class FieldDatabaseTableFormat(IntEnum):

    None_ = 0
    Simple1 = 1
    Simple2 = 2
    Simple3 = 3
    Classic1 = 4
    Classic2 = 5
    Classic3 = 6
    Classic4 = 7
    Colorful1 = 8
    Colorful2 = 9
    Colorful3 = 10
    Columns1 = 11
    Columns2 = 12
    Columns3 = 13
    Columns4 = 14
    Columns5 = 15
    Grid1 = 16
    Grid2 = 17
    Grid3 = 18
    Grid4 = 19
    Grid5 = 20
    Grid6 = 21
    Grid7 = 22
    Grid8 = 23
    List1 = 24
    List2 = 25
    List3 = 26
    List4 = 27
    List5 = 28
    List6 = 29
    List7 = 30
    List8 = 31
    ThreeDimensionalFx1 = 32
    ThreeDimensionalFx2 = 33
    ThreeDimensionalFx3 = 34
    Contemporary = 35
    Elegant = 36
    Professional = 37
    Subtle1 = 38
    Subtle2 = 39
    Web1 = 40
    Web2 = 41
    Web3 = 42

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
