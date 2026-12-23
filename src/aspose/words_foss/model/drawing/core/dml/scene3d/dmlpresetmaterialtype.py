# generated from process group dmlpresetmaterialtype
from __future__ import annotations
from enum import IntEnum

class DmlPresetMaterialType(IntEnum):

    LegacyMatte = 0
    LegacyPlastic = 1
    LegacyMetal = 2
    LegacyWireframe = 3
    Matte = 4
    Plastic = 5
    Metal = 6
    WarmMatte = 7
    TranslucentPowder = 8
    Powder = 9
    DarkEdge = 10
    SoftEdge = 11
    Clear = 12
    Flat = 13
    SoftMetal = 14

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
