# generated from process group formfieldtype
from __future__ import annotations
from enum import IntEnum

class FormFieldType(IntEnum):

    TextInput = 0
    CheckBox = 1
    DropDown = 2
    Unknown = 255

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
