# generated from process group htmlolecontroltype
from __future__ import annotations
from enum import IntEnum

class HtmlOleControlType(IntEnum):

    Unknown = 0
    Select = 1
    Option = 2
    SubmitButton = 3
    Hidden = 4
    Text = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
