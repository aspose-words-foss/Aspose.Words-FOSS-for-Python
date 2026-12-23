# generated from process group delimitertype
from __future__ import annotations
from enum import IntEnum

class DelimiterType(IntEnum):

    Asterisk = 0
    Underscore = 1
    StrikeThrough = 2
    Underline = 3
    InlineCode = 4
    AutoLinkOpening = 5
    AutoLinkClosing = 6
    LinkTextOpening = 7
    LinkTextClosing = 8
    LinkDestinationOpening = 9
    LinkDestinationClosing = 10
    ImageDescriptionOpening = 11
    FootnoteOpening = 12

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
