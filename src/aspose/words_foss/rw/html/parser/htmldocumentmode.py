# generated from process group htmldocumentmode
from __future__ import annotations
from enum import IntEnum

class HtmlDocumentMode(IntEnum):

    Standards = 0
    LimitedQuirks = 1
    Quirks = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
