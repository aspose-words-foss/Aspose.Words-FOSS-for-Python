# generated from process group clsidcacheindex
from __future__ import annotations
from enum import IntEnum

class ClsidCacheIndex(IntEnum):

    Form = 7
    Image = 12
    Frame = 14
    MorphData = 15
    SpinButton = 16
    CommandButton = 17
    TabStrip = 18
    Label = 21
    TextBox = 23
    ListBox = 24
    ComboBox = 25
    CheckBox = 26
    OptionButton = 27
    ToggleButton = 28
    ScrollBar = 47
    MultiPage = 57

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
