# generated from process group csstokentype
from __future__ import annotations
from enum import IntEnum

class CssTokenType(IntEnum):

    Ident = 0
    Function = 1
    AtKeyword = 2
    Hash = 3
    String = 4
    BadString = 5
    Url = 6
    BadUrl = 7
    Delim = 8
    Number = 9
    Percentage = 10
    Dimension = 11
    Whitespace = 12
    Cdo = 13
    Cdc = 14
    Colon = 15
    Semicolon = 16
    Comma = 17
    RoundBracketLeft = 18
    RoundBracketRight = 19
    BlockBracketLeft = 20
    BlockBracketRight = 21
    SquareBracketLeft = 22
    SquareBracketRight = 23
    Eof = 24

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
