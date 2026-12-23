# generated from process group markdownblocklevel
from __future__ import annotations
from enum import IntEnum

class MarkdownBlockLevel(IntEnum):

    None_ = 0
    Inline = 1
    Leaf = 2
    Block = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
