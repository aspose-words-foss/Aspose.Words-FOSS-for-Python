# generated from process group markdownfeaturetype
from __future__ import annotations
from enum import IntEnum

class MarkdownFeatureType(IntEnum):

    FencedCode = 1
    Emphasis = 2
    Heading = 3
    Link = 4
    List = 5
    HorizontalRule = 6
    Quote = 7

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
